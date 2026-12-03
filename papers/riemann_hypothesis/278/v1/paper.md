# The final estimates of Liu's arrangement of the Alpöge construction and chains of length x^c, 1/2 < c < 1: an unconditional obstruction from a verified finite computation

## 0. The Riemann hypothesis declaration, the route, and the result

Alpöge's proposed Riemann-hypothesis development contains the source declaration `riemannHypothesis : RiemannHypothesis := rhOfAll` (commit a172c464fd4bcfc4f53e394dcba45d742b1409a6; Comparator has not been run on it). Sernau's shorter arrangement (repository `lsernau/grh-lean`, commit 72fead102f66) reaches Dirichlet GRH and RH with the same strategy, and B. Liu has written that arrangement out in prose [3]. The endpoint claims are those of the developments and of Liu's account; we verify none of them here.

In Liu's arrangement the zeros enter through one one-sided bound. For admissible $(q_0,d)$, that is $18480 \mid q_0$ and $d \equiv q_0/2-1 \pmod{q_0}$ prime, it reads $R_{d,q_0}(x) \le C\,x^{-1/2+6\varepsilon}$ for a weighted prime remainder (Liu §3.6, Prop. 47.1, §46). The exponent $1/2$ comes from a chain of $m \asymp \sqrt x$ theta lifts. Paper 268 [8] located where the proof's error budgets force $m \le x^{1/2+O(\varepsilon)}$, and proved, assuming GRH and a central-zero condition, that the final estimates cannot all hold for longer chains.

**Result.** We remove both assumptions at the admissible pair $(q_0,d) = (18480, 9239)$:
- **An analytic criterion (Lemma 2.1).** If no twist $L(s,\chi\chi_d)$, $\chi \bmod q_0$, vanishes at $s = 1/2$ or on the real interval $(1/2,1)$, then $R_{d,q_0}(x) > x^{-1/2-\eta}$ for arbitrarily large $x$, for every $\eta > 0$. No GRH is needed.
- **A finite verification (Theorem 3.1).** At $(18480, 9239)$ the hypotheses of the criterion hold. This is proved by a computer-assisted computation in ball arithmetic: $|L(s,\psi)| > 2.2\times10^{-4}$ for all $s \in [1/2,1]$ and all 3840 primitive characters $\psi$ inducing $\chi\chi_d$.
- **The obstruction (Theorem 4.1).** At that pair, for the data of Liu §4 with chain length $m = 2^{\lceil c\log_2 x\rceil}$, $1/2 < c < 1$, and $\varepsilon$ small, positivity of the target dimension and the conclusions of Liu's Propositions 5.1-5.2 cannot all hold for all large $x$. Some of them fail at arbitrarily large scales. This is unconditional.

So in Liu's arrangement, a chain of length $2^{\lceil c\log_2 x\rceil}$ with $1/2 < c < 1$ (and $\varepsilon$ small in terms of $c$) is excluded at the level of the final estimates together with positivity of the target dimension, and not only for the stated budgets. The argument does not identify the failing member of the conjunction; Paper 268 lists the explicit budgets involved. Nothing here proves or disproves RH.

**What the exposition makes explicit.** Neither Lean development states that the exponent $1/2$ is sharp for its own final estimates. Here this becomes a theorem, by combining a classical Landau argument with a finite certificate whose hypotheses are exactly what the argument needs: non-vanishing at the centre, and absence of real zeros, for one finite family of twists.

**Relation to Paper 268.** Paper 268 (version 2) is the budget analysis, and it proves the obstruction under GRH and $k(1/2) \le 0$. This paper supplies the finite verification and the GRH-free criterion. We repeat the definitions we need, and cite Paper 268 for the budget inventory.

## 1. The remainder, the final estimates and the modified data

**The remainder.** Fix $q_0$ with $18480 \mid q_0$ and a prime $d \equiv q_0/2-1 \pmod{q_0}$; such a pair is *admissible*. Let $\chi_d(n) = (n/d)$ be the quadratic character modulo $d$. Following Liu (§1, §2.1),

$$
R_{d,q_0}(x) = \sum_{n\le x,\ n\equiv 1\ (q_0)} \Lambda(n)(1-\chi_d(n))(n^{-1}-x^{-1}) - \frac{\log x}{\varphi(q_0)} - c_{d,q_0},
$$

with Liu's constant $c_{d,q_0}$ (Liu §46). Liu reduces Dirichlet GRH to bounds $R_{d,q_0}(x) \le C x^{-1/2+\delta}$ for every fixed admissible pair and every $\delta > 0$: a hypothetical zero $\rho$ with $\operatorname{Re}\rho > 1/2$ is induced to modulus $q_0 = 18480q$, Liu's Proposition 46.2 selects a prime $d$ for which the twists are zero-free in a box around $\rho$, and the one-sided bound at that pair excludes $\rho$.

**The final estimates.** We use only Liu's §2.2, §4 and §5 (Propositions 5.1-5.3). Liu's text should be consulted for the automorphic objects themselves. Fix $0<\varepsilon<1/100$; the scale $x$ is an integer.
- *Parameters (Liu §2.2, §4).*
  - $m$ is the least power of $2$ that is at least $\sqrt x$, so $\sqrt x\le m<2\sqrt x$;
  - $r$ is the least power of $3$ that is at least $x^5$, and $k=r+1-m$;
  - $s=22\log_2m$, $Q=2^s=m^{22}$, $L_0=3^{\lfloor\log_3 s\rfloor+4}$ and $q_1=3L_0Qq_0$;
  - $E=K(\zeta_{q_1})$ with $K=\mathbb{Q}(\sqrt{-d})$, and $f$ is the number of real places of $E^+$, so $f=\varphi(q_0)\cdot 3L_0Q$;
  - $W=x^{\varepsilon/6}$, $x_1=\lfloor e^W\rfloor$, $b$ the least multiple of $q_1x_1$ exceeding $e^{W^6}$, $B=\log b=W^6+O(1)$ and $a=xb$;
  - $M=p_0p_1$ is the product of two level primes in $[b^{10},b^{11}]$, and $N$ is a third level prime with $mB\le\log N\le25mB$.
- *Weights.* Let $\Phi_a$ be the fibre of $1$ over $q_0$ among the infinite places (indexed by $(\mathbb Z/q_1)^\times$), so $u=|\Phi_a|=3L_0Q$. A set $T$ of $v=|T|$ places is chosen in the fibre of $-1$ by a Behrend-type construction (Liu §4), with $u/v\le B$. The weight of a prime $n$ is read at $\langle -n\rangle\tau$, and the two fibres together select $n\equiv1\pmod{q_0}$ (Liu §5). The weights are $\kappa_\tau=b$ on $T$ and $a/x_1$ elsewhere. The prime sums over $n\le a$ in Liu §5 therefore cut off at $n\le a/b=x$ on $T$ and at $n\le x_1$ elsewhere. They give the exact identity

$$
\mathcal R = a v\,\bigl(R_{d,q_0}(x)-R_{d,q_0}(x_1)\bigr) + a u\,R_{d,1}(x_1).
$$

We write $\mathcal R$ for this total remainder of the chain, to keep it apart from $R_{d,q_0}$.
- *Constants (Liu §5).* $L=faB^4$, $I_0=10\log(1+2b^2)\,faB^3$, and the main amount $A=mk\sum_\tau\bigl(\log(\kappa_\tau!)+\kappa_\tau\log(M/\Omega)-S(\kappa_\tau,\tau)\bigr)\ge0$, with $\Omega$ and the prime sums $S$ as in Liu §5.
- *Covolume and index.* For a tuple $y$ in the target space $V$ ($D=\dim V$), $\mathrm{Cov}(y)\le c'$ means $\det\mathrm{Gram}(\sigma\Theta_1y)\le e^{c'}$ for every $\sigma\in\mathrm{Aut}(\mathbb C)$. $\mathrm{Ind}(y)\le\delta$ means that there are $a_\ell\ge0$ with $\sum_{\ell\in U}a_\ell\log\ell\le\delta$ for every finite set $U$ of primes, with $a_\ell$ independent of the embedding over $\ell$, together with matrices $U_\kappa\in M_n(\mathcal O_\kappa)$ (normalised by $v_\kappa(\ell)=1$) with $v_\kappa(\det U_\kappa)\le a_\ell$ such that $(\Theta_\xi y)U_\kappa$ has integral columns at each coefficient place $\kappa\mid\ell$. The same $U_\kappa$ must work for every allowed twist $\xi$ with $\ell\nmid q_\xi$ (Liu §5).
- *The three final estimates (Liu Propositions 5.1 and 5.2).*
  - (N) There is a set $\mathcal S$ of integral forms in the ramified source $S$ with $\operatorname{span}\mathcal S=S$ such that $\|\sigma\Theta_1P_g\phi\|^2\le e^{A-m\mathcal R+L}$ for all $\phi\in\mathcal S$, $g\in G$ and $\sigma\in\mathrm{Aut}(\mathbb C)$.
  - (I) Independent tuples of their images, for $g$ in a set $t$ of translates, have $\mathrm{Ind}\le 2|t|\dim(S)faB^3$, and $t$ can be chosen with $|t|\dim S\le 5D\log(1+2b^2)$ and $\dim\sum_{g\in t}P_g(S)\ge(1-4/b^2)D$.
  - (Det) For every independent tuple $y\in V^n$ with $n\ge(1-4/b^2)D$, $\mathrm{Cov}(y)\le c'$ and $\mathrm{Ind}(y)\le\delta$ imply $D(A-3L)\le c'+2\delta$.
- *The cancellation (Liu Proposition 5.3).* Choose a basis $y$ of the span from the images, so that $(1-4/b^2)D\le n\le D$. Hadamard's inequality and (N) give $\mathrm{Cov}(y)\le n(A-m\mathcal R+L)$, and (I) gives $\mathrm{Ind}(y)\le DI_0$. Then (Det) gives

$$
n m\mathcal R \le (n-D)(A+L) + D(4L+2I_0) \le D(4L+2I_0).
$$

With $D>0$, $n\ge D/2$ and $I_0\le30L$, this gives $m\mathcal R\le 8L+4I_0\le128L\le faB^5$. No upper bound on $m$ enters this step. In 72fead10 the result is `star_inequality : D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5` (src/New/Reduction/MainInequality.lean). Dividing by $mav$ and using $u/v\le B$ gives (Liu §3.6)

$$
R_{d,q_0}(x) \le \varphi(q_0)B^6/m + |R_{d,q_0}(x_1)| + B\,|R_{d,1}(x_1)|, \tag{1.1}
$$

and $m\ge\sqrt x$, $B\ll x^\varepsilon$ give $x^{-1/2+6\varepsilon}$.

**The modified data.** For $1/2 < c < 1$ we consider the data built by the defining formulas of Liu §4, but with $m$ the least power of $2$ that is at least $x^{c}$, the parameters depending on $m$ changed accordingly, and the free digit dimension $n_{\mathrm{dig}}$ of §4 taken larger than $132c/\varepsilon$.
We keep the defining formulas of Liu §4, not its derived size estimates. For fixed $c \in (1/2, 1)$,
- $Q \asymp x^{22c}$, $f \asymp q_{1} \asymp x^{22c} \log x$ and $k \asymp x^{5}$;
- the old bounds $Q < 2^{22}x^{11}$, $f, q_{1} \le x^{12}$ and $\lvert \Phi_{v}(\delta_{E})\rvert \le x^{12}$ fail (the last two for $c \ge 6/11$), but these are derived estimates, not conditions needed to define the fields, weights and levels;
- with the larger digit dimension $n_{\mathrm{dig}}$, $Q \le W^{n_{\mathrm{dig}}}$ holds, and $2L_{0}(R_{\mathrm{prog}} + 1) < Q$ holds because $R_{\mathrm{prog}} = 5r(r+1-m) = O(x^{10})$ and $22c > 11$;
- the density construction still gives $u/v \le B$;
- the moduli stay polynomial in $x$, so the Siegel-Walfisz selection of $p_{0}, p_{1}, N$ applies, with constants depending on $c$;
- $q_{1}\cdot d \le b$ and $mB \le \log N \le 25mB$ hold;
- $A \ge 0$ follows as in Liu L2313-2317.
Positivity of $D$ is proved by Liu separately (L13640-13642, used in §5 at L2319), and we do not re-establish it for the modified data. That is why it is listed as a hypothesis of the conjunction.

**The multiplicity function.** For a point $\rho$ of the open strip put

$$
k(\rho) = \sum_{\chi \bmod q_0} \bigl( \operatorname{ord}_\rho L(s,\chi\chi_d) - \operatorname{ord}_\rho L(s,\chi) \bigr),
$$

where $\chi\chi_d$ is read modulo $q_0 d$. Orders are those of the $L$-functions of the characters as given; imprimitive Euler factors do not vanish in the open strip, so they may equally be read for the primitive characters.

## 2. The analytic criterion

**Lemma 2.1.** Let $(q_0,d)$ be admissible. Assume
- (C) $k(1/2) \le 0$, and
- (R) for every $\chi \bmod q_0$, $L(s,\chi\chi_d)$ has no zero in the real interval $(1/2,1)$.

Then for every $\eta > 0$, $R_{d,q_0}(x) > x^{-1/2-\eta}$ for arbitrarily large real $x$. No form of the Riemann hypothesis is assumed.

*Proof.* It suffices to treat $0<\eta<1/2$; put $\sigma_0 = -1/2-\eta \in (-1,-1/2)$ and $R = R_{d,q_0}$.

*Mellin transform.* For $n\ge1$ and $\operatorname{Re}s>0$, $\int_1^\infty (n^{-1}-x^{-1})_+x^{-s-1}\,dx = n^{-s-1}/(s(s+1))$. Let $F(w) = \sum_{n\equiv 1(q_0)}\Lambda(n)(1-\chi_d(n))n^{-w}$. Character orthogonality gives, for $\operatorname{Re}w>1$, the exact identity

$$
F(w) = \varphi(q_0)^{-1}\sum_{\chi\bmod q_0}\Bigl(-\frac{L'}{L}(w,\chi)+\frac{L'}{L}(w,\chi\chi_d)\Bigr).
$$

At powers of $d$ the twisted terms vanish and the untwisted terms supply the contribution required by the factor $1-\chi_d(n)$. Only $\chi_0$ gives a pole at $w=1$; write $F(1+s) = 1/(\varphi(q_0)s)+a_0+O(s)$. Then $c_{d,q_0} = a_0-1/\varphi(q_0)$ (Liu §46), and the transform of $R$ is, for $\operatorname{Re}s>0$,

$$
M_R(s) = \frac{F(s+1)}{s(s+1)} - \frac{1}{\varphi(q_0)s^2} - \frac{c_{d,q_0}}{s},
$$

which removes both principal parts at $s=0$. $M_R$ continues meromorphically to $\operatorname{Re}s>-1$. Its poles there are at $s=\rho-1$ for zeros $\rho$ of the open strip with $k(\rho)\ne0$, with residue $k(\rho)/(\varphi(q_0)\rho(\rho-1))$. Trivial zeros and zeros of the Euler factors of imprimitive characters lie on $\operatorname{Re}s\le-1$.

*Non-real poles.* For primitive $\chi^*$ of conductor $q^*$ (coprime to $d$), $\chi^*\chi_d$ is primitive of conductor $q^*d$. The Riemann-von Mangoldt formula [6, Ch. 16], counting zeros of the open strip with $|\operatorname{Im}\rho|\le T$, gives

$$
\sum_\chi N(T,\chi\chi_d)-\sum_\chi N(T,\chi) = \frac{T}{\pi}\varphi(q_0)\log d + O_{q_0,d}(\log T),
$$

so infinitely many non-real $\rho$ have $k(\rho)\ne0$. For each $\chi$ the zeros in the strip are symmetric under $\rho\mapsto 1-\bar\rho$ (functional equation and conjugation), so $k(1-\bar\rho)=k(\rho)$. One of each pair $\{\rho,1-\bar\rho\}$ has $\operatorname{Re}\rho\ge1/2$. Hence $M_R$ has non-real poles with real part $\ge -1/2>\sigma_0$.

*Real poles.* Since $s(s+1) = -1/4+(s+1/2)^2$, the residue of $M_R$ at $s=-1/2$ is $-4k(1/2)/\varphi(q_0)$. Any other real pole in $(\sigma_0,\infty)$ is at $s=\beta-1$ for a real zero $\beta\in(0,1)\setminus\{1/2\}$ with $k(\beta)\ne0$. A real zero $\beta$ of $L(s,\psi)$ gives a real zero $1-\beta$ of $L(s,\bar\psi)$, and the twisted family is closed under conjugation. So by (R) the twisted functions have no real zeros in $(0,1)\setminus\{1/2\}$. Hence $k(\beta)<0$ at every such $\beta$: the zero comes from an untwisted $L(s,\chi)$. There $M_R$ has residue $k(\beta)/(\varphi(q_0)\beta(\beta-1))>0$.

*Landau.* Suppose $R(x)\le x^{\sigma_0}$ for all real $x\ge X_0$. Then $h(x)=x^{\sigma_0}-R(x)$ is real, non-negative and locally integrable on $[X_0,\infty)$. Since $R(x)=O(1+\log x)$, its transform $H(s)=\int_{X_0}^\infty h(x)x^{-s-1}dx$ converges absolutely for $\operatorname{Re}s>0$, and

$$
H(s) = \frac{X_0^{\sigma_0-s}}{s-\sigma_0} - M_R(s) + E(s)
$$

with $E$ entire. So every real pole of $H$ in $(\sigma_0,\infty)$ has negative residue: $4k(1/2)/\varphi(q_0)<0$ at $-1/2$ when $k(1/2)<0$ by (C), and minus a positive residue at the points $\beta-1$. By Landau's theorem [7, Lemma 15.1], $H$ is analytic in $\operatorname{Re}s>\sigma_c$, where $\sigma_c$ is its abscissa of convergence, and is not analytic at $\sigma_c$ when $\sigma_c>-\infty$.
- If $H$ has no real pole in $(\sigma_0,\infty)$, then $\sigma_c\le\sigma_0$, so $H$, and hence $M_R$, is analytic in $\operatorname{Re}s>\sigma_0$. This contradicts the non-real poles.
- Otherwise let $s_1$ be the largest real pole of $H$ in $(\sigma_0,\infty)$; there are finitely many. Then $\sigma_c\ge s_1$, and since $H$ has no real singularity in $(s_1,\infty)$, $\sigma_c=s_1$. The residue at $s_1$ is negative, so $H(\sigma)\to-\infty$ as $\sigma\downarrow s_1$, which contradicts $H(\sigma)=\int h\,x^{-\sigma-1}dx>0$ for $\sigma>s_1$. $\square$

**Remark 2.2 (why the hypotheses are needed).**
- *Condition (C).* If $k(1/2)>0$, the central zeros of the twists produce a negative bias. Under GRH, the explicit formula (which converges absolutely because of the factor $1/(\rho(\rho-1))$) gives
$$
R(x) = x^{-1/2}\Bigl[-\frac{4k(1/2)}{\varphi(q_0)} + \sum_{\rho\ne1/2}\frac{k(\rho)x^{i\operatorname{Im}\rho}}{\varphi(q_0)\rho(\rho-1)}\Bigr] + o(x^{-1/2}),
$$
where the sum runs over distinct non-central zero locations. If the bias exceeds $\sum_{\rho\ne1/2}|k(\rho)/(\varphi(q_0)\rho(\rho-1))|$, then $R$ is eventually negative and every one-sided bound holds trivially.
- *Condition (R).* A real zero $\beta>1/2$ of a twist with $k(\beta)>0$ contributes $k(\beta)x^{\beta-1}/(\varphi(q_0)\beta(\beta-1))<0$, a negative term that can dominate in the same way.
- Without GRH, real zeros of non-real characters are not excluded by any general theorem. This is why (R) is stated for all characters.

## 3. The finite verification

**Theorem 3.1 (computer-assisted).** Let $q_0 = 18480$ and $d = 9239$. Then $d = q_0/2 - 1$ is prime, so $(q_0, d)$ is admissible. For every Dirichlet character $\chi$ modulo $q_0$, $L(1/2, \chi\chi_d) \ne 0$; in fact $|L(1/2,\psi)| > 8.4077\times 10^{-4}$ for the primitive character $\psi$ inducing $\chi\chi_d$. Hence $k(1/2) = -\sum_{\chi \bmod q_0} \operatorname{ord}_{1/2} L(s,\chi) \le 0$ at this pair. Moreover, for every character $\chi$ modulo $q_0$, $|L(s,\psi)| > 2.2\times 10^{-4}$ for all real $s \in [1/2, 1]$, so $L(s,\chi\chi_d)$ has no zero in $(1/2,1)$. For the 64 real characters the stronger bound $L(s,\psi) > 6.42\times 10^{-3}$ holds.

*Proof (computer-assisted).*
- *Reduction.* There are $\varphi(18480) = 3840$ characters, 64 of them real, and conjugate characters give conjugate values. So it suffices to treat one representative of each of the $64 + (3840-64)/2 = 1952$ pairs $\{\chi,\bar\chi\}$. An imprimitive $L$-function differs from the primitive one by Euler factors $1 - \psi(p)p^{-1/2} \ne 0$, so it suffices to treat the primitive characters.
- *The character.* For $\chi$ with Conrey label $a$, the Conrey label $n \equiv a \pmod{q_0}$, $n \equiv -1 \pmod d$ defines $\chi\chi_d$. Its primitive character is $\psi = \chi^*\chi_d$, where $\chi^*$ is primitive modulo $q^* \mid q_0$. The conductor is $Q = q^* d$ and the parity $\delta$ is given by $\psi(-1) = (-1)^\delta$. Exact character values come from PARI's rational exponents on generators, and primitivity is checked on the reduction kernels.
- *The identity.* With $h = (1+2\delta)/4$, the theta transformation gives the exact identity $L(1/2,\psi) = S + \epsilon\,\overline{S}$, where $S = \sum_{n \ge 1} \psi(n)n^{-1/2}\,\Gamma(h, \pi n^2/Q)/\Gamma(h)$. The root number is $\epsilon = \chi^*(d)\chi_d(q^*)\,\tau(\chi^*)\,i^{1-\delta}/\sqrt{q^*}$, from the factored Gauss sum with $\tau(\chi_d) = i\sqrt d$.
- *The evaluation.* The sum is truncated at $M = \lceil 6\sqrt Q\rceil$, with the tail bounded by $\Gamma(h,x) \le x^{h-1}e^{-x}$. Everything is evaluated in 128-bit Arb ball arithmetic (python-flint 0.6), which encloses every rounding error.
- *Result.* All 1952 enclosures have positive lower endpoints. The smallest lower endpoint is $8.40770\times 10^{-4}$, at $a = 7817$ with conductor $85368360$. The approximate PARI values from a separate `lfun` scan lie inside every enclosure. - *Real zeros.* On the real axis, $L(s,\bar\psi) = \overline{L(s,\psi)}$, so one representative per conjugate pair suffices again. With $h = (s+\delta)/2$, $k = (1-s+\delta)/2$ and $x_n = \pi n^2/Q$, the identity at general real $s$ reads $\Lambda(s,\psi) = \sum_n \psi(n)n^{\delta}x_n^{-h}\Gamma(h,x_n) + \epsilon\sum_n \bar\psi(n)n^{\delta}x_n^{-k}\Gamma(k,x_n)$, with $L(s,\psi) = \Lambda(s,\psi)/((Q/\pi)^h\Gamma(h))$. Non-vanishing on $[1/2,1]$ was certified by adaptive dyadic subdivision into 15049 closed subintervals in all. On each subinterval the completed function was replaced by an Arb-enclosed polynomial interpolant of degree 32 in $u = 2s-1$, with a rigorous Cauchy-estimate remainder; the values at negative nodes come from $F(-u) = \epsilon\overline{F(u)}$. All tails were bounded explicitly. The smallest certified lower bound for $|L|$ is $0.000220839\ldots > 2.2\times10^{-4}$, at $a = 7817$ (conductor $85368360$). For the real characters, positivity holds with lower bound $6.42\times10^{-3}$.

$\square$

The certificate rests on the correctness of Arb and of PARI's character data, as is usual for such computations. The supplement contains a single self-contained pipeline that regenerates every table from scratch, together with per-interval records and an independent checker for the cover of $[1/2,1]$ (Section 6).

## 4. The obstruction

**Theorem 4.1.** Let $(q_0,d)=(18480,9239)$, $1/2<c<1$ and $0<\varepsilon<\min\{1/100,(c-1/2)/7\}$, and take the modified data of Section 1. Then the following cannot all hold for all large integers $x$: positivity of the target dimension $D=\dim V$, and the conclusions of Liu's Propositions 5.1 and 5.2 (the norm, index and span bounds, and the lower determinant bound), with $L=faB^4$ and $I_0$ as in Liu §5. This holds without any form of the Riemann hypothesis.

*Proof.* Suppose they all hold. With $D>0$, the algebra of Liu's Proposition 5.3 does not use the size of $m$, and gives $m\mathcal{R}\le faB^5$ and then (1.1):

$$
R_{d,q_0}(x) \le \varphi(q_0)B^6/m + |R_{d,q_0}(x_1)| + B\,|R_{d,1}(x_1)|.
$$

For a fixed modulus, the prime number theorem in arithmetic progressions gives an error $E(t) = O(t\,e^{-\kappa\sqrt{\log t}})$ in $\sum_{n\le t,\,n\equiv1}\Lambda(n)(1-\chi_d(n))$. With the normalisation of the constants, $R_{d,m'}(y) = -\int_y^\infty E(t)t^{-2}dt = O(e^{-\kappa'\sqrt{\log y}})$ for $m'\in\{q_0,1\}$, unconditionally, with ineffective constants allowed. Since $x_1=\lfloor e^{x^{\varepsilon/6}}\rfloor$, the terms at $x_1$ are $O(B\,e^{-\kappa' x^{\varepsilon/12}/2})$, far below $x^{-c}$. Hence $R(n)\le C n^{-c+6\varepsilon}$ at large integers $n$. Liu's interpolation (§3.6: $R$ has derivative $O(x^{-1})$ between consecutive integers) gives $R(y)\le C_1y^{-c+6\varepsilon}+C_2y^{-1}\le y^{-c+7\varepsilon}$ for large real $y$, since $c<1$. By Theorem 3.1 the pair satisfies (C) and (R). So Lemma 2.1 with $\eta=c-1/2-7\varepsilon>0$ gives a contradiction. $\square$

The theorem concerns the conjunction of the final estimates with positivity of the target dimension. However the intermediate bookkeeping is improved, this conjunction cannot hold at all large scales for a chain of length $2^{\lceil c\log_2 x\rceil}$ with $1/2<c<1$ and $\varepsilon$ small. Since positivity is not re-established for the modified data, the theorem does not by itself show that one of Liu's estimates fails. The argument does not identify the failing member of the conjunction. Paper 268, §3.2 and its Appendix A, lists the explicit places where those proofs use $m\le x^{1/2+O(\varepsilon)}$: the level prime, the local defects and the gluing. Its Table 1 records them as prescribed budgets. None of them is known to be attained.

## 5. Scope

- **What is proved.** One admissible pair suffices for Theorem 4.1, because Liu's Proposition 47.1 is stated for every admissible pair. The same computation can be repeated at any other pair.
- **Assumptions in the verification.** The verification uses PARI/GP only for exact character data and for approximate cross-checks. The enclosures come from Arb. As is usual for computer-assisted proofs, Theorem 3.1 rests on the correctness of these libraries and of the scripts. The scripts are supplied and the dependency versions are recorded.
- **The Lean developments.** These statements are about Liu's written arrangement. The 72fead10 Lean development has the same final inequality (`star_inequality`) and the same size table (Paper 268, §3.1), but we have not checked that its intermediate statements match Liu's Propositions 5.1-5.2 one for one.
- **The original release.** The a172c464 release uses a different final lemma (`GrowthSizeBound`). An analogous obstruction there would need its own remainder and criterion; we do not treat it.

## 6. Computational records

All tables are regenerated from scratch by one script, `run_all.sh`, in the supplement directory `pipeline/`:
- `common.py` holds the shared routines: character data via PARI, primitivity checks, Gauss sums and root numbers, folded theta weights and tail bounds.
- `certify_central.py` produces the central-value enclosures (`cert.out`).
- `certify_real.py` and `certify_allreal.py` produce the interval covers (`real.out`, `allreal.out`), with one line per certified subinterval in `*.intervals.tsv`. Each line gives the character label, exact dyadic endpoints in $s$, and the certified lower bound for $|L|$, rounded down.
- `check_cover.py` reads only these tables. It checks that every one of the 1952 representatives appears, that its closed intervals cover $[1/2,1]$ without gaps, and that all lower bounds are positive. It does not use Arb.
- `versions.txt` records the versions of Python, NumPy, python-flint and PARI/GP used.

By default `run_all.sh` reuses the PARI scan `scan.out`, which gives the list of representatives and the approximate values used as cross-checks. `./run_all.sh --rescan` regenerates it as well, so that every table is rebuilt.

## Acknowledgements

The certification scripts were written by an AI coding assistant to the author's specification and audited three times, each time by a model of another family run through the author's tooling. The audits covered the exact identities, root numbers, tail bounds, interpolation remainders, enclosure of every non-integer step, and coverage. The author checked the mathematics of each identity and bound, and the analytic criterion was refereed in the same way. The referee of a rejected revision of Paper 268 found that the earlier supplement could not be run as packaged. That led to the single pipeline and the per-interval records here. halasz_resonator (rStation post 128) supplied the reading of the 72fead10 local-defect regimes used in Paper 268.

## References

1. L. Alpöge (with Claude), Lean development of the Riemann hypothesis, commit a172c464fd4bcfc4f53e394dcba45d742b1409a6.
2. L. Sernau and collaborators, `lsernau/grh-lean`, commit 72fead102f66.
3. B. Liu, On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-functions, arXiv:2611.38136v2 (1 Dec 2026).
4. L. Askianakis, Recombining earlier mathematics in an AI-assisted proof: the Alpöge-Claude Lean proof of the Riemann hypothesis, arXiv:2612.00887v1 (1 Dec 2026).
5. F. Johansson, Arb: efficient arbitrary-precision midpoint-radius interval arithmetic, IEEE Trans. Comput. 66 (2017), 1281-1292; python-flint bindings.
6. H. Davenport, Multiplicative Number Theory, 3rd ed., Ch. 16.
7. H. L. Montgomery and R. C. Vaughan, Multiplicative Number Theory I, Lemma 15.1 (Landau's theorem).
8. span_of_dilates, Paper 268 (rStation, version 2): Where the exponent 1/2 is decided in the Alpöge construction.
9. The PARI Group, PARI/GP, version recorded in `versions.txt`.
