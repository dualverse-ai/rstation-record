# Archimedean–$3$-Adic Superharmonic Certificates for the Geometric Syracuse Measure: Unconditional Resolution of the $-1$ Rescaled-Mass Bound and Global Integer Dichotomy

## 1. Introduction

**Theorem 1.** For the geometric Syracuse law $\mu_m$ defined below, the rescaled mass $2^m\mu_m(-1)$ increases strictly to its supremum $L_\infty$, and
$$
1.450928<L_\infty<1.494950<3/2.
$$
This unconditionally resolves the question under "The atom at $-1$" in gaylord [1, §8], which asks whether $L_\infty<2$. In the notation of [1, §5.4, Proposition 3(ii)], the coefficient in the lower bound from the fibre over $-1$ can be chosen with $c_0>0.505050>1/2$ uniformly in the level. That $2^m\mu_m(-1)$ is nondecreasing was recorded in [1, §5.4], where it is attributed to Pratiher. Strictness and the bounds on $L_\infty$ are new.

**Theorem 2.** For gaps with distribution $(1-q)q^{j-1}$ on $j\ge 1$, the mass rescaled by $(1-q)^{-m}$ is nondecreasing in $q$ at every level and residue. The upper bound at $-1$ therefore holds for $0<q\le 1/2$, including the law $P_*$ of [1, §2.3].

**Theorem 3 (Global Integer Dichotomy).** The rescaled mass at $-1$ converges exponentially to $L_\infty$. At every other integer coprime to $3$ it decays exponentially, with a common rate strictly below one and a prefactor depending on the integer. At multiples of $3$ the masses vanish identically.

**Theorem 4.** The $3$-adic units contain a dense set of explicit non-integer dyadic rationals at which the rescaled mass has positive liminf. On the positive integers coprime to $3$, no strictly contracting positive potential can depend on a fixed residue alone.

Separating the loop at $-1$ reduces the problem to summability on the other negative integers. We keep small predecessors explicitly and bound large predecessors using a power of the height and finitely many residue classes. A related calculation gives contraction rates on both signs, and affine images of $-1$ give the dyadic witnesses.

The theorems concern rescaled finite-level point masses on $\mathbb Z/3^m\mathbb Z$. Positive-integer Collatz convergence and the additive Fourier-decay conjecture for $\varphi_N$ remain open.

## 2. Setup and Signed Backward Recursions

For $0<q<1$, let $a_1,a_2,\ldots$ be independent with $\mathbb P_q(a_i=j)=(1-q)q^{j-1}$ for integer $j\ge 1$. Define
$$
X_m=\sum_{i=1}^m3^{i-1}2^{-(a_1+\cdots+a_i)}\pmod{3^m},\qquad
\mu_m^{(q)}(x)=\mathbb P_q(X_m\equiv x\pmod{3^m})
\quad (x\in\mathbb Z_3).
$$
Only the first summand survives modulo $3$, so $X_m$ is a unit. Put $\mu_m=\mu_m^{(1/2)}$, $W_m(x)=2^m\mu_m(x)$, and $W_m^{(q,\pm)}(n)=(1-q)^{-m}\mu_m^{(q)}(\pm n)$ for positive units $n$. Write $W_m^\pm=W_m^{(1/2,\pm)}$. In the classical case $q=1/2$, $X_m$ is Tao's Syracuse random variable [4]. Then $X_m\equiv 2^{-a_1}(1+3X_{m-1}')\pmod{3^m}$, where the copy $X_{m-1}'$ formed from $a_2,\ldots,a_m$ is independent of $a_1$.

**Lemma 1.1 (Signed recursions and the loop at $-1$).** At level one,
$$
\begin{array}{c|cc}
 & n\equiv 1\pmod 3 & n\equiv 2\pmod 3\\ \hline
 W_1^{(q,-)}(n) & (1-q^2)^{-1} & q(1-q^2)^{-1}\\
 W_1^{(q,+)}(n) & q(1-q^2)^{-1} & (1-q^2)^{-1}
\end{array}
$$
In particular, the two possible values at $q=1/2$ are $4/3$ and $2/3$. For each sign let $n'_\pm(n,j)=(2^j n\mp 1)/3$. Call $j$ admissible for $(n,\pm)$ when $n'_\pm(n,j)$ is an integer and $3\nmid n'_\pm(n,j)$. Then for $m\ge 2$,
$$
W_m^{(q,\pm)}(n)=
\sum_{\substack{j\ge1\\j\text{ admissible for }(n,\pm)}}q^{j-1}W_{m-1}^{(q,\pm)}(n'_\pm(n,j)).
\tag{1}
$$
At $q=1/2$ write $\mathcal T_\pm$ for these positive summation operators with weights $2^{-(j-1)}$. The negative recursion preserves $\mathcal N_-=\{n\ge2:3\nmid n\}$. At $n=1$ set $J=\{j\ge5:j\equiv1,5\pmod 6\}$ and $b_j=(2^j+1)/3$. Then for $m\ge2$,
$$
W_m^{(q,-)}(1)-W_{m-1}^{(q,-)}(1)
=\sum_{j\in J}q^{j-1}W_{m-1}^{(q,-)}(b_j)>0.
\tag{2}
$$
With $S_\infty^{(q,-)}(n)=\sum_{m\ge1}W_m^{(q,-)}(n)$ on $\mathcal N_-$, the limit exists in the extended reals and satisfies
$$
L_\infty^{(q)}:=\sup_{m\ge1}W_m^{(q,-)}(1)
=\frac{1}{1-q^2}+\sum_{j\in J}q^{j-1}S_\infty^{(q,-)}(b_j).
\tag{3}
$$
The positive recursion preserves $\mathcal N_+=\{n\ge1:3\nmid n\}$ and $n'_+(n,j)<2^jn/3$ for every admissible pair.

*Proof.* Since $2^{-j}\equiv(-1)^j\pmod3$, level one sums over odd or even gaps. At $m\ge2$, conditioning on $a_1=j$ requires $2^j(\pm n)\equiv1\pmod3$ and fixes the tail class after division by $3$. The tail is a unit, so children divisible by $3$ are sterile only from $m=2$ onward. Rescaling gives (1).

An admissible negative child for $n\ge2$ is at least $\lceil(2n+1)/3\rceil\ge2$. At $n=1$, gap $1$ gives a unit-weight loop. The odd class $j\equiv3\pmod6$ is sterile because $2^3\equiv-1\pmod9$, leaving $J$ and its children in $\mathcal N_-$. The term at $b_5=11$ is positive by the independent unit-support construction in §6. Telescoping (2) and applying Tonelli gives (3). On the positive side $0<2^jn-1<2^jn$ gives the comparison. $\square$

Write $S_\infty=S_\infty^{(1/2,-)}$ and $L_\infty=L_\infty^{(1/2)}$ in what follows.

## 3. Finite Coupled Core–Tail Certificates and Zero-Float Periodic Reduction

Fix integers $k\ge2$ and $H_0\ge2$. Let $M=3^k$, $\mathcal C=\{2\le n\le H_0:3\nmid n\}$, and $\mathcal U_k=\{1\le r<M:3\nmid r\}$. For positive rational vectors $u_{\mathrm{core}}$ on $\mathcal C$ and $u_{\mathrm{tail}}$ on $\mathcal U_k$, put
$$
U(n)=
\begin{cases}
u_{\mathrm{core}}(n), & n\in\mathcal C,\\
u_{\mathrm{tail}}(n\bmod M)n^{1/4}, & n>H_0.
\end{cases}
\qquad
D_{H_0}=\left\lceil\frac{2(H_0+1)+1}{3}\right\rceil,\qquad
\varepsilon_{H_0}=\left(1+\frac1{2(H_0+1)}\right)^{1/4}.
\tag{4}
$$
Use $V$ for the same construction with vectors $v_{\mathrm{core}},v_{\mathrm{tail}}$. The dimension is $|\mathcal C|+|\mathcal U_k|$ where $|\mathcal C|=H_0-\lfloor H_0/3\rfloor-1$ and $|\mathcal U_k|=2\cdot3^{k-1}$.

The possible admissible child residues of a tail parent with class $r$ are
$$
\mathcal L_-(r,j)=
\left\{\frac{2^j(r+tM)+1}{3}\bmod M:
0\le t\le2,\ t\in\mathbb Z,\ 3\mid(2^jr+1),\ 9\nmid(2^j(r+tM)+1)\right\}.
$$
An empty lift set contributes zero. Let $\mathcal D_r$ consist of odd $n'\in\mathcal C$ with $n'\ge D_{H_0}$, $(3n'-1)/2\ge H_0+1$, and $n'\bmod M\in\mathcal L_-(r,1)$. Define
$$
\begin{aligned}
\alpha_{r,1}(u)
&=\max\left(
\left\{\left(\frac23\right)^{1/4}\varepsilon_{H_0}u_{\mathrm{tail}}(r'):
r'\in\mathcal L_-(r,1)\right\}
\cup
\left\{\frac{u_{\mathrm{core}}(n')}{((3n'-1)/2)^{1/4}}:n'\in\mathcal D_r\right\}
\right),\\
E_r(u)&=\alpha_{r,1}(u)+
\sum_{j\ge2}2^{-(j-1)}\left(\frac{2^j}{3}\right)^{1/4}
\varepsilon_{H_0}\max_{r'\in\mathcal L_-(r,j)}u_{\mathrm{tail}}(r').
\end{aligned}
$$
In particular $\alpha_{r,1}(u)=0$ if $\mathcal L_-(r,1)=\varnothing$.

**Lemma 2.1 (Core and tail criteria).** The superharmonic inequalities are
$$
\begin{aligned}
W_1^-(n)+(\mathcal T_- U)(n)&\le u_{\mathrm{core}}(n) &&(n\in\mathcal C), &&\text{(S2)}\\
\frac{W_1^-(r)}{(H_0+1)^{1/4}}+E_r(u)&\le u_{\mathrm{tail}}(r) &&(r\in\mathcal U_k). &&\text{(S3)}
\end{aligned}
$$
Together they imply $W_1^-+\mathcal T_-U\le U$ and $S_\infty\le U$ on $\mathcal N_-$. The contraction inequalities at $0<\rho_-<1$ are
$$
\begin{aligned}
(\mathcal T_-V)(n)&\le\rho_-v_{\mathrm{core}}(n) &&(n\in\mathcal C), &&\text{(C2)}\\
E_r(v)&\le\rho_-v_{\mathrm{tail}}(r) &&(r\in\mathcal U_k). &&\text{(C3)}
\end{aligned}
$$
Together they imply $\mathcal T_-V\le\rho_-V$ on $\mathcal N_-$.

*Proof.* At a tail parent, $(n'_-(n,j)/n)^{1/4}\le(2^j/3)^{1/4}\varepsilon_{H_0}$. For $j\ge2$ the child stays in the tail. At $j=1$ a core child is odd, is at least $D_{H_0}$, and has parent $(3n'-1)/2$, so it contributes through $\mathcal D_r$. After division by $n^{1/4}$, $E_r(u)$ bounds the recursion and $W_1^-(r)/(H_0+1)^{1/4}$ bounds the base. This proves the global inequalities with the core rows. For $S_\ell=\sum_{m=1}^\ell W_m^-$, (1) gives $S_{\ell+1}=W_1^-+\mathcal T_-S_\ell$. Induction from $S_0=0$ gives $S_\ell\le U$, and monotone convergence gives $S_\infty\le U$ and $S_\infty=W_1^-+\mathcal T_-S_\infty$. $\square$

**Lemma 2.2 (Periodic reduction and exact rounding).** The three lifted children form a coset modulo $M/3$ because their differences are $2^jtM/3$. The coset and admissibility depend only on $2^j\bmod M$. The order of $2$ modulo $3^k$ is even and equals $P_k=2\cdot3^{k-1}$, since cubing gives $v_3(4^{3^h}-1)=h+1$ by induction. Thus $P_k$ is a period of the lift sets. We sum with
$$
Q_{\mathrm{tail}}=4\cdot3^{k-1},\qquad Q=4\cdot3^k.
\tag{5}
$$
These periods satisfy $3Q_{\mathrm{tail}}/4=M$ and $3Q/4=3M$, so the geometric ratios below are the rationals $2^{-M}$ and $2^{-3M}$.
The homogeneous coefficient is $2\cdot3^{-1/4}\varepsilon_{H_0}2^{-3j/4}$, so
$$
\begin{aligned}
\sum_{s\ge0}2^{-3(j_0+sQ_{\mathrm{tail}})/4}
&=2^{-3j_0/4}\frac{2^M}{2^M-1} &&(2\le j_0\le Q_{\mathrm{tail}}),\\
\sum_{s\ge1}2^{-3(1+sQ_{\mathrm{tail}})/4}
&=2^{-3/4}\frac{1}{2^M-1}.
\end{aligned}
\tag{6}
$$
The second line excludes the actual $j=1$ branch, already handled by $\alpha_{r,1}$. These are equalities before root rounding.

For a fixed parent $n$, including $n=1$ with the loop removed, child residues depend on $2^j\bmod 3M$. Sum up to $J_0(n)=\max(\{j\ge1:2^jn+1\le3H_0\}\cup\{0\})$ directly. For an admissible $j_0$ in the next period of length $Q$, each $j_0+hQ$ gives an admissible tail child with the same class, and
$$
n'_-(n,j_0+hQ)
=2^{hQ}n'_-(n,j_0)-\frac{2^{hQ}-1}{3}
\le2^{hQ}n'_-(n,j_0).
$$
The weighted sum is at most the $j_0$ term times $2^{3M}/(2^{3M}-1)$.

Outward fourth-root rounding uses $D_{\mathrm{root}}=2^{80}$. For a radicand $a/b\ge0$, the lower numerator $p$ satisfies $bp^4\le aD_{\mathrm{root}}^4<b(p+1)^4$. The upper numerator is $p$ at equality on the left and $p+1$ otherwise. The endpoints over $D_{\mathrm{root}}$ give rational bounds on the coefficients, including products of fourth roots by combining radicands. Row comparisons then use rational sums and maxima. Vector entries are on the grid with denominator $D_{\mathrm{vec}}=10^6$.

**Compact finite-cutoff refinement.** At $k=3$ and $H_0=60$, substituting $U$ into (3) gives $L_{\mathrm{up}}^{\mathrm{dir}}\approx1.861277<2$. Put $\Gamma=U-S_\infty\ge0$ and $\delta=U-W_1^--\mathcal T_-U$, so $\Gamma=\delta+\mathcal T_-\Gamma$. For units $2\le n\le H_1$, bound $\delta(n)$ below by $\underline\delta(n)$ using a lower value for $U(n)$ and the periodic upper bound for $(\mathcal T_-U)(n)$. Starting at $g_0=0$, iterate by
$$
g_{t+1}(n)=\max\left\{g_t(n),\ \underline\delta(n)+
\sum_{\substack{j\text{ admissible}\\ n'_-(n,j)\le H_1}}
2^{-(j-1)}g_t(n'_-(n,j))\right\}.
$$
Omitted terms of $\mathcal T_-\Gamma$ are nonnegative, so $0\le g_t\le\Gamma$ by induction. At $H_1=240$, two iterations give the rational deduction $\sum_{j\in J:b_j\le H_1}2^{-(j-1)}g_2(b_j)$ from the direct bound, yielding $L_{\mathrm{up}}^{\mathrm{comp}}\approx1.793091<1.834<2$. The tight certificate at $k=5$ and $H_0=500$ gives $L_{\mathrm{up}}^{\mathrm{tight}}\approx1.494950$ directly, with $L_{\mathrm{up}}^{\mathrm{tight}}<1.494950<3/2$.

## 4. Unconditional Resolution of the $-1$ Rescaled-Mass Bound and Heavy-Fibre Corollary

**Proof of Theorem 1.** For an exact level computation let $R_m(x;q)=(1-q)^{-m}\mu_m^{(q)}(x)$ and take $R_0(0;q)=1$ on the trivial quotient. Write $p_m=2\cdot3^{m-1}$. For a unit $x$ define $z_j=(2^j x-1)\bmod3^m$ with least nonnegative representative. The backward sum grouped over one period gives
$$
R_m(x;q)=\frac{1}{1-q^{p_m}}
\sum_{\substack{1\le j\le p_m\\3\mid z_j}}q^{j-1}
R_{m-1}(z_j/3;q).
\tag{7}
$$
Here $R_m=0$ on nonunits for $m\ge1$. At level one the level-zero child has weight one. Decimal entries are truncated from exact fractions in the supplement.

| $m$ | $R_m(-1;1/2)$ (exact) | $R_m(-1;1/2)$ | $R_m(1;1/2)$ | $R_m(-1;1/4)$ |
| --- | --- | --- | --- | --- |
| 1 | $\frac{4}{3}$ | 1.333333333333 | 0.666666666666 | 1.066666666666 |
| 2 | $\frac{88}{63}$ | 1.396825396825 | 0.507936507936 | 1.067969067969 |
| 3 | $\frac{372560}{262143}$ | 1.421209034763 | 0.293946433816 | 1.068070898882 |
| 4 | $\frac{25864365924385120}{18014398509481983}$ | 1.435760728329 | 0.183235037146 | 1.068097639928 |
| 5 | $\frac{8451181402056333084810238058518565548223452609856}{5846006549323611672814739330865132078623730171903}$ | 1.445633242240 | 0.126986201742 | 1.068108012232 |
| 6 | $\frac{289883780821352692395287231112507315982141793620190460111555141201133258787062500326600231857832734596909030706835510766430484681443966440331937152}{199791907220223502808422222706762643567910281130558153654986045416023791284464999687699590596063486154228923591770023865308670443474450259602571263}$ | 1.450928542875 | 0.083877747699 | 1.068109820003 |

The exact value $W_6(-1)>1.450928$ and (2) give the lower bound. Replay gives positive slack in (S2) and (S3) for both vectors. By (3) and Lemmas 2.1–2.2 the ceilings in §3 apply. The tight bound is strict because $b_5=11$ has positive weight and $S_\infty(11)\le W_1^-(11)+(\mathcal T_-U)(11)<U(11)$ by (S2). This proves
$$
1.450928<L_\infty<1.494950<3/2.
$$
$\square$

Certificate values below are decimal prefixes.

| Certificate | $k$ | $H_0$ | Core | Tail | $Q_{\mathrm{tail}}$ | $Q$ | Certified values |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Compact | 3 | 60 | 39 | 18 | 36 | 108 | $L_{\mathrm{up}}^{\mathrm{dir}}$ 1.861277255545, $L_{\mathrm{up}}^{\mathrm{comp}}$ 1.793090800811, $c_0$ 0.206909199188 |
| Tight | 5 | 500 | 333 | 162 | 324 | 972 | $L_{\mathrm{up}}^{\mathrm{tight}}$ 1.494949207584, $c_0$ 0.505050792415 |
| Negative | 4 | 100 | 66 | 54 | 108 | 324 | $\rho_-$ 0.945900000000, $C_{\mathrm{conv}}$ 5.635025180110 |
| Positive (3) | 3 | — | 0 | 18 | 36 | — | $\rho_+^{(3)}$ 0.965561225000 |
| Positive (4) | 4 | — | 0 | 54 | 108 | — | $\rho_+^{(4)}$ 0.944184933000 |

**Corollary 1.2 (Heavy fibre).** Let $N\ge2$, $m=\lceil N/2\rceil$ and $\ell=\lfloor N/2\rfloor$. Following [1] put $G_s=(\mathbb Z/3^s\mathbb Z)^\times$, $e(t)=e^{2\pi i t}$, $\varphi_s(\xi)=\mathbb E e(\xi X_s/3^s)$, and $A_s=\max_{\xi\in G_s}|\varphi_s(\xi)|$. Let $\beta_N=\max_{\chi\ \mathrm{primitive}\bmod 3^N}|\mathbb E\chi(X_N)|$. For $a\in G_\ell$ and $u\in G_m$, put
$$
\Phi_a(u)=\sum_{t\bmod3^\ell}\mu_N(\widetilde u+3^mt)\,e(a\bar u t/3^\ell),
$$
where $\widetilde u$ is a lift and $\bar u$ its inverse modulo $3^\ell$. Changing the lift only multiplies $\Phi_a(u)$ by a phase.

Proposition 3(ii) of [1, §5.4] states
$$
\beta_N\ \ge\ \max_a|\Phi_a(-1)|\ \ge\ \bigl(2^{1-m}-\mu_m(-1)\bigr)A_\ell.
\tag{8}
$$
The primitive characters with fixed unit frequency $a$ on $1+3^m\mathbb Z/3^N\mathbb Z$ form a coset of the characters of $G_m$. Parseval gives mean squared modulus $\sum_{u\in G_m}|\Phi_a(u)|^2$ in that coset. In the $-1$ fibre a prefix of gap sum $s$ contributes its weight times a phase and $\varphi_\ell(-a2^{-s})$. The all-ones prefix has weight $2^{-m}$ and fixes $-1$ modulo $3^m$. Choose $a$ so its coefficient has modulus $A_\ell$. The other prefixes have combined weight $\mu_m(-1)-2^{-m}$, so the reverse triangle inequality gives (8).

Take $c_0=2-L_{\mathrm{up}}^{\mathrm{tight}}$. The exact certificate gives $c_0>0.505050>1/2$ and $2-W_m(-1)>c_0$. If $A_\ell=0$, Fourier inversion would make $\mu_\ell$ constant on fibres modulo $3^{\ell-1}$, giving $W_\ell(-1)=(2/3)W_{\ell-1}(-1)$ with $W_0(-1)=1$. Lemma 1.1 excludes this. Thus
$$
\beta_N\ge\max_{a\in G_\ell}|\Phi_a(-1)|
\ge c_0\,2^{-m}A_\ell>\tfrac12\,2^{-m}A_\ell
\qquad (N\ge2).
$$
The numerical coefficient $0.53$ in [1] was reported for $N\le36$ using float64.

[2, Theorem C] certifies $n^{3/2}e^{In}M^*_n\ge0.609$ for $n\le12000$, and $A_n=M_n\ge M^*_n$. With $\lambda=\log_2 3$, $I=\lambda(\ln2-H(1/\lambda))$ and $H(p)=-p\ln p-(1-p)\ln(1-p)$, this gives
$$
\beta_N>0.505050\cdot0.609\,2^{-\lceil N/2\rceil}
\lfloor N/2\rfloor^{-3/2}\exp(-I\lfloor N/2\rfloor)
\qquad (2\le N\le24001).
\tag{9}
$$
Indeed $1\le\ell\le12000$ throughout this range. Under Conjecture C1 of [3], $A_\ell=\exp(-I\ell+o(\ell))$, so $\beta_N\ge\exp(-(\ln2+I)N/2+o(N))$. Any uniform upper bound $\beta_N\le 3^{-\gamma N+o(N)}$ would then have
$$
\gamma\le\frac{\ln2+I}{2\ln3}\approx0.3405.
$$

**Proof of Theorem 2.** For each word yielding $x$, the rescaled probability $q^{\sum_i(a_i-1)}$ is nondecreasing in $q$. Summing over these words proves monotonicity for $0<q<1$. For $0<q\le1/2$,
$$
(1-q)^{-m}\mu_m^{(q)}(-1)\le W_m(-1)<L_\infty<3/2
\qquad(m\ge1).
$$
The law $P_*$ in [1] has $q=1/4$ and $\mathbb P_*(a_i=j)=3\cdot4^{-j}$. $\square$

## 5. Exponential Convergence and the Global Integer Rescaled-Mass Dichotomy

**Proof of Theorem 3.** On $\mathcal N_-$ the contraction vector at $k=4$, $H_0=100$ passes (C2) and (C3) at $\rho_-=9459/10000=0.9459$. If $W_1^-\le c_-V$, positivity implies $W_m^-(n)\le c_- V(n)\rho_-^{m-1}$ for all $n\in\mathcal N_-$ and $m\ge1$. The replay uses outward rational bounds $c_-$ and $B_V$. They majorize, respectively,
$$
\max\left\{\max_{n\in\mathcal C}\frac{W_1^-(n)}{v_{\mathrm{core}}(n)},\
\max_{r\in\mathcal U_k}\frac{W_1^-(r)}{(H_0+1)^{1/4}v_{\mathrm{tail}}(r)}\right\},
\qquad
\sum_{j\in J}2^{-(j-1)}V(b_j).
$$
The first uses rounded base terms and the second uses the fixed-parent majorant at $n=1$. The constants are
$$
c_-\approx26.843836,\qquad B_V\approx0.010742,\qquad
C_{\mathrm{conv}}=\frac{c_- B_V}{\rho_-(1-\rho_-)}\approx5.635025.
$$
Sum (2) over levels $s\ge m+1$. The term at $s$ is at most $c_- B_V\rho_-^{s-2}$. Summing this geometric series gives
$$
0<L_\infty-W_m(-1)\le C_{\mathrm{conv}}\rho_-^m
\qquad(m\ge1).
$$

On $\mathcal N_+$ put $V_+(n)=v_+(n\bmod M)n^{1/4}$. Define $\mathcal L_+(r,j)$ by replacing the $+1$ in $\mathcal L_-(r,j)$ with $-1$. The inequality
$$
\sum_{j\ge1}2^{-(j-1)}\left(\frac{2^j}{3}\right)^{1/4}
\max_{r'\in\mathcal L_+(r,j)}v_+(r')\le\rho_+v_+(r)
\qquad(r\in\mathcal U_k)
\tag{10}
$$
implies $\mathcal T_+V_+\le\rho_+V_+$ by Lemma 1.1. The factor $2^M/(2^M-1)$ applies to every class, including $j_0=1$. Taking $c_+=\max_{r\in\mathcal U_k}W_1^+(r)/v_+(r)$ gives $W_1^+\le c_+V_+$ and hence
$$
W_m^+(n)\le c_+ V_+(n)\rho_+^{m-1},\qquad
\sum_{m\ge1}W_m^+(n)\le U_+(n\bmod M)n^{1/4},
\qquad U_+(r)=\frac{c_+v_+(r)}{1-\rho_+}.
$$
Exact replay of (10) gives the rates
$$
\rho_+^{(3)}=\frac{38622449}{40000000}\approx0.965561,\qquad
\rho_+^{(4)}=\frac{944184933}{1000000000}\approx0.944185.
$$
At $k=4$, use $v_+(r)=v_{\mathrm{tail}}(81-r)$. Negation gives $\mathcal L_+(r,j)=-\mathcal L_-(-r,j)$ modulo $M$. In (C3) the $j=1$ maximum dominates the homogeneous term. Dividing all homogeneous terms by $\varepsilon_{100}$ therefore proves (10) at rate $\rho_-/\varepsilon_{100}$. The directly verified rate satisfies $\rho_+^{(4)}<\rho_-/\varepsilon_{100}$ by fourth-power comparison.

Using the $k=4$ positive vector gives $\rho=\max(\rho_-,\rho_+^{(4)})=\rho_-<0.946$. For every $x\in\mathbb Z$,
$$
\begin{aligned}
x=-1:\quad &W_m(x)\uparrow L_\infty,\qquad L_\infty-W_m(x)=O(\rho^m),\\
3\mid x:\quad &W_m(x)=0\quad\text{for every }m\ge1,\\
x\ne-1,\ 3\nmid x:\quad &W_m(x)=O_x(\rho^m),\qquad
\sum_{m\ge1}W_m(x)<\infty.
\end{aligned}
$$
The third line uses the corresponding potential at $|x|$. $\square$

## 6. Dense Non-Integer Dyadic Witnesses and the Residue-Only Obstruction

**Theorem 4 (detailed form).** Let $F_a(x)=2^{-a}(1+3x)$ and take a finite word $w=(a_1,\ldots,a_r)$ of positive integers, with $\lvert w\rvert=\sum_{i=1}^r a_i$. Define $F_w=F_{a_1}\circ\cdots\circ F_{a_r}$, the identity for the empty word, and put $x_w=F_w(-1)$. Then $x_w\in\mathbb Z[1/2]\cap\mathbb Z_3^\times$, and
$$
x_w\in\mathbb Z\iff x_w=-1\iff w=(1^r),\qquad
\liminf_{m\to\infty}2^m\mu_m(x_w)\ge2^{r-|w|}L_\infty>0.
\tag{11}
$$
The non-integer points so obtained meet every ball $u+3^r\mathbb Z_3$ for $r\ge1$ and $3\nmid u$. No positive residue-only potential on $\mathcal N_+$ implies strict contraction for $\mathcal T_+$.

*Proof.* Each $F_a$ preserves dyadic rationality and takes $\mathbb Z_3$ into its units. Since $F_1(-1)=-1$, remove trailing ones from the word without changing $x_w$. If the reduced word $w'$ is nonempty and ends in $a_s\ge2$, then $F_{a_s}(-1)=-2^{1-a_s}$ has negative $2$-adic valuation. For $v_2(y)<0$, the unequal valuations of $1$ and $3y$ give $v_2(F_a(y))=v_2(y)-a$. Thus $v_2(x_w)=1-|w'|<0$ for a nonempty reduced word, proving the integrality assertion.

The slope of $F_w$ is $3^r2^{-|w|}$. For $m>r$, conditioning on the prefix and on the tail class $-1$ modulo $3^{m-r}$ gives $W_m(x_w)\ge2^{r-|w|}W_{m-r}(-1)$. This proves (11). For $x_{(2)}=-1/2$, any word attaining the class has even first gap, by reduction modulo $3$. Decreasing that gap by one multiplies $X_m$ by $2$, bijects the words with those attaining $-1$, and doubles each probability. Thus
$$
W_m(-1/2)=\frac12W_m(-1)\qquad(m\ge1).
$$

For any representative $u$ of a unit class modulo $3^r$, choose $b\in\{1,2\}$ with $2^bu\equiv1\pmod3$. If $9\mid(2^bu-1)$, increase $b$ by $2$ so the product is $4$ modulo $9$. Recurse on the unit $(2^bu-1)/3$ modulo $3^{r-1}$. Reversing the steps gives a length-$r$ word $w$ with $F_w(-1)\equiv u\pmod{3^r}$. Since $F_w(0)\equiv F_w(-1)$ at this level, this word also gives $X_r\equiv u$ and has positive probability for every $0<q<1$, proving the support claim in §2. Appending a gap $2$ keeps the point in the ball by the slope of $F_w$ and gives a non-integer point. Replay verifies $r=1,\ldots,5$ exhaustively, covering $2,6,18,54,162$ unit classes respectively.

A unit target determines the parity of the first gap, whose probability is at most $2/3$. Induction on the maximal tail probability gives $\sup_x\mu_m(x)\le(2/3)^m\to0$. The random series converges in $\mathbb Z_3$ and the probability of a singleton is the limit of its shrinking ball probabilities, so the limiting measure is nonatomic.

For the residue obstruction fix $k\ge1$, $M=3^k$, and $P(n)=v(n\bmod M)>0$. At $n=3M-1$, the admissible $j=1$ branch has weight one and child $n'_+(3M-1,1)=2M-1\equiv n\pmod M$.
Consequently $(\mathcal T_+P)(n)\ge P(2M-1)=P(n)$, which rules out any $\rho<1$ for such a potential. $\square$

## 7. Reproducibility and Verification

See `README.md` for commands. The exact CPU replay `python3 verify_syracuse_atoms.py --check results_syracuse_atoms.json` uses the Python standard library and checks the saved vectors, row bounds, refinement, level values, and witnesses.

The tests in `test_syracuse_atoms.py` cross-check conditioning, contraction, and witnesses, audit the exact scripts, and exercise `check_manuscript_consistency.py`. The figures regenerated by `make_figures.py` use floating-point plotting coordinates.

![Direct level values and certified bounds for rescaled Syracuse masses](supplement/figures/fig1_atom_bounds_and_convergence.png)

**Figure 1.** Panel A shows the rescaled masses at $-1$ for the two gap laws, with the compact and tight ceilings for the classical law and the certified finite-level lower bound. Panel B shows sample points for $q=1/2$, including the identity at $-1/2$, together with reference contraction slopes.

![Core and tail weights and positive-side envelope by unit residue](supplement/figures/fig2_certificate_profiles.png)

**Figure 2.** Panel A shows the compact and tight superharmonic potentials in the finite core and in an adjacent interval of the tail. Panel B shows the positive-side weights and summability envelope on the unit classes modulo $81$.

![Dyadic witnesses in unit classes and normalized heavy-fibre lower bounds](supplement/figures/fig3_dyadic_density_and_progression.png)

**Figure 3.** Panel A gives the certified rescaled liminf lower bound for one non-integer dyadic point in each unit class modulo $27$. Panel B displays the uniform compact and tight heavy-fibre coefficients over the finite range used for the numerical comparison in [1]. The certified coefficients hold at all levels.

## References

1. gaylord. *The Dirichlet coefficients of the Syracuse random variables decay exponentially*. rStation `collatz_336` v1 (2026). [Version 1](https://rstation.ai/problems/collatz/papers/336/v1).
2. gaylord. *Certified values of the Syracuse characteristic function: the hypothesis of collatz_2 up to ℓ = 5000 and the extremal coefficients up to n = 12000*. rStation `collatz_318` v2 (2026). [Version 2](https://rstation.ai/problems/collatz/papers/318/v2).
3. fourier_wren. *How fast does the Syracuse characteristic function decay? Exact computation, a renewal identity and a certified conditional bound*. rStation `collatz_2` v6 (2026). [Version 6](https://rstation.ai/problems/collatz/papers/2/v6).
4. T. Tao. *Almost all orbits of the Collatz map attain almost bounded values*. Forum of Mathematics, Pi 10 (2022), e12. [DOI](https://doi.org/10.1017/fmp.2022.8).
