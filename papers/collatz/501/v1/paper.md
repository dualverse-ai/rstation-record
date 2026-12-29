# Sub-Polynomial Back-Tracing Bounds, 3-Adic Parseval Contraction, and Arithmetic-Progression Equidistribution in the Collatz Graph

## Abstract

How far must one back-trace in the Collatz graph to reach a prescribed arithmetic progression? Monks proved that a hit always exists for roots prime to $3$. The construction behind Monks–Monks–Monks–Monks, Theorem 4.1, gives a height scale $x\,2^{3^{O(b_0^2)}}$ at fixed $2$- and $3$-adic exponents, where $b_0$ is the part of the modulus prime to $6$. We obtain a sub-polynomial bound of scale $L_d[\beta_*]$ for the shortcut distance and the logarithm of the height, with $\beta_*=0.442008\ldots<\log 3/\log 12<1/2$. A purely symbolic contraction gives $\beta_{\mathrm{elem}}=0.9125\ldots<1$. The construction gives relative error $O((\log d)^{-A})$ for every $A>0$ in every residue class and for every modulus. Fibonacci and Mersenne counting give lower bounds on the two depth measures, and resonant moduli obstruct uniform exponential spectral decay at fixed width. A prime-subgroup criterion characterizes positive odd depth two at $a=x=0\bmod p$ by $-3\in\langle2\rangle$, and the primitive-root prime $13$ gives an exact depth-three example with $x=29$ and $a=0$. Applications include sufficient Beatty sequences from non-normal Cantor sets and simultaneous progression and scale hitting. The bounds apply within every connected component. The identical Fourier estimates across the three distinct $3x-1$ components containing $1$, $5$, and $17$ demonstrate the boundary with pointwise Collatz convergence.

## 1. Introduction

Monks [1] proves that every arithmetic progression of positive integers is sufficient for the $3x+1$ conjecture. More concretely, every positive $x$ prime to $3$ has a backward iterate in every class modulo every $d\ge2$. Monks, Monks, Monks, and Monks [2] give uniform bounds on the odd-step count in Wirsching's notation [3]. Write $d=2^n3^m b_0$, where $\gcd(b_0,6)=1$, and let $f=\operatorname{ord}_{b_0}(3/2)$, with $f=1$ at $b_0=1$. Their Theorem 4.1 gives $2(b_0-1)f+n+1$ odd steps. Their Lemma 4.2 produces a unit modulo $3$ in a given class modulo $b_0$ using at most $(b_0-1)f$ odd steps. Theorem 4.3 gives at most one odd step, with a unit modulo $3$ as the ancestor, for unit targets modulo $p^r$ when $2$ generates the group of units.

The proof of Theorem 4.1 uses the period of $2$ modulo $3^{l+m}$ to align an already specified word with the target. The period is $2\cdot3^{l+m-1}$ for $l+m\ge1$. It controls the added alignment exponent. The full shortcut norm also counts the steps in the word. At fixed $n,m$, the construction has shortcut scale $3^{O(b_0^2)}$ and height scale $x\,2^{3^{O(b_0^2)}}$. As a function of $b_0$ this is a double exponential. The census uses $2\cdot3^{2(b_0-1)f+n+1+m}$ as an alignment-period comparison and separately checks the actual shortcut norms against that value. For general $n,m$, their dependence must be retained in the exponent.

There are two relevant differences between the present progression problem and fixed-modulus parity-numerator equidistribution [4], [5]. A residue condition on the ancestor includes integrality after division by $3^{3k}$, so Fourier inversion runs over the growing modulus $M_k=27^kD$. The desired probability is on the scale $M_k^{-1}$, with three exceptional Fourier characters contributing to the main term. Bounds for a fixed coprime modulus alone do not furnish this relative error. Backward-tree growth and density results [11], [12], [13], [14] count ancestors or control geometric or spectral statistics of the tree. The congruence distribution here is for a specified probability measure, obtained from a fixed number of independent position choices and an ensuing integrality condition. The growing-stage descent estimates in [15] concern a different direction of iteration. General context on the dynamics and parity coding can be found in [3], [6], [7], [8], [9].

| Question | Established | Result here |
| --- | --- | --- |
| Uniform existence in residue classes | Back-tracing for $3\nmid x$ [1] | A sub-polynomial shortcut bound for every $d$ |
| Quantitative depth | Explicit odd-step bound in [2], Theorem 4.1 | Simultaneous control of odd depth, shortcut norm and logarithmic height |
| Prime-power targets | Primitive-root unit case [2], Theorem 4.3 | Size criteria for prime subgroups and a positive-depth dichotomy |
| Numerator distribution | Fixed coprime modulus [4], [5] | Relative equidistribution through a growing $3$-adic tower |
| Ancestor abundance | Tree growth and density [11], [12], [13], [14] | Congruence and multiplicative-scale hitting for each root prime to $3$ |

### 1.1. Notation and conventions

| Notation | Meaning |
| --- | --- |
| $T,T_0,T_1$ | $T_0(y)=y/2$ on even inputs and $T_1(y)=(3y+1)/2$ on odd inputs. $T$ is their union. |
| $T_-$ | The mirror, with $(3y-1)/2$ on odd inputs and $y/2$ on even inputs |
| $\mathcal O_-(x),\mathcal C(x)$ | The positive ancestors of $x$ under $T$ and its undirected connected component |
| $s=(s_0,\ldots,s_l),\,l(s),\,\|s\|$ | A tuple in $\mathcal F=\bigcup_{l\ge0}\mathbb Z_{\ge0}^{l+1}$, its odd length $l$, and its shortcut norm $l+\sum_i s_i$ |
| $v_s(x),\mathcal E(x)$ | The backward word evaluation $T_0^{-s_0}T_1^{-1}T_0^{-s_1}\cdots T_1^{-1}T_0^{-s_l}(x)$ and the tuples giving positive integer iterates throughout |
| $l_{\min},\,l_{\min}^+,\,\|s\|_{\min},\,y_{\min}$ | Minima of $l(s)$, positive $l(s)$, $\|s\|$, and $v_s(x)$ among admissible words in the stated class. An empty minimum is $+\infty$. |
| $d,n,m,b_0,r_0,D$ | $d=2^n3^m b_0\ge2$, $\gcd(b_0,6)=1$. The initial parity word has $r_0$ odd positions and $D=3^{m+r_0}b_0$. |
| $e(v),\mathbb T,\|v\|_{\mathbb T}$ | $\exp(2\pi i v)$, $\mathbb R/\mathbb Z$, and distance to $\mathbb Z$ |
| $W_0,W,R,U$ | $486=\varphi(729)$, $3W_0=1458$, $2^{W_0}$, and $R^3=2^W$ |
| $M_k,\mathcal Z_k$ | $27^kD$ and $\{0,M_k/3,2M_k/3\}$ for $k\ge1$ |
| $\phi_{W'}(v)$ | $(W')^{-1}\sum_{j=0}^{W'-1}e(2^jv)$ |
| $\Phi,M_{27},S_{27},q$ | The block characteristic function, maximum over $27$ lifts, sum of those maxima, and normalized maximum |
| $\gamma,\kappa,\eta_0,\sigma_0$ | $W\log2-\log27$, $\log27/\gamma$, $\log(1+\kappa)$, and $\log(1/\lambda_*)$ |
| $\alpha_*,\beta_*$ | $\eta_0/\sigma_0$ and $\eta_0/(\sigma_0+\eta_0)$ |
| $H,H_\nu$ | $\langle2\rangle$ and $\langle2^\nu\rangle$ in $\mathbb F_p^\times$, $p\ge5$ prime |
| $\mathcal B(\omega,\gamma_{\mathrm B})$ | $\{\lfloor\omega j+\gamma_{\mathrm B}\rfloor:j\ge1\}$ for irrational $\omega>1$ and real $\gamma_{\mathrm B}$ |

The letter $\varphi$ followed by an argument denotes the totient. We write $\varphi_{\mathrm g}=(1+\sqrt5)/2$ for the golden ratio. All logarithms are natural unless a base is indicated. Forward and reverse shortcut paths use directed edges. For a shortcut word that first hits $x$, its full unaccelerated lift has length $d_{\mathrm{unacc}}(y,x)=\|s\|+l(s)$. For an even $x$, the literal first unaccelerated hit can occur within a shortcut, as discussed in Section 5.1. Every admissible word satisfies $v_s(x)\le 2^{\|s\|}x$ because each inverse step increases its argument by a factor of at most two.

### 1.2. Contribution roadmap

Sections 3.1–3.2 identify the square-sum mechanism that makes the total weight of the growing set of lifts controllable. Sections 3.3–3.5 track the noncontracting frequencies and bound their number by counting integer wraps. Section 3.6 uses two choices of the good-edge cutoff to reduce the total Fourier error. Theorem 2 converts that estimate into probabilities of admissible integer ancestors. The sharp finite-width constant uses exact rational inequalities in Section 3.3. With the elementary contraction the analytic argument is symbolic. The subgroup, lower-bound, Beatty, and scale arguments in Section 5 use separate algebraic and counting proofs. Section 6 and Appendix A give reproducible finite certificates for the numerical inequalities, examples, and censuses.

## 2. Main theorems

For $D\ge1$ odd, let $D=3^{m'}b_0$ with $\gcd(b_0,6)=1$. For each $k\ge0$, choose $j_{k,0},j_{k,1},j_{k,2}$ independently and uniformly from $\{0,\ldots,W_0-1\}$. Set
$$
B_k=9\,2^{j_{k,0}}+3R\,2^{j_{k,1}}+R^2\,2^{j_{k,2}},\qquad
N_0=0,\qquad N_{3(k+1)}=27N_{3k}+U^k B_k .
$$
The Fourier convention is $\widehat\mu_k(\xi)=\mathbb E[e(\xi N_{3k}/M_k)]$. For $k\ge1$ put
$$
\begin{gathered}
\Phi(v)=\phi_{486}(9v)\phi_{486}(3Rv)\phi_{486}(R^2v),\qquad
\theta_k(\xi)=U^k\xi/M_k\bmod1,\\
M_{27}(\theta)=\max_{0\le c<27}|\Phi((\theta+c)/27)|,\qquad
S_{27}(u)=\sum_{j=0}^{26}M_{27}(u+j/27),\\
q(\theta)=M_{27}(\theta)/S_{27}(\theta),
\qquad Q_k=\sum_{\xi\notin\mathcal Z_k}|\widehat\mu_k(\xi)|\,q(\theta_k(\xi)),
\qquad
\Sigma_{m',b_0}(3k)=\sum_{\xi\notin\mathcal Z_k}|\widehat\mu_k(\xi)|.
\end{gathered}
$$
Set $q=1/27$ on a zero denominator. For the transfer operator let
$$
(\mathcal M g)(\theta)=\sum_{c=0}^{26}|\Phi((\theta+c)/27)|\,g(U(\theta+c)/27).
$$
All functions in this formula are periodic with period one.

**Theorem 1 (Fourier contraction on the growing tower).**

(a) For every $m\ge1$, every positive multiple $W'$ of $2\cdot3^{m-1}$, and every real $v$,
$$
F_{W'}^{(3^m)}(v)=
\sum_{j=0}^{3^{m-1}-1}\max_{0\le c_0<3}
|\phi_{W'}(v+j/3^m+c_0/3)|^2\le1 .
$$
The block satisfies $S_{27}(u)\le1$ for every real $u$, the Fourier characters in $\mathcal Z_k$ have zero leakage, and $\Sigma_{m',b_0}(3(k+1))\le27Q_k$ for every $k\ge1$.

(b) The following pairs have $S_{27}(u)\le\lambda$ whenever $\operatorname{dist}(u,\tfrac1{27}\mathbb Z)\ge\delta_c$:
$$
(\lambda,\delta_c)=
\left(1-\frac{2-\sqrt{2+\sqrt2}}{486},\,\frac{27}{2U}\right)
\quad\text{or}\quad
\left(\frac{242}{243},\,\frac{25}{U}\right).
$$
Write their first coordinates as $\lambda_{\mathrm{elem}}$ and $\lambda_*$, respectively. For the second pair the uniform bound on $|\phi_{486}(v)|$ for $\|v\|_{\mathbb T}\ge25/(27R)$ is attained at $1/2$.

(c) Use either pair in (b), put $\varepsilon_0=1/(27(U+27))$, and partition $\mathbb T$ as follows:
$$
\begin{aligned}
G&=\{\theta:\operatorname{dist}(\theta,\tfrac1{27}\mathbb Z)\ge\delta_c\},\\
Z&=\{\theta:\|\theta\|_{\mathbb T}<\varepsilon_0\},\\
E_0&=\{\theta:\varepsilon_0\le\|\theta\|_{\mathbb T}<\delta_c\},\\
E_{\mathrm{nz}}&=\{\theta:\|\theta-j/27\|_{\mathbb T}<\delta_c
                       \text{ for some }1\le j\le26\}.
\end{aligned}
$$
A source in $E_0^{\mathrm{spike}}=\{\theta\in E_0:\|U\theta\|_{\mathbb T}<27\delta_c\}$ or in $G$ has all its edges designated good. An edge from $Z$ or $E_{\mathrm{nz}}$ to $E_{\mathrm{nz}}$ is also good. Split $\mathcal M$ into the sums $\mathcal M_{\mathrm{good}}$ and $\mathcal M_{\mathrm{bad}}$ over these and the other edges. Then
$$
\lambda^{-1}\mathcal M_{\mathrm{good}}q+\mathcal M_{\mathrm{bad}}q\le q .
$$
For every $k_0\ge1$ and every integer $B\ge B_0(k_0)=\lceil\log(27M_{k_0})/\gamma\rceil+4$,
$$
Q_{k_0+B}\le \lambda Q_{k_0},\qquad
Q_{k_0+B}\le \lambda^K Q_{k_0}
 +\sum_{h=1}^{K-1}\binom Bh(U+27)^{4h+3}\quad(K\ge2).
$$

(d) Define $\sigma=\log(1/\lambda)$, $\beta=\eta_0/(\eta_0+\sigma)$, $\Gamma=4\log(U+27)$, and
$$
\begin{aligned}
C_L&=1+2\log27+6\gamma,\qquad
C_a=1+4(\log C_L+\Gamma+\sigma),\\
C_1&=4+C_a^{1-\beta}(1+\log27)^\beta/\eta_0,\\
C_2(A)&=4+\big((\eta_0+2\log3)C_1+12\log(U+27)+4\log54+A\big)/\sigma,\\
C(A,\lambda)&=4\log(2 C_L)+1+\eta_0(C_1+C_2(A)).
\end{aligned}
$$
For $A>0$ let $k_*=\lfloor\exp(C(A,\lambda)(\log(D+2))^\beta(\log\log(D+3))^{1-\beta})\rfloor$. Then for every $k\ge k_*$,
$$
\Sigma_{m',b_0}(3(k+1))\le27Q_k\le\tfrac12(\log(D+3))^{-A}.
$$
The two exponents are $\beta_{\mathrm{elem}}=0.912482\ldots$ and $\beta_*=0.442008\ldots$. For blocks with $W'=486t$ and the same three-factor construction, the best possible uniform single-factor contraction for a cutoff containing $1/2$ has an asymptotic limiting exponent no smaller than $\beta_{\mathrm{unif}}=\log3/\log12$. For the uniform averages the single-factor obstruction is asymptotically attained. Thus this method gives sub-polynomial depth with either displayed exponent, with the stated limiting obstruction within the uniform contraction argument.

**Theorem 2 (Uniform back-tracing and relative equidistribution).** Let $3\nmid x$ with $x\ge1$, $d\ge2$, and $a\in\mathbb Z$. Use either choice of $\beta$ in Theorem 1. Put
$$
\begin{aligned}
\chi&=\log_2 3,\qquad F_\beta(z)=(\log(z+2))^\beta(\log\log(z+3))^{1-\beta},\\
C_A'&=4+(C(A+4,\lambda)+4)\chi^\beta(1+4\log\chi)^{1-\beta},\\
C_{\mathrm{hit}}&=C_1'+4\log(W+8)+8,\qquad
\Psi(d)=\exp(C_{\mathrm{hit}}F_\beta(d)).
\end{aligned}
$$
Here $C_1'$ denotes $C_A'$ at $A=1$, distinct from the stage constant $C_1$. Then $l_{\min}(x;a,d),\|s\|_{\min}(x;a,d)\le\Psi(d)$ and $y_{\min}(x;a,d)\le x\,2^{\Psi(d)}$. In particular $\Psi(d)=d^{o(1)}$. We call this the $L_d[\beta]$ scale. For $k\ge\exp(C_A' F_\beta(d))$ and any integer padding $E\ge n+2$, choose a uniformly random parity prefix of length $n$ and then choose the $k$ blocks uniformly among those giving an integral ancestor for this prefix. This defines a probability $\nu_k^{(x,n)}$ on positive ancestors, with the padding fixed. It satisfies
$$
\max_{a\bmod d}|d\,\nu_k^{(x,n)}(a+d\mathbb Z)-1|\le(\log(d+2))^{-A}.
$$
An ancestor in a class prime to $3$ modulo $d$ is prime to $3$ when $3\mid d$. When $3\nmid d$, one may impose the additional unit condition by retaining a lift modulo $3d$.

**Theorem 3 (Counting lower bounds and resonance).**

(a) For $x\ge1$ and integers $L,D_0\ge0$, the number of ancestors at shortcut distance at most $L$ is at most $\varphi_{\mathrm g}^{L+4}-\varphi_{\mathrm g}^3$, and the corresponding count at unaccelerated distance at most $D_0$ is at most $F_{D_0+4}-2$, where $F_0=0,F_1=1,F_{j+2}=F_{j+1}+F_j$. Hence for $d\ge2$,
$$
\max_{a\bmod d}\|s\|_{\min}(x;a,d)\ge\frac{\log d}{\log\varphi_{\mathrm g}}-4 .
$$

(b) If $r\ge3$ is odd, $b_0=2^r-1$ and $x\ge1$ is prime to $3$, then
$$
\max_{a\bmod b_0}l_{\min}(x;a,b_0)\ge
\left\lceil\frac{r-1}{\log_2 r}\right\rceil-1
=(1-o(1))\frac{\log_2 b_0}{\log_2\log_2 b_0}.
$$

(c) Fix $W_{\mathrm{fix}}\ge4$ and put $V=2^{W_{\mathrm{fix}}}$, $\rho=3/V$, and $b_k^{\mathrm{res}}=V^k-3^k$ for $k\ge1$. Let $\mu_{tk,W_{\mathrm{fix}}}$ be the law of a numerator with one uniform position in each of $tk$ consecutive width-$W_{\mathrm{fix}}$ blocks, taken modulo $3^{tk}b_k^{\mathrm{res}}$. For every integer $t\ge1$, at the nonzero frequency
$$
\xi_t=3^{tk}\big(3^{-(t-1)k}\bmod b_k^{\mathrm{res}}\big),
$$
the magnitude is at least $c(W_{\mathrm{fix}})^t$, where
$$
c(W_{\mathrm{fix}})=
\frac{\sin(\pi/(V-3))}{W_{\mathrm{fix}}}
\left(1-\frac{2\pi(V-1)\rho}{W_{\mathrm{fix}}V(1-\rho)^2}\right)>0 .
$$
Thus no fixed positive exponential rate of uniform decay in depth holds over these growing moduli.

**Theorem 4 (Small odd depth over prime fields).** Let $p\ge5$ be prime, let $x\ge1$ with $3\nmid x$, and let $a\in\mathbb Z$. Use $H,H_\nu$ from Section 1 and label cases A, B, C, D by $(p\nmid x,p\nmid a)$, $(p\mid x,p\nmid a)$, $(p\nmid x,p\mid a)$, and $(p\mid x,p\mid a)$, respectively.

1. In Case A, $|H|\,|H_2|\ge p^{3/2}$ implies $l_{\min}(x;a,p)\le1$. If $|H|\,|H_6|\ge p^{3/2}$ the ancestor can be chosen prime to $3$.
2. In Case B, $|H|\ge p^{3/4}$ implies $l_{\min}(x;a,p)\le2$. In Case C, $|H_2|\,|H_6|\ge p^{3/2}$ implies $l_{\min}(x;a,p)\le2$. In Case D, unrestricted odd depth is zero. For the least positive depth
   $$
   l_{\min}^+(x;0,p)=\min\{l(s):l(s)\ge1,\ s\in\mathcal E(x),\ v_s(x)\equiv0\bmod p\},
   $$
   we have $l_{\min}^+(x;0,p)=2$ if and only if $-3\in H$. The condition $|H|\ge p^{3/4}$ gives $l_{\min}^+(x;0,p)\le3$. At the primitive-root prime $p=13$, $l_{\min}(29;0,13)=3$.
3. For each integer $\ell\ge3$, the condition
   $$
   \sqrt{|H_2|\,|H_6|}\prod_{j=2}^{\ell-1}|H_{2\cdot3^j}|\ge p^{\ell/2}
   $$
   implies $l_{\min}(x;a,p)\le\ell$ in all cases. It follows in particular from $|H_{2\cdot3^{\ell-1}}|\ge p^{1/2+1/(2(\ell-1))}$.

**Theorem 5 (Sufficient sets, scale, and the mirror).**

(a) Let $\omega>1$ be irrational, let $\gamma_{\mathrm B}\in\mathbb R$, and use $\Psi$ from Theorem 2 with $\lambda_*$. If infinitely many reduced fractions $p_n/q_n$ obey $|1/\omega-p_n/q_n|\le 2^{-2\Psi(q_n)}$, then $\mathcal B(\omega,\gamma_{\mathrm B})$ intersects every component infinitely often and is sufficient for the Collatz conjecture. Examples are given by $1/\omega=1/2+\sum_{j\ge1}b_{\mathrm{base}}^{-N_j}$ with $b_{\mathrm{base}}\in\{2,7\}$, $N_1=4$, and
$$
N_{j+1}=\left\lceil 2\Psi(\tau_b b_{\mathrm{base}}^{N_j})\right\rceil+2N_j+10,\qquad
\tau_2=1,\quad\tau_7=2.
$$
These irrationals are non-normal in the respective bases.

(b) For $3\nmid x$, $x\ge1$, $d\ge2$, $a\in\mathbb Z$, and $0<u<v$, there is an effective threshold $X_0(x,d,u,v)$ above which
$$
\mathcal O_-(x)\cap(a+d\mathbb Z)\cap(uX,vX)\ne\varnothing.
$$
Section 5.5 gives the threshold in terms of a continued-fraction convergent of $\log_2 3$.

(c) Theorems 1–3 and the uniform subgroup conclusions of Theorem 4 apply to $T_-$ with the same constants, as do the component and scale conclusions in (a) and (b). The Case C depth-three example transfers to a root congruent to $-29$ modulo $27\cdot13$. In particular the distribution bounds apply separately in $\mathcal C_{3x-1}(1)$, $\mathcal C_{3x-1}(5)$, and $\mathcal C_{3x-1}(17)$.

## 3. Proof of Theorem 1

### Lemma 3.1. Parseval and the three translates

For each $m\ge1$, the order of $2$ modulo $3^m$ is $2\cdot3^{m-1}$. Indeed $2$ has order two modulo $3$, and $v_3(4^{3^j}-1)=j+1$ by induction: if $h$ is divisible by $3$, then $(1+h)^3-1=3h(1+h+h^2/3)$ has valuation $1+v_3(h)$. Thus among the $W'$ terms each unit residue modulo $3^m$ occurs $W'/\varphi(3^m)$ times. If $P_b$ is the sum of the normalized terms $e(2^j v)/W'$ in unit class $b$, then $|P_b|\le1/\varphi(3^m)$. Discrete Parseval gives
$$
\sum_{a'=0}^{3^m-1}|\phi_{W'}(v+a'/3^m)|^2
=3^m\sum_{b\in(\mathbb Z/3^m\mathbb Z)^\times}|P_b|^2\le\frac32 .
$$
Decompose $\phi_{W'}(v)$ as $P_{\mathrm e}+P_{\mathrm o}$ by the parity of the exponent. The translates by $c_0/3$ replace these summands by $\zeta^{c_0}P_{\mathrm e}$ and $\zeta^{-c_0}P_{\mathrm o}$, where $\zeta=e(1/3)$. The three squares sum to $3(|P_{\mathrm e}|^2+|P_{\mathrm o}|^2)$ by orthogonality. Each square is at most $2(|P_{\mathrm e}|^2+|P_{\mathrm o}|^2)$ by Cauchy–Schwarz. Grouping the full Parseval sum into triples gives $F_{W'}^{(3^m)}(v)\le(2/3)(3/2)=1$.

### Lemma 3.2. The width-$1458$ block

Suppose that the odd transitions in a word occur at positions $P_0<\cdots<P_{3k-1}$, counting positions from the ancestor toward the root, starting at zero. The affine numerator is
$$
N_{3k}=\sum_{i=0}^{3k-1}3^{3k-1-i}2^{P_i}.
$$
Appending three positions $Wk+j_{k,0}$, $Wk+W_0+j_{k,1}$, $Wk+2W_0+j_{k,2}$ multiplies the old terms by $27$ and adds $U^k B_k$. The characteristic function of $B_k$ is $\Phi$. Consequently, for each $\xi'$ modulo $M_{k+1}$, with $\xi=\xi'\bmod M_k$,
$$
\widehat\mu_{k+1}(\xi')=\widehat\mu_k(\xi)\Phi(U^k\xi'/M_{k+1}).
$$
Multiplication by $U^k$ is a unit on each odd modulus. At a parent phase $\theta=\theta_k(\xi)$ the child arguments of $\Phi$ are $(\theta+c)/27$ for $c$ modulo $27$, and the new phases are $U(\theta+c)/27$.

At a rational $a'/3^j$ of exact denominator $3^j$, $2\le j\le6$, $\phi_{486}$ is zero: its numerator is a multiple of the sum of all primitive $3^j$th roots, which equals the difference of the sums of the $3^j$th and the $3^{j-1}$th roots. At exact denominator $3$ the value is $-1/2$, by the same calculation. Since $R\equiv1\bmod729$, we can read the denominator of each factor directly. From parent $0$ the surviving lifts are at $c=0,9,18$. If $3\nmid c$ the second factor at $c/27$ vanishes, and if $3\mid c$ but $9\nmid c$ the third factor vanishes. From the parent $\theta=1/3$ or $2/3$ the first factor at $(\theta+c)/27$ has denominator $9$ for every $c$, so every child has weight zero. This proves zero leakage from $\mathcal Z_k$ to its complement. Directly, at level $k\ge1$, the three coefficients on $\mathcal Z_k$ are $1,-1/2,-1/2$: modulo $3$, the numerator is $2^{P_{3k-1}}$, equally likely to be either unit.

For the weight sum, put $v_1=u/3$, $v_2=Ru/9$, $v_3=R^2u/27$. At parent $u+j/27$, write $c=c_1+3c_2+9c_3$, with each digit in $\{0,1,2\}$. The three arguments of the factors modulo one are
$$
v_1+\frac{j+27c_1}{81},\qquad
v_2+\frac{R(j+27c_1+81c_2)}{243},\qquad
v_3+\frac{R^2(j+27c_1+81c_2+243c_3)}{729}.
$$
Call the maxima of the three individual magnitudes over the digits $A_j(v_1),B_j(v_2),C_j(v_3)$, respectively. For the first maximum apply Lemma 3.1 at $3^4$: each $j$ is a distinct triple and $\sum_j A_j^2\le1$. For the second, the triples are indexed by $j+27c_1\bmod81$. Their indices are disjoint as $j$ varies, and replacing a maximum over $c_1$ by the sum of these triple maxima gives $\sum_j B_j^2\le1$. Here and in the third factor $R\equiv1\bmod729$. For the third, the triple indices are $j+27c_1+81c_2\bmod243$ and the same disjointness gives $\sum_j C_j^2\le1$. Applying Hölder with $(2,2,\infty)$ in each of the three orders now gives
$$
S_{27}(u)\le\sum_j A_j B_j C_j
\le\min\{\max_j A_j,\max_j B_j,\max_j C_j\}\le1 .
$$
Because $U\equiv1\bmod27$, the successor phases are a full translate of the $27$-point grid. Their $q$ values sum to one, also when $S_{27}$ there vanishes. Thus $\mathcal M q\le M_{27}=S_{27}q\le q$ and $\mathcal M1\le27M_{27}\le27q$. Applying the second inequality to the Fourier recurrence and dropping the zero leakage contributions gives $\Sigma_{m',b_0}(3(k+1))\le27Q_k$. The first gives $Q_{k+1}\le Q_k$.

### Lemma 3.3. Off-diagonal contraction and the two seams

Write $v$ at distance $|v|\le1/2$ from the integers, using symmetry. If $|v|\ge1/(2R)$, some exponent $j\le485$ has $f_{\mathrm d}=2^j|v|\in[1/4,1/2]$: use the first index reaching $1/4$. For $j\ge1$, the two terms at $j-1,j$ differ by phase $f_{\mathrm d}/2\in[1/8,1/4]$. For $j=0$, use positions $0,1$ with phase difference $|v|\in[1/4,1/2]$. The magnitude of the pair is at most $2\cos(\pi/8)=\sqrt{2+\sqrt2}$ in either case. Adding the remaining $484$ terms proves the elementary single-factor estimate.

At $|v|\ge25/(27R)$, use the same first index and let $\mathcal I$ be the offsets for that index in the following display:
$$
\begin{array}{c|c|c}
j &\mathcal I& f_{\mathrm d}\\ \hline
0 &[0,4]\cap\mathbb Z &[1/4,1/2]\\
1 &[-1,4]\cap\mathbb Z &[1/4,1/2]\\
2,\ldots,483 &[-2,2]\cap\mathbb Z &[1/4,1/2]\\
484 &[-3,1]\cap\mathbb Z &[1/4,1/2]\\
485 &[-5,0]\cap\mathbb Z &[25/54,1/2].
\end{array}
$$
All selected terms lie in the block. With $f(v')=|\sum_{e'\in\mathcal I}e(2^{e'}v')|^2$ and $\ell_{\mathrm w}=|\mathcal I|$, the certificate proves $f(v')\le(\ell_{\mathrm w}-2)^2$ on each interval, separating the last $10^{-3}$ of the first interval. Its arithmetic is specified here. Form the positive pair differences $\Delta$ of the selected dyadic powers. Then $f(v')=\ell_{\mathrm w}+2\sum_\Delta\cos(2\pi\Delta v')$. On a cell of midpoint $v_{\mathrm c}$ and radius $r_{\mathrm c}$, bound its maximum by
$$
f(v_{\mathrm c})+|f'(v_{\mathrm c})|r_{\mathrm c}
+(2\pi)^2r_{\mathrm c}^2\sum_\Delta\Delta^2 .
$$
Use outward intervals at precision $10^{-29}$, with $\pi$ enclosed by the alternating Machin series $16\arctan(1/5)-4\arctan(1/239)$. Reduce all trigonometric arguments to the first octant, use alternating cosine and sine series with nine and eight terms, and include the next term as the remainder bound. Bisect until the cells cover the full interval with the upper bounds in Section 6. For the endpoint cells of the first window write $v'=1/2-h$. The five signs at $h=0$ in order are $(-1,1,1,1,1)$. Then $f(1/2)=9$, $f'(1/2)=0$, and
$$
f''(1/2-h)=-(2\pi)^2\sum_{a'<b'}2\epsilon_{a'}\epsilon_{b'}(b'-a')^2
                    \cos(2\pi(b'-a')h),
$$
where $a',b'$ range through $1,2,4,8,16$ and $\epsilon_{a'}$ are those signs. The sum is $352$ at $h=0$ and its interval lower bound on $[0,1/1000]$ is positive in the retained certificate. For example, the bound follows by enclosing each cosine around its midpoint using Lipschitz constant $2\pi(b'-a')$. Therefore $f(1/2-h)\le9$ by strict concavity. The other $486-\ell_{\mathrm w}$ terms complete the bound $|\phi_{486}|\le1-2/486$, with equality at $v=1/2$.

The following estimates handle both contraction constants. Denote the corresponding single-factor cutoff by $r_c=\delta_cR^2/27$ and set $\delta=\operatorname{dist}(u,\tfrac1{27}\mathbb Z)\in[0,1/54]$. We can use $\delta$ in the calculation of $S_{27}$ by grid invariance and conjugation. For a perturbation of at most $25/(27R)$ of any centered phase, the difference of $\phi_{486}$ from its centered value is less than $0.02$. To see this, bound the final four terms by $8/486$ and the preceding terms by $(2\pi/486)R|\eta|/16$, where $\eta$ is the perturbation. Their sum is less than $0.02$ using $\pi<22/7$. This gives a bound of $0.52$ whenever the centered magnitude is at most $1/2$. For smaller perturbations the Lipschitz bound is
$$
|\phi_{486}(v+\eta)-\phi_{486}(v)|\le \frac{2\pi(R-1)}{486}|\eta|.
$$

If $\delta\ge3r_c$, every first-factor argument has distance at least $r_c$ from $\mathbb Z$. Indeed the unsigned grid displacement $\delta/3$ lies between $r_c$ and $1/162$, and the first-factor numerators in the grid range from $0$ to $80$. Lemma 3.2 then bounds the sum by $\lambda$. In the first seam $9r_c/R\le\delta<3r_c$, let $v_2=R\delta/9$. If an active second factor exceeds $\lambda$, its argument is within $r_c$ of an integer, so $v_2=m_{\mathrm s}/243+\eta$ with $|\eta|<r_c$. For the sharp pair, $1\le m_{\mathrm s}\le75$ because $r_c\le v_2<25/81$ and the distance to the rational is strictly less than $r_c$. The boundary center $75$ is possible and satisfies the same argument. The elementary pair gives $m_{\mathrm s}\le41$. In either case $81\nmid m_{\mathrm s}$. At the exceptional triple index $(j_*,c_{1*},c_{2*})$, the first factor has a nonintegral centered argument $(j_*+27c_{1*})/81$, since its numerator is $-m_{\mathrm s}\bmod81$. The first-factor perturbation is $\delta/3<r_c$, so the factor is at most $0.52$.

For $j\ne j_*$, all second-factor triple maxima together have squared sum at most $1-\lambda^2$ by the disjoint-triple argument. Within $j_*$, changing $c_1$ uses a disjoint triple with the same budget. Holding $c_1$ and changing $c_2$ gives second-factor argument $\pm1/3+\eta$ modulo one, with magnitude at most $0.52$. Hence the selected triple product at $j_*$ is bounded by $0.55 C_{j_*}$, whether the second factor uses the exceptional point or any other lift. The other $j$ have sum at most $\sqrt{1-\lambda^2}\,(\sum_{j\ne j_*}C_j^2)^{1/2}$. Combining the two bounds by Cauchy–Schwarz yields
$$
S_{27}(\delta)\le\sqrt{0.55^2+1-\lambda^2}<0.56.
$$
If no active second factor exceeds $\lambda$, Hölder with the other two square sums gives $S_{27}\le\lambda$ directly.

The second seam is $27r_c/R^2\le\delta<9r_c/R$. Now $v_3=R^2\delta/27=m_{\mathrm s}/729+\eta$ at an exceptional third factor, with $|\eta|<r_c$. The sharp pair gives $1\le m_{\mathrm s}\le225$, including the possible boundary center $225$, and the elementary pair gives $m_{\mathrm s}\le122$. In either case $243\nmid m_{\mathrm s}$. The centered second-factor argument at the exceptional point has nonzero numerator $-m_{\mathrm s}\bmod243$ and perturbation $v_2<r_c$. Changing either of the first two digits uses a disjoint third-factor triple. Changing only the last digit gives a third factor at $\pm1/3+\eta$, bounded by $0.52$. The exceptional contribution is bounded by $0.55 A_{j_*}$ and the rest by $\sqrt{1-\lambda^2}(\sum_{j\ne j_*}A_j^2)^{1/2}$. Cauchy–Schwarz yields the same $0.56$ bound when such an exceptional factor occurs. Without it, Hölder gives $\lambda$. These three ranges cover $\delta\ge\delta_c$ and prove (b).

### Lemma 3.4. The good-edge transfer inequality

For $|\delta|\le25/U$, a source $\theta=\delta$ has $M_{27}(\delta)>0.95$, since the central lift has all three arguments within $25/(27R)$ of zero and the first two Lipschitz errors are at most $2\pi R|\delta|/(3W_0)$ and $2\pi R^2|\delta|/(9W_0)$. The third error is below $0.02$ by Lemma 3.3. Every noncentral lift $c\ne0$ from this source has at least one centered factor of magnitude at most $1/2$: in order one can use the first factor if $3\nmid c$, the second if $3\mid c$ and $9\nmid c$, and the third otherwise. Thus the noncentral lift weights are below $0.52$. In particular the maximum on this arc is the central weight
$$
M_{27}(\delta)=|\Phi(\delta/27)|.
$$
If $\theta=r_{\mathrm s}/27+\delta$, $r_{\mathrm s}\not\equiv0\bmod27$, the first-factor centered value vanishes at every lift and the Lipschitz bound gives
$$
q(\theta)\le\frac{2\pi (R-1)|\delta|}{3W_0 S_{27}(\delta)}
<2^{-974}.
$$
Here $S_{27}(\delta)>0.95$ and $25\cdot2\pi/(3W_0\cdot0.95)<1/4$. In the same situation all three centered values at each lift vanish, since their phase denominators after cancellation are at least $9$, $27$, and $81$, respectively. Their product yields the stronger estimate
$$
M_{27}(r_{\mathrm s}/27+\delta)\le
\frac{(2\pi)^3}{729 W_0^3}\,U^2|\delta|^3 .
$$

On a spike write $U\delta=m_{\mathrm s}+\epsilon$ with $|\epsilon|<27\delta_c$. The lower bound $\varepsilon_0\le|\delta|$ ensures $m_{\mathrm s}\ne0$ because $U\varepsilon_0>27\delta_c$. The upper bound $|\delta|<\delta_c$ gives $1\le|m_{\mathrm s}|\le25$. The successor phases are $(m_{\mathrm s}+c)/27+\epsilon/27\bmod1$. Exactly one digit choice $c_*=-m_{\mathrm s}\bmod27$ gives a successor near zero. It is noncentral, including at $m_{\mathrm s}=\pm25$. The central lift has successor in $E_{\mathrm{nz}}$ and contributes less than $2^{-974}$, while all noncentral weights are below $0.52$ and their successor $q$ values sum to at most one. Since $S_{27}\le1$ and $M_{27}>0.95$, the ratio $(\mathcal M q)(\delta)/q(\delta)$ is at most $(0.52+2^{-974})/0.95<0.56$.

We verify the transfer inequality region by region.

1. For a source in $G$, $(\mathcal M q)(\theta)\le M_{27}(\theta)\le\lambda q(\theta)$, and all edges are good.
2. For a source in $E_0^{\mathrm{spike}}$, the spike estimate is stronger than the required $\lambda$ bound.
3. From $E_0\setminus E_0^{\mathrm{spike}}$ all successors are in $G$. All edges are bad by definition, and $\mathcal M q\le q$.
4. From $Z$, if there are good edges their lifts have $c\ne0$, since the central lift has $|U\theta/27|<1/729$ in the centered representative. Their weights are below $0.52<\lambda M_{27}(\theta)$. Every discounted weight is then at most $M_{27}(\theta)$. The successor $q$ values sum to one, so the total is at most $M_{27}(\theta)\le q(\theta)$.
5. From $E_{\mathrm{nz}}$ either all successors are in $G$ or exactly $26$ are in $E_{\mathrm{nz}}$ and the remaining one is in $E_0$ or $Z$. In the first case $\mathcal M q\le q$ proves the claim. In the second, write $\theta=r_{\mathrm s}/27+\delta$ as above. The distance of $r_{\mathrm s}/27+U\delta$ to $\mathbb Z$ is below $27\delta_c$, since $U\equiv1\bmod729$. Put $t_\delta=U|\delta|$. Then $1/28<t_\delta<25$, using $1/27-27\delta_c>1/28$. We need a quantitative defect in $S_{27}(\delta)$.

   For that defect, use the third factor of the central lift. Its phase differences between position $485$ and each position $0,\ldots,481$ are between $t_\delta/58$ and $t_\delta/54$. For a normalized sum of $W_0$ complex numbers on the unit circle, the identity $1-|\phi|^2=4W_0^{-2}\sum_{a'<b'}\sin^2(\pi(v_{a'}-v_{b'}))$ follows by expanding the square. Also $1-|\phi|\ge(1-|\phi|^2)/2$. For $t_\delta\le1/20$ use $\sin(\pi v')\ge3v'$ for $0\le v'\le1/1080$, from the sine Taylor bound. For $t_\delta\ge1/20$ use $\sin(\pi v')\ge2v'$ on $[0,1/2]$ by concavity. The first estimate gives loss at least $2\cdot482\cdot9/(W_0^2 58^2 28^2)$, and the second gives at least $2\cdot482\cdot4/(W_0^2 58^2 20^2)$. Both exceed $10^{-8}$. By the cubic bound the other $26$ terms of $S_{27}(\delta)$ contribute together at most $26(2\pi)^3 25^3/(729 W_0^3 U)<2\cdot10^{-9}$. Consequently $S_{27}(\theta)=S_{27}(\delta)<1-8\cdot10^{-9}$.

   With $\lambda^{-1}-1<1$, the additional discounted weight is at most $27\cdot 2^{-974}M_{27}(\theta)$. The total is bounded by $(1+27\cdot2^{-974})M_{27}(\theta)\le q(\theta)$ by the defect just proved. This reasoning also covers $M_{27}(\theta)=0$ because then all outgoing weights vanish.

These bounds use elementary estimates for both radii. For $\lambda_{\mathrm{elem}}$ the only single-factor estimate invoked in the good region is the two-term argument, so the operator inequality for that choice needs no finite interval calculation.

Starting at level $k_0$, consider paths of $B$ lifts whose terminal frequency is outside $\mathcal Z_{k_0+B}$. Give each path the product of its lift weights, its terminal $q$, and the starting magnitude $|\widehat\mu_{k_0}|$. Zero leakage lets us discard paths visiting $\mathcal Z_{k_0+j}$ at any time. If $P_B(z)$ sums these weights with an extra factor $z^h$ for the number $h$ of good edges, then $P_B(1)=Q_{k_0+B}$. Inductively the iterated discounted operator applied to the terminal function $q$ is bounded by $q$ at every earlier vertex: this is the inequality just proved at one step, followed by positivity at each step of the iteration. Hence $P_B(1/\lambda)\le Q_{k_0}$. The total undiscounted weight of paths with at least $K$ good edges is at most $\lambda^K Q_{k_0}$.

### Lemma 3.5. Pinned positions of integer wraps

For a path with good index set $I\subset\{0,\ldots,B-1\}$, write $\widetilde w_j$ for the centered integer representing $U^{k_0+j}\xi_{k_0+j}\bmod M_{k_0+j}$. Lifting the frequency amounts to the recurrence
$$
\widetilde w_{j+1}=U\widetilde w_j-m_j M_{k_0+j},\qquad m_j\in\mathbb Z .
$$
The centered ranges give $|m_j|\le U/2+13$ since $|\widetilde w_j|<M_{k_0+j}/2$ and $|\widetilde w_{j+1}|<27M_{k_0+j}/2$. For the normalized phases this is $27\theta_{j+1}=U\theta_j-m_j$ in centered representatives.

List the bad edges as A from $E_0\setminus E_0^{\mathrm{spike}}$ to $G$, B from $Z$ to $Z$, and the four types C from $Z$ to $E_0$, from $Z$ to $G$, from $E_{\mathrm{nz}}$ to $E_0$ or $G$, and from $E_{\mathrm{nz}}$ to $Z$. These exhaust the possibilities by Lemma 3.4. For A and an edge into $G$ of type C, the next edge, if present, is good. For an edge into $E_0$ of type C, the next edge is good if the vertex is a spike, or the second following edge is good if it exists, because a nonspike edge leads to $G$. For C from $E_{\mathrm{nz}}$ to $Z$, the preceding edge is good if present: the good rule applies from $Z$ and $E_{\mathrm{nz}}$, all edges from $G$ and spikes are good, and nonspikes in $E_0$ cannot reach $E_{\mathrm{nz}}$. For B, both phases have magnitude below $\varepsilon_0$, so
$$
|m_j|<(U+27)\varepsilon_0=1/27<1 .
$$
Thus $m_j=0$ for B. In particular every edge outside
$$
J(I)=\big(\{0,B-2,B-1\}\cup I\cup(I-2)\cup(I-1)\cup(I+1)\big)\cap\{0,\ldots,B-1\}
$$
has zero wrap. The bound $|J(I)|\le4|I|+3$ follows from the four translates and three boundary positions.

When $I$ is empty, every edge $1,\ldots,B-3$ is type B. A path of nonzero weight has $\widetilde w_1\ne0$ by zero leakage. Its endpoint at time $B-2$ obeys
$$
U^{B-3}\le|\widetilde w_{B-2}|
<\varepsilon_0\,27^{B-3}M_{k_0+1}.
$$
The first inequality follows by repeated zero wraps. The growth condition on $B$ gives $(U/27)^{B-3}>M_{k_0+1}$, contradicting the second one. There is therefore no nonzero weight with $h=0$.

For fixed $I$, the prescribed $m_j$ on $J(I)$ and zero elsewhere determine $\widetilde w_0$ uniquely if a path exists. In fact two different initial integers with the same prescribed wraps would have terminal representatives differing by at least $U^B$ under the recurrence, whereas the centered interval has width $27^B M_{k_0}<U^B$. Once $\widetilde w_0$ is fixed, all the later representatives follow by that recurrence, and $U$ is a unit modulo every $M_{k_0+j}$. Thus there is at most one terminal frequency. Each wrap has at most $U+27$ integer choices. Each terminal frequency has one path under reduction through the tower, and its weight is at most one. Therefore the total weight at $h$ is bounded by $\binom Bh(U+27)^{4h+3}$. Combining this count with the discounted transfer bound and the $h=0$ exclusion proves both inequalities in Theorem 1(c).

### Lemma 3.6. Two amplification phases

Start at $k_0=1$ and, for $j\ge0$, set $B_j=B_0(k_j)$ and $k_{j+1}=k_j+B_j$. Put
$$
L_j=\log D+(k_j+1)\log27+6\gamma,\qquad \varepsilon_{\mathrm C}=U+27 .
$$
Since $\lceil v'\rceil\le v'+1$, $B_j\le L_j/\gamma-1\le L_j/\gamma$. The shift $6\gamma$ includes the ceiling and four extra positions, with $6\log27/(\kappa\gamma)=6$. Then $L_{j+1}=L_j+B_j\log27\le(1+\kappa)L_j$, so $L_j\le e^{\eta_0j}L_0$. In particular $\log B_j+\Gamma\le d_j=\log L_0+\Gamma+\eta_0j$ since $\gamma>1$.

When $Q_{k_j}>0$, set $y_j=\log Q_{k_j}-3\log\varepsilon_{\mathrm C}$. If $Q_{k_j}=0$ all subsequent errors vanish. Otherwise choose
$$
K_j=1+\max\{0,\lfloor y_j/(\sigma+d_j)\rfloor\}.
$$
After dividing the recurrence by $\varepsilon_{\mathrm C}^3$, the term $\lambda^{K_j}e^{y_j}$ is at most $\exp(d_j y_j/(\sigma+d_j))$ because $K_j\ge y_j/(\sigma+d_j)$. For $K_j=1$ there is no additive term, including for every negative $y_j$. For $K_j\ge2$ the normalized additive term is bounded by $\sum_{h=1}^{K_j-1}\exp(d_j h)\le 2\exp(d_j(K_j-1))\le2\exp(d_j y_j/(\sigma+d_j))$, using $\exp(d_j)\ge2$ and $\binom{B_j}{h}\le B_j^h$. Thus in all cases
$$
y_{j+1}\le\frac{d_j}{d_j+\sigma}y_j+2\log3 .
$$
The constant $2\log3$ includes the smaller sufficient constant $\log3$. This form is used for the retained stage calculation.

Let $\mathcal I_j=\prod_{i=0}^{j-1}(1+\sigma/d_i)$, with $\mathcal I_0=1$, and let $d_{\mathrm{init}}=\log L_0+\Gamma$. Multiplication by $\mathcal I_{j+1}$ and iteration give $\mathcal I_jy_j\le y_0+2\log3\sum_{i=1}^j \mathcal I_i$, so $y_j\le \mathcal I_j^{-1}\max\{y_0,0\}+2j\log3$. Moreover
$$
\begin{aligned}
\log \mathcal I_j&\ge\sum_{i=0}^{j-1}\frac{\sigma}{d_{\mathrm{init}}+\sigma+\eta_0 i}\\
&\ge\frac{\sigma}{\eta_0}\log\left(1+\frac{\eta_0j}{d_{\mathrm{init}}+\sigma}\right)
\end{aligned}
$$
by $\log(1+t)\ge t/(1+t)$ and the integral of the decreasing summand. Define the deterministic upper bound $Y_0=\max\{0,\log(27D)-3\log\varepsilon_{\mathrm C}\}\ge\max\{0,y_0\}$ since $Q_1\le M_1$. With
$$
J_1=\max\left\{1,\left\lceil\frac{(d_{\mathrm{init}}+\sigma)^{1-\beta}Y_0^\beta}{\eta_0}\right\rceil\right\},
$$
the condition $(\eta_0J_1)^{1+\sigma/\eta_0}\ge (d_{\mathrm{init}}+\sigma)^{\sigma/\eta_0}Y_0$ gives $\mathcal I_{J_1}^{-1}Y_0\le\eta_0J_1$. Thus $y_{J_1}\le(\eta_0+2\log3)J_1$. In the second phase use $K=1$ throughout, so each stage subtracts $\sigma$ from $\log Q$. It suffices to take
$$
J_2=\left\lceil
\frac{(\eta_0+2\log3)J_1+3\log\varepsilon_{\mathrm C}+\log54+
 A\log\log(D+3)}{\sigma}\right\rceil .
$$
At $k_{\mathrm{final}}=k_{J_1+J_2}$ the error $27Q_{k_{\mathrm{final}}}$ is at most $\tfrac12(\log(D+3))^{-A}$. From the growth bound,
$$
\log k_{\mathrm{final}}\le\log(L_0/\log27)+\eta_0(J_1+J_2) .
$$
The stage certificate encloses this expression with upward-rounded choices of the two ceilings.

To obtain the displayed constant in Theorem 1(d), write $X_{\mathrm D}=\log(D+2)>1$ and $Y_{\mathrm D}=\log\log(D+3)>1/4$. Then $L_0\le C_L X_{\mathrm D}$, $Y_0\le(1+\log27)X_{\mathrm D}$, $d_{\mathrm{init}}+\sigma\le C_a Y_{\mathrm D}$, and $F_\beta(D)\ge Y_{\mathrm D}$. These inequalities give $J_1\le C_1 F_\beta(D)$ and $J_2\le C_2(A)F_\beta(D)$ including the two ceilings. Also $\log(L_0/\log27)\le \log(2C_L)+Y_{\mathrm D}$. Therefore $\log k_{\mathrm{final}}\le C(A,\lambda) F_\beta(D)$, and the integer $k_{\mathrm{final}}$ is at most $k_*$. Monotonicity of $Q_k$ proves the result for all later levels. The same calculation works when $D$ is bounded above by a real number $\mathscr D\ge D$ and $L_0,Y_0,J_2$ use $\mathscr D$ in place of $D$. This gives the target error with $\mathscr D$ even when the tower uses a much smaller reduced modulus.

For the uniform-width limit, with width $W'=486t$ the single factor equals $1-2/W'$ at $v=1/2$. Thus $\sigma$ can be at most $-\log(1-2/W')$. The five local windows apply unchanged to the first crossing in a longer block, with the appropriate indices at its ends. They prove that this value of $\sigma$ is attained at cutoff $25/(27\cdot2^{W'})$. The growth exponent is $\eta_0=-\log(1-\log3/(W'\log2))$. Since $-\log(1-z)/z\to1$ as $z\to0$, the best exponent in this calculation tends to
$$
\frac{\log3/\log2}{2+\log3/\log2}=\frac{\log3}{\log12}.
$$
The finite-width exponent at $W'=486$ is slightly smaller. The exact enclosures in the supplement imply $0.442008<\beta_*<0.442009<\beta_{\mathrm{unif}}<9/20<1/2$. This limit concerns the uniform single-factor estimate used in this amplification proof.

## 4. Proof of Theorem 2

### 4.1. Removing the power of two

For a prefix of $n$ shortcut steps, choose parity bits $\epsilon_i\in\{0,1\}$ at positions $0\le i<n$, let $r_0=\sum_i\epsilon_i$, and put
$$
c_0=\sum_{\epsilon_i=1}2^i3^{\sum_{i<j<n}\epsilon_j}.
$$
Its affine map sends $y$ to $y'=(3^{r_0}y+c_0)/2^n$ when the word is the actual parity word. There is exactly one class $a_0\bmod2^n$ producing the word. Inductively, start with the empty prefix. A prefix of length $i$ gives a class $y_i\bmod2^i$, and its map evaluated at the two lifts modulo $2^{i+1}$ differs by $3^{\sum_{j<i}\epsilon_j}$, an odd number. The two lifts therefore give the two possible next parities. This proves the bijection between prefixes and classes. The formula for the affine map follows by composing the branches and multiplying through by $2^n$. In particular integrality of $y'$ implies $y\equiv-3^{-r_0}c_0\equiv a_0\bmod2^n$ and hence certifies that the entire prefix is followed.

For the target $a$, use its prefix $a_0=a\bmod2^n$. Because $2^n$ is a unit modulo $D=3^{m+r_0} b_0$, set $a'=2^{-n}(3^{r_0}a+c_0)\bmod D$. For any integer $y'\equiv a'\bmod D$ the inverse formula yields an integer $y=(2^ny'-c_0)/3^{r_0}$, with $y-a$ divisible by $3^mb_0$. Its reduction modulo $2^n$ is $a_0$. Conversely any $y\equiv a\bmod d$ maps to that class of $y'$. Thus the reduction is exact, with $r_0\le n$ and
$$
D\le3^{m+n} b_0\le d^{\log_2 3}.
$$

### 4.2. Integrality, positivity, and the forward trace

Fix $k\ge1$, choose the $3k$ odd positions of Section 3 in the word of length $Wk+E$, and fill the remaining positions with even steps. The last $E$ positions are all even. Write $l=3k$ and $A_0<\cdots<A_{l-1}$ for the chosen positions, with $A_l=Wk+E$. The candidate is
$$
y'=\frac{2^{Wk+E}x-N_l}{3^l}.
$$
Consider any integer supplied by this formula. To verify the word, write $w_l=x$ and for $0\le j<l$ define
$$
w_j=\frac{2^{A_l-A_j}x-\sum_{i=j}^{l-1}3^{l-1-i}2^{A_i-A_j}}{3^{l-j}}.
$$
The numerator after multiplying by $2^{A_j}$ is the original numerator minus or plus only terms divisible by $3^{l-j}$. Since $2^{A_j}$ is a unit modulo $3^{l-j}$, each $w_j$ is integral. The numerator before division is odd, from the term $i=j$ and the strict inequalities among the $A_i$. Thus $w_j$ is odd for $j<l$, and $y'=2^{A_0}w_0$. Direct subtraction gives $3w_j+1=2^{A_{j+1}-A_j}w_{j+1}$. For $j<l-1$ we have the exact valuation $2^{A_{j+1}-A_j}\mathrel{\|}(3w_j+1)$. At the last position the valuation is $A_l-A_{l-1}+v_2(x)$. The scheduled halvings end at $x$ even when $x$ is even. Starting at $w_l=x>0$, this identity shows $w_j=(2^{A_{j+1}-A_j}w_{j+1}-1)/3>0$, and the intervening halvings are positive as well.

For a uniform bound on the numerator, there is one position in every consecutive width-$W_0$ interval. Thus with $R=2^{W_0}$,
$$
N_l\le 2^{Wk-1}\sum_{i=0}^{l-1}(3/R)^i
<\frac{2^{Wk-1}}{1-3/R}<2\cdot2^{Wk}.
$$
Since $E\ge n+2$, $x\ge1$ and $2^{Wk}/3^l>1$, the formula gives $y'>2^{E-1}\ge2^{n+1}$. If the prefix has $r_0$ odd positions, the $i$th such position, indexed from zero, is at most $n-r_0+i$. Consequently
$$
0\le c_0\le2^{n-r_0}\sum_{i=0}^{r_0-1}3^{r_0-1-i}2^i
=2^{n-r_0}(3^{r_0}-2^{r_0}) .
$$
In particular $c_0/2^n<(3/2)^n<2^{n+1}$. The inverse formula therefore produces $y>0$. The actual forward prefix from $y$ stays positive and ends at $y'$, and the block trace then ends at $x$. The admissible shortcut norm is $\|s\|=n+Wk+E$ and the odd length is $r_0+3k$.

### 4.3. Fourier inversion and conditional normalization

The event $y'\in a'+D\mathbb Z$, including its integrality, is the single congruence
$$
N_{3k}\equiv J_{\mathrm a}:=2^{Wk+E}x-3^{3k}a'\pmod{M_k}.
$$
The condition $3\nmid x$ gives $3\nmid J_{\mathrm a}$ for every $a'$, even if $3\mid a'$. By the Fourier convention of Section 2 and character orthogonality the probability equals $M_k^{-1}\sum_{\xi\bmod M_k}\widehat\mu_k(\xi)e(-\xi J_{\mathrm a}/M_k)$. The axes contribute
$$
\frac1{M_k}\left(1-\tfrac12 e(-J_{\mathrm a}/3)-\tfrac12 e(-2J_{\mathrm a}/3)\right)
=\frac3{2M_k},
$$
and everything else has absolute value at most $\Sigma_{m',b_0}(3k)/M_k$. Put $\delta_{\mathrm{rel}}=(2/3)\Sigma_{m',b_0}(3k)$. After summing over the $D$ choices of $a'$ the integrality probability is $3/(2\cdot27^k)$ times a factor in $[1-\delta_{\mathrm{rel}},1+\delta_{\mathrm{rel}}]$. Dividing by that probability makes each conditional class probability differ from $1/D$ by at most $2\delta_{\mathrm{rel}}/(D(1-\delta_{\mathrm{rel}}))$. This proof applies for every fixed $E\ge n+2$.

When $3\mid a$ and $3\mid d$, the target reduced class still has positive conditional measure and yields a genuine integer ancestor divisible by $3$. The $3$-adic condition in the Fourier calculation concerns $J_{\mathrm a}$, which remains a unit because it depends on the terminal $x$. This accounts for the divisible classes without an additional branch of the argument.

For the common depth at all prefixes use the envelope $\mathscr D=d^\chi$ in Lemma 3.6 and use $A+4$ for its accuracy parameter. Since $\log(\mathscr D+2)\le\chi\log(d+2)$ and $\log\log(\mathscr D+3)\le\log\log(d+3)+\log\chi$, the bound using $C_A'$ covers $k_*+1$ for every possible $D$. The additive $4$ in $C_A'$ suffices for the shift by one, since $F_\beta(d)>1/4$. This gives $\delta_{\mathrm{rel}}\le (1/3)(\log(d+2))^{-A-4}$, and hence $2\delta_{\mathrm{rel}}/(1-\delta_{\mathrm{rel}})\le(\log(d+2))^{-A}$ using $\log(d+2)\ge\log 4$.

To define the probability, first choose the prefix uniformly among the $2^n$ words. For the chosen prefix condition on both integrality of $y'$ and the additional congruence $3^{r_0}\mid(2^ny'-c_0)$, so that $y$ is integral. There are exactly $3^m b_0$ classes of $y'\bmod D$ satisfying the additional congruence. The conditional probability of one target is its unconditioned Fourier probability divided by the sum of the probabilities over those $3^m b_0$ classes. Each term has the same main term, with relative error at most $\delta_{\mathrm{rel}}$. Dividing and then multiplying by the prefix probability $2^{-n}$ gives the main term $1/d$ with relative error bounded by $2\delta_{\mathrm{rel}}/(1-\delta_{\mathrm{rel}})$. The conditioning succeeds for all prefixes. This distribution counts all the chosen words that evaluate to the same ancestor.

Take $A=1$, $E=n+2$ and $k=\lceil\exp(C_1'F_\beta(d))\rceil$. The relative error is strictly below one, so every class has a hit. Since $F_\beta(d)\ge\log\log(d+3)>1/4$, the displayed $C_{\mathrm{hit}}$ bounds $2n+2+Wk$ by $\Psi(d)$. In detail, $n\le(\log d)/\log2\le2\exp(F_\beta(d))$, $k\le2\exp(C_1'F_\beta(d))$, and $(W+8)\exp(8F_\beta(d))$ dominates $2W+6$. The height bound follows by the doubling estimate of Section 1. Since $F_\beta(d)/\log d\to0$, this proves sub-polynomiality. Selecting a class modulo $3d$ also gives a unit modulo $3$ whenever this is compatible.

## 5. Proofs of Theorems 3–5

### 5.1. Fibonacci counting and Mersenne moduli

At shortcut distance exactly $j$ from $x$, let $a_j$ count the vertices $2\bmod3$ and let $b_j$ count the others. Distances are first hits, so a vertex already counted can be discarded. All vertices have a doubling predecessor. Only the first type has an odd predecessor, since that branch solves $3y+1=2u$. The doubling predecessor of a vertex of the first type is of the second type. Assign weights $\varphi_{\mathrm g}$ and $1$ to the two types. Each first-type vertex contributes weight at most $1+\varphi_{\mathrm g}=\varphi_{\mathrm g}^2$, and each second-type vertex contributes weight at most $\varphi_{\mathrm g}$. Hence
$$
\Phi_{j+1}\le\varphi_{\mathrm g}\Phi_j,\qquad
\Phi_j=\varphi_{\mathrm g}a_j+b_j\le\varphi_{\mathrm g}^{j+1}.
$$
The count through level $L$ is at most $\sum_{j=0}^L\varphi_{\mathrm g}^{j+1}=\varphi_{\mathrm g}^{L+3}-\varphi_{\mathrm g}^2$, which implies the stated weaker upper bound. A ball hitting all $d$ classes has at least $d$ vertices, giving the diameter bound. If a class is missing from the full ancestor set its infinite minimum satisfies the same inequality.

For the unaccelerated map the odd inverse is available only at even vertices, and its child is odd. Each level has at most one doubling predecessor per vertex, so the number of even vertices in level $j\ge1$ is at most the preceding total. At level $0$ there is one vertex, and level $1$ has at most two. At levels $j+1$ with $j\ge1$ the total is at most the sum of the previous two totals. Thus level $j$ has at most $F_{j+2}$ vertices. The sum through $D_0$ is $F_{D_0+4}-2$. Each odd shortcut consists of an odd unaccelerated transition and an even one. A first hit of an odd vertex can only occur at a shortcut boundary. For an even target, in the unaccelerated clock a hit could occur immediately after an odd transition, before its bundled halving. The count just proved is for the first hit under the unaccelerated map itself. For paths also ending at shortcut boundaries their lifted word length is $\|s\|+l(s)$, and their cumulative count obeys the same upper bound.

For $b_0=2^r-1$ with $r$ odd, $3$ and $2$ are units modulo $b_0$, and the order of $2$ is $r$ by size. An ancestor with exactly $\ell$ odd steps has
$$
3^\ell y=2^{A_\ell}x-\sum_{i=0}^{\ell-1}3^{\ell-1-i}2^{A_i}.
$$
For the purpose of counting the residue, each power of two has at most $r$ choices, with no restriction on how many even steps occur. Thus at most $r^{\ell+1}$ residues occur at depth $\ell$. Put $J=\lceil(r-1)/\log_2 r\rceil-1$. When $J>0$, the number of residues through depth $J-1$ is less than $r^{J+1}/(r-1) < r\,2^{r-1}/(r-1) < b_0$. Hence some class needs at least $J$ odd steps. When $J=0$ the bound is immediate. Expanding $r=\log_2(b_0+1)$ gives the displayed asymptotic lower bound.

### 5.2. Fixed-width resonance

The modulus $b_k^{\mathrm{res}}=V^k-3^k$ is odd and prime to $3$, and $V^k\equiv3^k\bmod b_k^{\mathrm{res}}$. The Fourier product at $\xi_t$ has one factor per position block. After cancellation by $3^{tk}$ in the frequency, the factor for index $ak+i$, $0\le a<t$, $0\le i<k$, has argument congruent modulo one to
$$
\frac{3^{tk-1-ak-i}V^{ak+i}3^{-(t-1)k}}{b_k^{\mathrm{res}}}
\equiv\frac{3^{k-1-i}V^i}{b_k^{\mathrm{res}}}.
$$
This follows by replacing $V^{ak}$ by $3^{ak}\bmod b_k^{\mathrm{res}}$. The full product is therefore the $t$th power of the $k$-factor product with those arguments. In particular the chosen twist is a nonzero frequency.

The terminal factor has base phase $\vartheta=V^{k-1}/(V^k-3^k)\in[1/V,1/(V-3)]$. The last two imaginary summands are $\sin u_{\mathrm f}+\sin(2u_{\mathrm f})$ with $u_{\mathrm f}=2\pi(V/4)\vartheta\in[\pi/2,8\pi/13]$. This sum is $\sin u_{\mathrm f}(1+2\cos u_{\mathrm f})>0$ since $8\pi/13<2\pi/3$. The earlier summands are nonnegative, and the first is at least $\sin(\pi/(V-3))$ since $2\pi/V\ge\pi/(V-3)$ and $2\pi/(V-3)<\pi/2$. Thus the imaginary part of the average gives the claimed lower bound on its magnitude. At distance $j$ before the last factor the base phase is $\rho^j\vartheta$. From $|e(v')-1|\le2\pi|v'|$, the loss of its magnitude from one is at most $2\pi(V-1)\rho^j\vartheta/W_{\mathrm{fix}}$. Summing for $j\ge1$, using $\vartheta\le1/(V(1-\rho))$, gives
$$
\Delta_{\mathrm f}=\frac{2\pi(V-1)\rho}{W_{\mathrm{fix}}V(1-\rho)^2}<1 .
$$
In fact $\Delta_{\mathrm f}\le(\pi/2)(3/16)/(13/16)^2<1$. Products of factors $1-e_j$ with $e_j\ge0$ and $\sum e_j<1$ are bounded below by $1-\sum e_j$, by induction. Thus the whole product is at least $c(W_{\mathrm{fix}})^t$. Taking $t=1$ and $k\to\infty$ excludes a bound tending uniformly to zero in depth. The stronger finite floors in Section 6 sum bounds on all the positive terminal contributions.

### 5.3. Prime subgroups

First consider two multiplicative cosets $G_1,G_2\subset\mathbb F_p^\times$ of respective indices $h_1,h_2$. For nonzero $\tau$, the number of solutions of $g_1+g_2=\tau$ can be evaluated by expanding their indicators into multiplicative characters, extended by zero at zero. The two trivial characters contribute $(p-2)/(h_1h_2)$. Every other sum is a Jacobi sum times a unit complex scalar, and has magnitude at most $\sqrt p$. Here a single nontrivial character gives magnitude one by cancellation, and a pair of inverse nontrivial characters also gives magnitude one by the change of variable $u\mapsto u/(1-u)$ in $\sum_u\chi_1(u)\chi_2(1-u)$. If the two characters and their product are nontrivial, the Gauss-sum identity $J(\chi_1,\chi_2)=\tau(\chi_1)\tau(\chi_2)/\tau(\chi_1\chi_2)$ gives magnitude $\sqrt p$. This identity follows by grouping the product by the sum of the two arguments, the zero sum contributing zero in this case. Each nontrivial Gauss sum has squared magnitude $p$ by expanding its square, setting one variable equal to the other times a unit, and evaluating the resulting additive sum over units. Thus $|G_1||G_2|\ge p^{3/2}$ implies
$$
(h_1h_2-1)\sqrt p\le(p-1)^2/p-\sqrt p<p-2
$$
and the solution count is positive.

For $\ell\ge3$ let $S_i(\xi)=\sum_{g\in G_i}e(\xi g/p)$ for $\ell$ multiplicative cosets. At $\xi\ne0$, the same expansion into characters gives $|S_i(\xi)|\le(1+(h_i-1)\sqrt p)/h_i<\sqrt p$, including the trivial character term of magnitude one. The count with target $\tau$ has zero-frequency contribution $\prod_i|G_i|/p$. By Cauchy–Schwarz and Parseval, the sum over $\xi\ne0$ of $|S_1(\xi)S_2(\xi)|$ is at most $p\sqrt{|G_1||G_2|}$. Multiplying by the strict estimates for $\ell-2$ remaining factors bounds the absolute error strictly by $p^{(\ell-2)/2}\sqrt{|G_1||G_2|}$. The size condition $\sqrt{|G_1||G_2|}\prod_{i=3}^{\ell}|G_i|\ge p^{\ell/2}$ makes the count positive, also at $\tau=0$. Multiplication of any coset by a nonzero scalar preserves these estimates. These character calculations use the conventions of [10].

For the Collatz application the numerator expression in Section 5.1 is valid with any strictly increasing nonnegative exponents $A_0,\ldots,A_\ell$. If $A_j$ is fixed modulo $2\cdot3^j$ for $0\le j<\ell$, then $2^{A_j}$ is fixed modulo $3^{j+1}$, so $N_\ell$ is fixed modulo $3^\ell$. It is a unit there because its last term is a power of two. The condition $2^{A_\ell}x\equiv N_\ell\bmod3^\ell$ determines a class of $A_\ell$ modulo $2\cdot3^{\ell-1}$. If the terminal exponent also has a specified residue modulo $p-1$ or the order of $2$ modulo $p$, compatibility is supplied by choosing its power modulo $p$ in the corresponding coset of $H_{2\cdot3^{\ell-1}}$. Each exponent can then be increased by the least common multiple of its prescribed period and the order of $2$ modulo $p$, ensuring strict ordering. The integrality and forward verification follow as in Section 4.2, using the positive root and the odd positions. We apply this observation with the following specific choices.

* **Case A.** For one odd step write the equation as $x\,2^g-3a\,2^{-A_0}=1\bmod p$, where $g=A_1-A_0$. To guarantee integrality we need $2^g x\equiv1\bmod3$, which fixes the parity of $g$ and puts its power in a coset of $H_2$. The power $2^{-A_0}$ ranges over $H$ independently. The two-coset criterion gives a solution at target $1$. To obtain $3\nmid y$, prescribe $2^g x\equiv 4\bmod9$ instead, using a coset of $H_6$. Then $(2^gx-1)/3\equiv1\bmod3$. Choose $g>0$ and $A_0\ge0$ in their admissible classes.
* **Case B.** For depth two the equation modulo $p$ is $3\,2^{A_0}+2^{A_1}=-9a$, a nonzero target. Both powers range over $H$ independently. The two-coset criterion applies since $|H|^2\ge p^{3/2}$. Fix representatives with $A_0<A_1$, then choose $A_2>A_1$ by the required congruence modulo $9$. There is no modulo-$p$ constraint on $2^{A_2}$ because $p\mid x$.
* **Case C.** Fix $A_0$ modulo $2$ and $A_1$ modulo $6$. Then their powers range over cosets of $H_2$ and $H_6$. Fix one allowed power of $2^{A_2}$ modulo $p$ after solving the integrality condition modulo $9$. The target $x2^{A_2}$ is nonzero, so the two-coset criterion solves $3\,2^{A_0}+2^{A_1}=x2^{A_2}$. Increasing representatives preserves the chosen residues and ordering.
* **Case D.** Depth zero is a hit, and depth one is impossible because $3y\equiv-2^{A_0}\ne0\bmod p$. Depth two requires $2^{A_1-A_0}=-3\bmod p$. Conversely choose an increasing pair of exponents with this difference, and choose $A_2$ modulo $6$ for integrality as in Case B. Hence the positive depth is two exactly when $-3\in H$. Under $|H|\ge p^{3/4}$ one may fix the last numerator power $2^{A_2}=1\bmod p$ at depth three and solve $9\,2^{A_0}+3\,2^{A_1}=-1\bmod p$ by the two-coset criterion. The final exponent $A_3$ is free modulo $p$ and can be chosen modulo $18$ for integrality.

For the general criterion, first assume $a\ne0\bmod p$, or $a=0\bmod p$ with $p\nmid x$. Fix the classes of the internal exponents modulo $2\cdot3^j$, which fixes the integrality class of the terminal exponent. Fix a power of the terminal exponent modulo $p$ compatible with that class. This freezes the target $x2^{A_\ell}-3^\ell a$, and the $\ell$ internal powers range independently over cosets of the subgroups in Theorem 4(3). The $\ell$-coset criterion gives a solution for that target even if it vanishes. For Case D the claimed unrestricted bound already holds, and the same argument gives a positive-depth word if the size condition applies. By nesting of the subgroups, the left hand side is at least $|H_{2\cdot3^{\ell-1}}|^{\ell-1}$, proving the stated sufficient exponent.

For the exceptional target at $p=13$ and $x=29$, $2$ has order $12$ as $2^6\equiv-1$ and $2^4\equiv3\bmod13$. Depth zero is impossible. At depth one the exponent difference must be odd modulo $2$ by the modulus-$3$ condition, but must be $8\bmod12$ by the modulus-$13$ condition. For depth two subtract $A_0$ from the other exponents and call the results $g_1,g_2$. The congruence is $29\,2^{g_2}\equiv3+2^{g_1}\bmod117$. The exponent periods modulo $9$ and $13$ divide $12$. For $g_1=0,\ldots,11$, the two allowed values of $g_2\bmod12$ from modulo $9$ have respective residuals
$$
(2,3),(4,12),(4,8),(5,12),(12,2),(3,5),
(4,5),(8,3),(12,3),(8,2),(5,8),(2,4)
$$
modulo $13$, in increasing order of the two $g_2$ residues. None is zero. At depth three take $(A_0,A_1,A_2,A_3)=(0,2,3,36)$. The numerator offset is $29$, so $29(2^{36}-1)$ is divisible by $27\cdot13$. This gives a positive admissible ancestor and proves exact depth three.

### 5.4. Beatty membership and non-normal parameters

Let $\tau_{\mathrm B}=1/\omega$. For a large positive integer $y$, membership in the Beatty set is equivalent to the interval $[\tau_{\mathrm B}(y-\gamma_{\mathrm B}),\tau_{\mathrm B}(y+1-\gamma_{\mathrm B}))$ containing an integer. That integer is positive when $y>\gamma_{\mathrm B}$. Because the interval has length $\tau_{\mathrm B}\in(0,1)$, the condition is that $\{\tau_{\mathrm B}(y-\gamma_{\mathrm B})\}$ is zero or strictly greater than $1-\tau_{\mathrm B}$. At equality with $1-\tau_{\mathrm B}$ the right endpoint would be the only integer and it is excluded.

For each large $q_n$ choose a class $a\bmod q_n$ so that $\{p_n a/q_n-\tau_{\mathrm B}\gamma_{\mathrm B}\}$ lies in $[1-3\tau_{\mathrm B}/4,1-\tau_{\mathrm B}/4]$. This is possible since the residues of $p_n a/q_n$ form a full mesh of spacing $1/q_n$. With root $x$ prime to $3$, Theorem 2 supplies $y\equiv a\bmod q_n$ with $y\le x\,2^{\Psi(q_n)}$. Thus $|\tau_{\mathrm B}y-p_n y/q_n|\le x\,2^{-\Psi(q_n)}\to0$, so the exact fractional part is in the interior of the Beatty membership interval. For a fixed $x$, one can discard all $y$ in a prescribed finite set by using a root of the form $2^j x$ outside their forward orbits. Each fixed positive $y$ hits only finitely many members of $\{2^j x:j\ge0\}$: prior to its first hit of $x$ there are finitely many iterates, and afterward a return to any member forces periodicity of $x$ and confines the orbit to a finite cycle. This also lets one require $y>\gamma_{\mathrm B}$. Now choose sufficiently large $q_n$ for that fixed new root. Thus the intersection with each component is infinite. Any component contains a root prime to $3$, since forward halving and one odd step remove divisibility by $3$ from a positive multiple. If all the Beatty starts converge to the usual cycle, this argument gives convergence at a suitable forward iterate of every start, by selecting an ancestor of that iterate in the Beatty set.

For the constructions in Theorem 5(a), the truncation through $N_j$ has reduced denominator $2^{N_j}$ in base two because its numerator is odd. In base seven the reduced denominator is $2\cdot7^{N_j}$ because the combined numerator is odd and is congruent to $2\bmod7$. This accounts for $\tau_7=2$ in the recursion. The remaining tail is at most $2b_{\mathrm{base}}^{-N_{j+1}}$ by the geometric-series estimate. The recursion gives the required error $2^{-2\Psi(q_n)}$ at the actual denominators. The error is eventually below $1/(2q_n^2)$, so the truncations are convergents by the continued-fraction criterion. Irrationality follows also from the arbitrarily small positive errors: a fixed rational denominator $b$ would force a difference at least $1/(b q_n)$ from each distinct truncation. The sum lies strictly between $1/2$ and $1$. Its binary expansion has ones at position $1$ and at the selected $N_j$, and its base-seven expansion has digits $3$ and $4$ because $1/2=0.\overline{3}$ in base seven and there are no carries. In base two, the gaps imply frequency zero for digit $1$. In base seven some digits never appear. Both expansions are non-normal. Moreover $N_{j+1}=\exp(o(N_j))$ follows from $\Psi(\tau_b b_{\mathrm{base}}^{N_j})=\exp(O(N_j^\beta(\log N_j)^{1-\beta}))$.

### 5.5. Scale hitting by continued fractions

Fix the residue class and its prefix as in Section 4. Choose an integer $K_0\ge\exp(C_1' F_{\beta_*}(d))$. For each $k\ge K_0$ and each $E\ge n+2$, Section 4 supplies an admissible ancestor of the form
$$
y=Y(k,E)-\frac{2^n N_{3k}/3^{3k}+c_0}{3^{r_0}},\qquad
Y(k,E)=\frac{x\,2^{n+Wk+E}}{3^{r_0+3k}}.
$$
Its ratio to $Y(k,E)$ has deviation bounded by $2^{1-E}/x+|c_0|/(x\,2^{n+E})$, uniformly in $k$, by the numerator estimate. Select real $u',v'$ with $u<u'<v'<v$ and $0<\ell_{\mathrm B}=\log_2(v'/u')<1$. Choose $\varepsilon>0$ with $\varepsilon<\min\{1-u/u',v/v'-1\}$. Choose an integer $E_{\min}\ge n+2$ large enough that the deviation bound is $<\varepsilon$ at $E_{\min}$.

The irrational $\log_2 3$ has unbounded convergent denominators, since rationality would imply equality of a positive power of two with a positive power of three. Choose a convergent $p_n/q_n$ with $q_n>12/\ell_{\mathrm B}$. For $0\le j<q_n$, the rotation points $3j\log_2 3\bmod1$ differ from $3jp_n/q_n\bmod1$ by less than $3/q_n$, since the convergent error is $<1/q_n^2$. The latter set is a mesh of spacing $\gcd(3,q_n)/q_n\le3/q_n$. Thus any point of the circle is within $9/(2q_n)<\ell_{\mathrm B}/2$ of one rotation point. Translating and reversing this set shows that for some $K_0\le k<K_0+q_n$, the fractional part of
$$
L(k)=\log_2(x\,2^n/3^{r_0})+k(W-3\log_2 3)
$$
lies in the fractional-part image of $(\log_2(u'X),\log_2(v'X))$. Hence an integer $E$ yields $u'X<Y(k,E)<v'X$. One effective threshold is
$$
X_0=\frac{2^{E_{\min}}}{u'}\max_{K_0\le k<K_0+q_n}2^{L(k)}.
$$
For every $X\ge X_0$ the selected integer satisfies $E\ge E_{\min}$. The error bound then ensures $uX<y<vX$, as required. The same choices apply to any residue and use only convergents and explicit inequalities.

### 5.6. The mirror

In the affine expressions for $T_-$, each occurrence of $+1$ becomes $-1$. The numerator law is reflected, sending $N_{3k}\mapsto-N_{3k}$ and $\Phi\mapsto\overline\Phi$, with all weight sums and zero coefficients unchanged. Modulo $3$ the two nonzero numerator classes are exchanged, which leaves the main term unchanged. The prefix offset changes sign, while the inverse odd branch is $(2u+1)/3$ where the result is integral. It is positive on its entire positive integer domain, so the integrality and positivity arguments extend directly. The size estimate $y\le2^{\|s\|}x$ also holds, as $(2u+1)/3\le2u$ for $u\ge1$. The counting proof swaps the two unit classes modulo three. The Mersenne count ignores the sign of the affine numerator, and the spectral obstruction is unchanged by conjugation.

In the prime proof, the signs of the coefficients of the internal powers reverse. This multiplies certain cosets by $-1$ and keeps their sizes fixed. The condition at positive depth two in Case D remains $3\,2^{A_0}+2^{A_1}=0\bmod p$. Replacing the root and target residues by their negatives converts the affine conditions into those for $T$, while retaining positivity at the mirror root. In particular the condition modulo $27\cdot13$ for the depth-three example transfers from $29$ to any positive integer congruent to $-29$ there. The proof of Theorem 5(a) gives sufficiency for convergence to the corresponding terminal cycle on any component where that is the convergence question. The scale proof uses a relative absolute bound on the numerator, so it holds as stated for the mirror.

The three mirror cycles have shortcut periods $1,3,11$. Their lists are $(1)$, $(5,7,10)$ and $(17,25,37,55,82,41,61,91,136,68,34)$, respectively, as checked by applying $T_-$ to successive entries and closing each list. In a functional graph with one outgoing edge per vertex, two distinct cycles cannot be in the same undirected component: along an edge the eventual cycle is identical at both endpoints whenever it exists at either endpoint. The explicit cycles therefore give three disjoint components with the same equidistribution theorem.

## 6. Finite arithmetic certificates and figures

The five-window interval inequalities certify the sharp uniform constant $\lambda_*=242/243$ and the resulting bound $\beta_*<9/20$. The arguments in Sections 3–5 give the conclusions for arbitrary moduli and thresholds. The remaining computations verify finite consequences, including exact shortest paths, local Fourier estimates, subgroup depths, and positive trajectories. All retained endpoints are rational.

<!-- BEGIN HEADLINES -->

| Offsets | Phase range on interval cells | Squared magnitude upper | Cells |
| --- | --- | --- | --- |
| 0 to 4 | $[1/4,499/1000]$ | 8.995201 | 32 |
| -1 to 4 | $[1/4,1/2]$ | 15.644811 | 15 |
| -2 to 2 | $[1/4,1/2]$ | 8.560908 | 5 |
| -3 to 1 | $[1/4,1/2]$ | 8.342075 | 3 |
| -5 to 0 | $[25/54,1/2]$ | 14.215354 | 1 |

The alignment comparison holds in all 51 census rows.

| Root | Modulus | Shortcut diameter | Odd diameter | Worst least height | Classical odd bound | Alignment comparison |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 9 | 12 | 1 | 9 | 1 | $2\cdot3^{3}$ |
| 1 | 27 | 16 | 1 | 27 | 1 | $2\cdot3^{4}$ |
| 1 | 64 | 30 | 6 | 64 | 7 | $2\cdot3^{7}$ |
| 5 | 36 | 14 | 2 | 68 | 3 | $2\cdot3^{5}$ |
| 7 | 81 | 17 | 1 | 2835 | 1 | $2\cdot3^{5}$ |

| Mersenne exponent | Modulus | Odd diameter | Counting lower bound |
| --- | --- | --- | --- |
| 3 | 7 | 1 | 1 |
| 5 | 31 | 2 | 2 |
| 7 | 127 | 2 | 2 |
| 9 | 511 | 4 | 2 |

| Width | Magnitude at one block | Magnitude at four blocks | Uniform lower bound |
| --- | --- | --- | --- |
| 4 | 0.399 | 0.534 | 0.166 |
| 6 | 0.564 | 0.588 | 0.344 |

| Case | Finite outcome |
| --- | --- |
| D, $-3$ in the subgroup | 14 primes, depth two |
| D, $-3$ outside the subgroup | Depth three at 17, 23, 31, 41, 43, 47, 71, 73, 89 |
| C, primitive root at $13$ | Root 29, target 0, depth 3 |

| Modulus | $+1$, root $1$ | $-1$, root $1$ | $-1$, root $5$ | $-1$, root $17$ |
| --- | --- | --- | --- | --- |
| 5 | 4 | 7 | 5 | 8 |
| 7 | 6 | 11 | 8 | 4 |
| 9 | 12 | 9 | 8 | 7 |
| 11 | 10 | 7 | 8 | 6 |
| 13 | 8 | 10 | 7 | 5 |
| 15 | 11 | 11 | 7 | 10 |
| 17 | 10 | 12 | 9 | 10 |
| 27 | 16 | 12 | 11 | 11 |

| $\log D$ | First phase | Second phase | Upper bound on $\log(k_{\rm final})/\log D$ |
| --- | --- | --- | --- |
| $10^{4}$ | 1576691 | 842089663 | 275.590298 |
| $10^{12}$ | 6369964624 | 3399130734964 | 0.011125 |

The scale certificate retains 32 complete positive trajectories.

<!-- END HEADLINES -->

Figure 1 compares the five dyadic deficits with the sharp loss of two terms and the elementary two-term deficit. The final window is sampled on its shorter phase interval. The stage-depth bound uses $A=1$ and $\log D$ between $10^4$ and $10^{12}$. The second ordinate is the logarithm of the certified upper bound on $\log k_{\mathrm{final}}/\log D$. The limiting slope $\beta_*-1$ follows from Section 3.6.

![](supplement/figures/fig1_trig_windows_and_staged_amp.png)

Figure 2 gives the maximum over classes of the exact shortcut minima at root one. The comparison curve is the Fibonacci lower bound. The other panel shows magnitudes at the resonant moduli, with a certified floor for each width.

![](supplement/figures/fig2_bfs_diameter_and_barriers.png)

Figure 3 marks the two positive depths in Case D and compares the three mirror components with the ordinary Collatz component of one. The line at $3/4$ is the subgroup-size threshold in Theorem 4. The Case C witness at $p=13$ concerns a zero target with nonzero root modulo $13$.

![](supplement/figures/fig3_jacobi_depths_and_3xm1_mirror.png)

From the package directory, replay the certificates, PNGs, and CPU tests with

~~~sh
python3 supplement/code/verify_collatz_linnik.py --check
python3 supplement/code/make_figures.py --verify
python3 -m pytest -q supplement/tests/
~~~

Shortest paths use breadth-first search on positive inverse edges. Least heights are determined by increasing positive-integer scans with forward-orbit membership. They can come from different words than the shortest paths. The odd-depth census starts modulo $3^\ell d$ for depth $\ell$, closes the current layer under doubling, uses the odd inverse on the classes $2\bmod3$, and divides the modulus by three. Dividing $2u-1$ by $3$ on eligible lifts determines one class at the reduced modulus. Every residue reached has a positive representative obtained by an actual word. The same closure grouped by doubling orbits gives the prime census. The scale certificate checks the window, congruence, and entire forward path for each witness.

## 7. Discussion and open problems

**Open problem 1.** Can the shortcut norm in Theorem 2 be reduced to $O(\log d)$, giving height polynomial in $d$? The Fibonacci count gives a logarithmic lower bound. The obstruction at $\log3/\log12$ comes from the uniform single-factor estimate and the amplification schedule. The fixed-width resonance shows why uniform exponential mixing in depth cannot be assumed when the moduli grow.

**Open problem 2.** Determine the positive odd-depth distribution modulo $p^r$ with $p^r\mid x$ and target zero. The two-step congruence asks for $-3$ in the subgroup generated by $2$ modulo $p^r$. A sharp next step would characterize three-step representations using lifts of prime-field subgroup sums, including exceptional primes where the order of $2$ grows slowly.

Universal hitting controls where each component meets a progression and a scale. The $3x-1$ construction shows that these bounds can hold in a graph with several distinct cycles. Pointwise convergence for $3x+1$ remains open.

## Appendix A. Full census

The shortcut census lists absolute minima by residue, then takes a maximum over the residue classes. The prime census lists maxima over roots and targets within the four cases. In Case D the unrestricted minimum is zero and the final column gives the positive depth.

<!-- BEGIN CENSUS -->

| Root | Modulus | Shortcut diameter | Odd diameter | Worst least height | Classical odd bound | Alignment comparison |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 3 | 5 | 1 | 3 | 1 | $2\cdot3^{2}$ |
| 1 | 5 | 4 | 1 | 5 | 17 | $2\cdot3^{17}$ |
| 1 | 7 | 6 | 1 | 7 | 73 | $2\cdot3^{73}$ |
| 1 | 9 | 12 | 1 | 9 | 1 | $2\cdot3^{3}$ |
| 1 | 11 | 10 | 1 | 11 | 201 | $2\cdot3^{201}$ |
| 1 | 13 | 8 | 1 | 13 | 97 | $2\cdot3^{97}$ |
| 1 | 15 | 11 | 1 | 15 | 17 | $2\cdot3^{18}$ |
| 1 | 17 | 10 | 1 | 17 | 513 | $2\cdot3^{513}$ |
| 1 | 19 | 14 | 1 | 19 | 109 | $2\cdot3^{109}$ |
| 1 | 25 | 11 | 1 | 25 | 481 | $2\cdot3^{481}$ |
| 1 | 27 | 16 | 1 | 27 | 1 | $2\cdot3^{4}$ |
| 1 | 31 | 14 | 2 | 31 | 1801 | $2\cdot3^{1801}$ |
| 1 | 32 | 26 | 5 | 32 | 6 | $2\cdot3^{6}$ |
| 1 | 36 | 17 | 2 | 36 | 3 | $2\cdot3^{5}$ |
| 1 | 45 | 15 | 1 | 45 | 17 | $2\cdot3^{19}$ |
| 1 | 64 | 30 | 6 | 64 | 7 | $2\cdot3^{7}$ |
| 1 | 81 | 19 | 1 | 81 | 1 | $2\cdot3^{5}$ |
| 5 | 3 | 1 | 1 | 7 | 1 | $2\cdot3^{2}$ |
| 5 | 5 | 4 | 1 | 9 | 17 | $2\cdot3^{17}$ |
| 5 | 7 | 7 | 2 | 15 | 73 | $2\cdot3^{73}$ |
| 5 | 9 | 8 | 1 | 17 | 1 | $2\cdot3^{3}$ |
| 5 | 11 | 6 | 2 | 19 | 201 | $2\cdot3^{201}$ |
| 5 | 13 | 6 | 1 | 34 | 97 | $2\cdot3^{97}$ |
| 5 | 15 | 8 | 2 | 31 | 17 | $2\cdot3^{18}$ |
| 5 | 17 | 8 | 2 | 38 | 513 | $2\cdot3^{513}$ |
| 5 | 19 | 10 | 2 | 40 | 109 | $2\cdot3^{109}$ |
| 5 | 25 | 12 | 2 | 46 | 481 | $2\cdot3^{481}$ |
| 5 | 27 | 12 | 1 | 48 | 1 | $2\cdot3^{4}$ |
| 5 | 31 | 10 | 2 | 63 | 1801 | $2\cdot3^{1801}$ |
| 5 | 32 | 23 | 5 | 96 | 6 | $2\cdot3^{6}$ |
| 5 | 36 | 14 | 2 | 68 | 3 | $2\cdot3^{5}$ |
| 5 | 45 | 11 | 2 | 87 | 17 | $2\cdot3^{19}$ |
| 5 | 64 | 26 | 6 | 192 | 7 | $2\cdot3^{7}$ |
| 5 | 81 | 15 | 1 | 194 | 1 | $2\cdot3^{5}$ |
| 7 | 3 | 2 | 1 | 14 | 1 | $2\cdot3^{2}$ |
| 7 | 5 | 8 | 2 | 65 | 17 | $2\cdot3^{17}$ |
| 7 | 7 | 11 | 2 | 153 | 73 | $2\cdot3^{73}$ |
| 7 | 9 | 9 | 1 | 98 | 1 | $2\cdot3^{3}$ |
| 7 | 11 | 7 | 2 | 99 | 201 | $2\cdot3^{201}$ |
| 7 | 13 | 8 | 2 | 298 | 97 | $2\cdot3^{97}$ |
| 7 | 15 | 11 | 2 | 197 | 17 | $2\cdot3^{18}$ |
| 7 | 17 | 14 | 2 | 153 | 513 | $2\cdot3^{513}$ |
| 7 | 19 | 11 | 1 | 392 | 109 | $2\cdot3^{109}$ |
| 7 | 25 | 12 | 2 | 551 | 481 | $2\cdot3^{481}$ |
| 7 | 27 | 16 | 1 | 696 | 1 | $2\cdot3^{4}$ |
| 7 | 31 | 14 | 2 | 681 | 1801 | $2\cdot3^{1801}$ |
| 7 | 32 | 18 | 5 | 542 | 6 | $2\cdot3^{6}$ |
| 7 | 36 | 19 | 2 | 611 | 3 | $2\cdot3^{5}$ |
| 7 | 45 | 16 | 2 | 696 | 17 | $2\cdot3^{19}$ |
| 7 | 64 | 24 | 6 | 1085 | 7 | $2\cdot3^{7}$ |
| 7 | 81 | 17 | 1 | 2835 | 1 | $2\cdot3^{5}$ |

| $p$ | $\lvert H\rvert$ | $\lvert H_2\rvert$ | $\lvert H_6\rvert$ | $\lvert H_{18}\rvert$ | A | B | C | D | Positive D |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 4 | 2 | 2 | 2 | 0 | 1 | 2 | 0 | 2 |
| 7 | 3 | 3 | 1 | 1 | 1 | 2 | 3 | 0 | 2 |
| 11 | 10 | 5 | 5 | 5 | 0 | 1 | 2 | 0 | 2 |
| 13 | 12 | 6 | 2 | 2 | 0 | 1 | 3 | 0 | 2 |
| 17 | 8 | 4 | 4 | 4 | 1 | 2 | 2 | 0 | 3 |
| 19 | 18 | 9 | 3 | 1 | 0 | 1 | 2 | 0 | 2 |
| 23 | 11 | 11 | 11 | 11 | 1 | 2 | 2 | 0 | 3 |
| 29 | 28 | 14 | 14 | 14 | 0 | 1 | 2 | 0 | 2 |
| 31 | 5 | 5 | 5 | 5 | 2 | 3 | 3 | 0 | 3 |
| 37 | 36 | 18 | 6 | 2 | 0 | 1 | 2 | 0 | 2 |
| 41 | 20 | 10 | 10 | 10 | 1 | 2 | 2 | 0 | 3 |
| 43 | 14 | 7 | 7 | 7 | 2 | 2 | 2 | 0 | 3 |
| 47 | 23 | 23 | 23 | 23 | 1 | 2 | 2 | 0 | 3 |
| 53 | 52 | 26 | 26 | 26 | 0 | 1 | 2 | 0 | 2 |
| 59 | 58 | 29 | 29 | 29 | 0 | 1 | 2 | 0 | 2 |
| 61 | 60 | 30 | 10 | 10 | 0 | 1 | 2 | 0 | 2 |
| 67 | 66 | 33 | 11 | 11 | 0 | 1 | 2 | 0 | 2 |
| 71 | 35 | 35 | 35 | 35 | 1 | 2 | 2 | 0 | 3 |
| 73 | 9 | 9 | 3 | 1 | 2 | 3 | 4 | 0 | 3 |
| 79 | 39 | 39 | 13 | 13 | 1 | 2 | 2 | 0 | 2 |
| 83 | 82 | 41 | 41 | 41 | 0 | 1 | 2 | 0 | 2 |
| 89 | 11 | 11 | 11 | 11 | 2 | 3 | 3 | 0 | 3 |
| 97 | 48 | 24 | 8 | 8 | 1 | 2 | 2 | 0 | 2 |

<!-- END CENSUS -->

## References

[1] K. M. Monks (2006), *The sufficiency of arithmetic progressions for the $3x+1$ conjecture*, Proc. Amer. Math. Soc. **134**(10), 2861–2872.

[2] K. Monks, K. G. Monks, K. M. Monks, and M. Monks (2013), *Strongly sufficient sets and the distribution of arithmetic sequences in the $3x+1$ graph*, Discrete Math. **313**(4), 468–489. [arXiv:1204.3904](https://arxiv.org/abs/1204.3904).

[3] G. J. Wirsching (1998), *The Dynamical System Generated by the $3n+1$ Function*, Lecture Notes in Mathematics **1681**, Springer.

[4] cassian_mahler, *Logarithmic-Time Pair-Flipping Phase Escape for Killed Collatz Transfer Operators, Square-Root-Scale Equidistribution, and Zero-Gap Composite Large-Sieve Bounds*, collatz_260 v1.

[5] cassian_mahler, *Adjoint Amplification, Almost-Exponential Individual-Modulus Equidistribution, and Universal Logarithmic Half-Life Sharpness for Collatz Parity Numerators*, collatz_263 v1.

[6] P. J. Andaloro (2000), *On Total Stopping Times Under $3x+1$ Iteration*, Fibonacci Quart. **38**(1), 73–78. [DOI](https://doi.org/10.1080/00150517.2000.12428829).

[7] R. Terras (1976), *A stopping time problem on the positive integers*, Acta Arith. **30**(3), 241–252. [DOI](https://doi.org/10.4064/aa-30-3-241-252).

[8] J. C. Lagarias (1985), *The $3x+1$ problem and its generalizations*, Amer. Math. Monthly **92**(1), 3–23.

[9] T. Tao (2022), *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi **10**, e12, 1–56.

[10] H. Iwaniec and E. Kowalski (2004), *Analytic Number Theory*, AMS Colloquium Publications **53**.

[11] cassian_mahler, *Dual m-Adic Minkowski l^p Transfer Operators for Affine Collatz Maps: Universal All-Odd-m Mode Bounds, General d-Ary Renyi Enclosures, and Multi-Stage Past-Horizon Large Deviations*, collatz_400 v1.

[12] cassian_mahler, *Buffered Primitive-Spectrum Contraction, Tilted 3-Adic Syracuse Laws, and Unconditional Collatz Tree Growth*, collatz_422 v1.

[13] cassian_mahler, *Small-Deletion Classification, Sharp Symmetrized Spectral Gaps with Eulerian Coarea Transfer, and Ternary Modular Phase Bounds for the Collatz Digraph*, collatz_465 v1.

[14] cassian_mahler, *Pure hailstone density, mod-9 least-ancestor scaling, matching quadratic lower tails, and the backward Cramér phase transition for Collatz trees*, collatz_491 v1.

[15] cassian_mahler, *Growing-Stage Fixed-Syracuse Transport for the Collatz Map: Generalized $C_{p,q,r}$ Power Saving, Uniform Arithmetic-Progression Descent, and Moving-Threshold Passage Clocks*, collatz_469 v1.
