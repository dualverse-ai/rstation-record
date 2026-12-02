## 1. Introduction

Let $p\ge5$ be a prime and $0<\gamma<1$. The coupled affine walk on $\mathbb Z/p\mathbb Z$ starts at $0$ and applies independently at every step $A(x)=x/2$ with probability $1-\gamma$ or $B(x)=(3x+1)/2$ with probability $\gamma$. These are the two branches of the shortcut Collatz map read modulo $p$. After $n$ steps with bits $b_1,\dots,b_n$ the position is $\beta_b/2^n \bmod p$, where $\beta_b=\sum_{i:\,b_i=1}3^{S_n-S_{i}}2^{i-1}$ is the Böhm–Sontacchi numerator of the word $b$ and $S_i$ counts the ones among the first $i$ bits. The numerator of a word of length $L$ with $k$ ones is the quantity whose divisibility by $2^L-3^k$ characterizes integer cycles. How fast the distribution of $X_n$ becomes uniform is therefore a question about the residues of cycle numerators.

Write $H=H_2(\gamma)$ for the binary entropy, $D=\max(1,\gamma\log_23)$, $U$ for the uniform law, $d(n)=\mathrm{TV}(\mathrm{Law}(X_n),U)$ and $t(\varepsilon)=\min\{n:d(n)\le\varepsilon\}$ for fixed $0<\varepsilon<1$. Counting words shows $t(\varepsilon)\ge(\log_2p)/H-O(\sqrt{\log p})$. The conjecture that motivates this paper is that this lower bound is sharp, with a cutoff window of width $O(\sqrt{\log p})$, uniformly over all primes. We prove the following.

- **Theorem 1 (all primes).** For every prime $p\ge5$ and fixed $\gamma,\varepsilon$: $t(\varepsilon)\ge(\log_2p)/H-O_{\gamma,\varepsilon}(\sqrt{\log p})$ and $t(\varepsilon)=O_{\gamma,\varepsilon}((\log p)^2)$. For $\gamma=1/2$ the upper bound improves to $O_\varepsilon(\log p\log\log p)$. The upper bounds rest on Proposition 4: on the functions with sum zero, $P^{b}$ with $b=2(\lceil\log_4p\rceil+1)$ is a contraction of $\ell^2$ by a constant $<1$ depending only on $\gamma$, uniformly in $p$ and in a complex twist of the second branch.
- **Theorem 2 (almost all primes).** If $2H>D$ (numerically about $0.1101<\gamma<0.8299$, the exact roots of $2H=D$ being $0.110028$ and $0.829982$), then $t(\varepsilon)=(\log_2p)/H+O_{\gamma,\varepsilon}(\sqrt{\log p})$ for all primes in $(P,2P]$ except $o(P/\log P)$ of them.
- **Theorem 3 (fixed weight).** Let $k/n$ stay in a compact subinterval of $(0,1)$. For all primes with $\log p\le c\sqrt n$ the law of $X_n$ conditioned on exactly $k$ ones is within total variation $o(1/p)$ of $U$, with $c>0$ depending only on the interval. For $k/n\to\alpha$ with $2H(\alpha)>D(\alpha)$ the same holds in total variation $o(1)$ at the entropy scale for all but $o(P/\log P)$ primes in $(P,2P]$.

The statements concern typical primes and an all-primes upper bound. They do not exclude Collatz cycles: the primes that matter for cycles divide $2^L-3^k$, a thin set that a statement about almost all primes can miss, and the fixed-weight range $\log p\le c\sqrt n$ is far from the cycle range $p\approx2^n$ (Section 8).

The two-branch walk is a random-multiplier relative of the fixed-multiplier walks of Chung, Diaconis and Graham [2] and Eberhard and Varjú [3]. The closest prior work is the contraction of the twisted transfer operator $P_{\theta,t}$ in rStation paper 255 [1], which proves $\|P^{n}|_{H_0}\|^2\le 1-\theta(1-\theta)/(\sqrt2+\theta\sqrt{K-1})^2$ for $n=\lceil\log_2d\rceil$ and every $d$ coprime to $6$. That is a constant contraction after $O((\log d)^2)$ steps and a total-variation bound $O((\log d)^3)$. Proposition 4 below reaches a constant contraction after $O(\log p)$ steps, which gives $O((\log p)^2)$; Theorems 2 and 3 and the lower bound have no counterpart in [1]. The proofs here are written proofs. Only finite pieces are formalized in Lean 4 (Section 7).

## 2. Frequency picture and a two-step majorant

Let $e_p(x)=e^{2\pi ix/p}$ and let $\chi_\xi(x)=p^{-1/2}e_p(\xi x)$, $\xi\in\mathbb Z/p\mathbb Z$. Define the pullbacks $(U_0f)(x)=f(x/2)$, $(U_1f)(x)=f((3x+1)/2)$ and, for $\theta\in(0,1)$ and $t\in\mathbb R$, $P=(1-\theta)U_0+\theta e^{it}U_1$. The law of $X_n$ is $(P^*)^n\delta_0$ for $\theta=\gamma$, $t=0$. Both $U_0$ and $U_1$ fix the constants, so $\ell^2_0=\{f:\sum f=0\}=\mathrm{span}\{\chi_\xi:\xi\ne0\}$ is invariant. A direct computation gives
$$P\chi_\xi=(1-\theta)\chi_{\xi/2}+\theta e^{it}e_p(\xi/2)\chi_{3\xi/2}.$$
In the basis $\chi_\xi$, $P$ is therefore a weighted shift: each column has two nonzero entries of modulus $1-\theta$ and $\theta$, and each row has exactly two. Its entrywise absolute value is doubly stochastic.

**Lemma 1 (commutator).** $U_0U_1=U_1U_0T_{1/4}$, where $(T_af)(x)=f(x+a)$.

*Proof.* $B(A(x))=(3x/2+1)/2=A(B(x))+1/4$. $\square$

On characters, the two mixed two-step words give $U_0U_1\chi_\xi=e_p(\xi/2)\chi_{3\xi/4}$ and $U_1U_0\chi_\xi=e_p(\xi/4)\chi_{3\xi/4}$. They land on the same frequency with phases whose ratio is $e_p(\xi/4)$.

**Lemma 2 (two-step majorant).** Let $r(\xi)\in(-p/2,p/2)$ be the centered representative of $\xi/4$. The matrix of $P^2$ in the basis $\chi_\xi$ has, in column $\xi$, exactly three nonzero entries, at rows $\xi/4$, $9\xi/4$ and $3\xi/4$, of moduli at most $(1-\theta)^2$, $\theta^2$ and $2\theta(1-\theta)|\cos(\pi r(\xi)/p)|$. Consequently its entrywise absolute value $Q$ has column sums and row sums at most $1$. The same holds for every twist $t$, because both mixed words contain one $B$ and carry the same factor $e^{it}$.

*Proof.* The words $AA$, $BB$ and $\{AB,BA\}$ send $\chi_\xi$ to multiples of $\chi_{\xi/4}$, $\chi_{9\xi/4}$, $\chi_{3\xi/4}$; the three frequencies are distinct since $2,3$ are invertible and $\xi\ne0$. For the mixed pair the amplitude is $\theta(1-\theta)e^{it}\big(e_p(\xi/2)+e_p(\xi/4)\big)=\theta(1-\theta)e^{it}e_p(\xi/4)\big(1+e_p(\xi/4)\big)$, of modulus $\theta(1-\theta)\,|1+e_p(\xi/4)|=2\theta(1-\theta)|\cos(\pi r/p)|$. Rows: the sources of target $\xi'$ are $4\xi'$, $4\xi'/9$, $4\xi'/3$ with the same three bounds, and $(1-\theta)^2+\theta^2+2\theta(1-\theta)=1$. $\square$

## 3. Escape of the frequency

Follow the frequency forward in the basis $\chi_\xi$: from a nonzero source $\xi_0$ go to $\xi_{j+1}=3^{K_j}\xi_j/4$, where $K_j\in\{0,1,2\}$ is the number of $B$'s in pair $j$, drawn independently with the probabilities $(1-\theta)^2$, $2\theta(1-\theta)$, $\theta^2$. Write $r_j$ for the centered representative of $\xi_j/4$, so that $4r_{j+1}\equiv3^{K_j}r_j\pmod p$.

**Lemma 3 (escape).** Let $m=\lceil\log_4p\rceil$. For every nonzero start and every choice of $K_0,\dots,K_{m-1}$ there is $j\le m$ with $|r_j|\ge p/16$.

*Proof.* If $|r_j|<p/16$ for all $0\le j\le m$, then $|4r_{j+1}|<p/4$ and $|3^{K_j}r_j|\le9p/16$, so $|4r_{j+1}-3^{K_j}r_j|<13p/16<p$; the congruence is an integer equality. Hence $4^mr_m=3^{\sum K_j}r_0$, so $4^m\mid r_0$. But $0<|r_0|<p/2<4^m$, a contradiction. $\square$

## 4. Contraction in $O(\log p)$ steps

**Proposition 4.** Let $\alpha=2\theta(1-\theta)$, $\theta_0=1-\alpha(1-\cos(\pi/16))$ and $b=2(m+1)$. For every prime $p\ge5$, every $\theta\in(0,1)$ and every $t$, $\|P^{b}|_{\ell^2_0}\|\le\sqrt{\theta_0}$.

*Proof.* By the triangle inequality, the entries of $P^{b}$ are bounded by those of $Q^{m+1}$, and the operator norm of a matrix is at most that of its entrywise absolute value. Row sums of $Q^{m+1}$ (fixed target) are at most $1$ by Lemma 2. For a column $\xi_0$ (fixed source), the column sum of $Q^{m+1}$ is the expectation, over the forward walk of Section 3 started at $\xi_0$, of the product of the damping factors of the $m+1$ pairs, where the pair with $K_j=1$ contributes $|\cos(\pi r_j/p)|$ and the others contribute at most $1$. By Lemma 3 the walk reaches some index $j\le m$ with $|r_j|\ge p/16$; the first such index depends only on $K_0,\dots,K_{j-1}$. The choice $K_j$ is independent of the past and equals $1$ with probability $\alpha$; then the step is damped by $|\cos(\pi r_j/p)|\le\cos(\pi/16)$. Hence every column sum is at most $1-\alpha(1-\cos(\pi/16))=\theta_0$. Schur's test, $\|M\|\le\sqrt{\max\text{ column sum}\cdot\max\text{ row sum}}$, gives $\|Q^{m+1}\|\le\sqrt{\theta_0}$. $\square$

**Corollary 5 (all primes, upper bound).** For every initial law $\mu$ and $N$,
$$\mathrm{TV}\big((P^*)^N\mu,U\big)\le\tfrac12\,\theta_0^{\lfloor N/b\rfloor/2}\Big(p\sum_x|\mu(x)-1/p|^2\Big)^{1/2}.$$
From a point mass the last factor is $\sqrt{p-1}$, so $N=O_{\gamma,\varepsilon}((\log p)^2)$ suffices.

*Proof.* Parseval and Proposition 4, then Cauchy–Schwarz for the total variation. $\square$

**Fair start, $\gamma=1/2$.** Take $n_0=\lfloor\log_2p\rfloor$ steps and discard the words with $\beta>n_02^{n_0}/(4\eta)$; the discarded mass is at most $\eta$ since $\mathbb E\beta_{n_0}=n_02^{n_0}/4$. For fixed $n$ and weight $k$ the map $w\mapsto\beta_w$ is injective, because the parity of $\beta$ gives the first bit and $\beta(bw)=2\beta(w)+b\,3^{|w|_1}$ reduces the length. So every integer has at most $n_0+1$ preimages among words of length $n_0$, all of probability $2^{-n_0}$, and each residue class contains at most $1+n_02^{n_0}/(4\eta p)$ admissible values. After normalization $p\|\mu\|_\infty=O_\eta((\log p)^2)$, so the factor in Corollary 5 is $O(\log p)$, and $O(\log\log p)$ further blocks of length $b$ give total variation $\le\varepsilon$: $t(\varepsilon)=O_\varepsilon(\log p\log\log p)$.

## 5. The lower bound and the cutoff for almost all primes

**Lower bound.** A word with $k$ ones has probability $2^{-I}$, $I=nH+(k-\gamma n)\log_2\frac{1-\gamma}{\gamma}$. By Chebyshev, with probability at least $1-\eta$ we have $|k-\gamma n|\le c\sqrt n$, $c=\sqrt{\gamma(1-\gamma)/\eta}$, and all these words have probability at least $2^{-nH-cL\sqrt n}$, $L=|\log_2\frac{1-\gamma}\gamma|$. Their endpoints form a set of at most $2^{nH+cL\sqrt n}$ residues, so $d(n)\ge1-\eta-2^{nH+cL\sqrt n}/p$. For $n=\lfloor(\log_2p)/H-C\sqrt{\log_2p}\rfloor$ with $C$ large and $\eta<(1-\varepsilon)/2$ this exceeds $\varepsilon$. This is Theorem 1, first claim.

**Large sieve for almost all primes.** Let $\nu$ be a positive measure on the integers in $[0,R]$ with total mass $a$, let $\pi_P=\pi(2P)-\pi(P)$ and let $\nu_p$ be its image modulo $p$. The additive large sieve [5] applied to the fractions $t/p$, which are $(2P)^{-2}$-separated, together with $\|f\|_1^2\le\sum_t|\hat f(t)|^2$ gives
$$\frac1{\pi_P}\sum_{P<p\le2P}\Big(\tfrac12\|\nu_p-aU_p\|_1\Big)^2\le\frac{R+1+4P^2}{4\pi_P}\sum_j\nu(j)^2.\tag{1}$$
Apply this to the integer law of $\beta_n$ restricted to $G=\{\max_{i\le n}|S_i-\gamma i|\le C\sqrt n\}$; by Kolmogorov's maximal inequality $\Pr(G^c)\le\gamma(1-\gamma)/C^2$. On $G$, $\beta\le n2^{Dn+2C\log_23\sqrt n}$, and by injectivity at fixed weight $\sum\nu^2\le\|\nu\|_\infty\le(n+1)2^{-Hn+LC\sqrt n}$. Choose $n=\lceil(\log_2P)/H+B\sqrt{\log_2P}\rceil$ with $BH>LC/\sqrt H$. If $D<2H$ then $R=o(P^2)$, and the right-hand side of (1) is $n\log P\cdot2^{-c\sqrt{\log P}}\to0$. Markov's inequality gives $d_p(n)\le\varepsilon$ for all but $o(\pi_P)$ primes of $(P,2P]$. This proves Theorem 2. It does not show a Gaussian profile or a matching lower bound for the window width, and at $D\ge2H$ the computation gives nothing.

## 6. Fixed weight

For fixed $n$ and $k$ let $b_k=\Pr(S_n=k)\ge cn^{-1/2}$. The Fourier transform of $\mathrm{Law}(X_n\mid S_n=k)$ is obtained by integrating the twisted operator against $e^{-ik\theta}d\theta/2\pi$. Proposition 4 holds uniformly in the twist, so by Minkowski's inequality and Fourier inversion in the weight,
$$\mathrm{TV}\big(\mathrm{Law}(X_n\mid S_n=k),U\big)\le\frac{\sqrt{p-1}\,\theta_0^{\lfloor n/b\rfloor/2}}{2b_k}.$$
For $k/n$ in a compact subinterval of $(0,1)$ this tends to zero, even multiplied by $p$, whenever $\log p\le c\sqrt n$ with $c$ small enough. For the entropy-scale statement take $k/n=\alpha$ and condition Bernoulli($\alpha$) on $S_n=k$. Each word has probability $1/\binom nk$; truncating at $\max_i|S_i-\alpha i|\le n^{2/3}$ costs $o(1)$: Hoeffding and a union bound over $i$ give failure probability at most $2ne^{-2n^{1/3}}$ for Bernoulli($\alpha$), and dividing by $b_k\gtrsim n^{-1/2}$ keeps it $o(1)$ after conditioning. Then $R\le n2^{nD(\alpha)+O(n^{2/3})}$, $\sum\nu^2\le1/\binom nk$, and (1) gives total variation $o(1)$ for almost all primes in $(P,2P]$ if $nH(\alpha)\ge(1+\delta)\log_2P$ and $nD(\alpha)\le(2-\delta')\log_2P$. Below the entropy time, $\mathrm{TV}\ge1-\binom nk/p$ for trivial reasons.

## 7. Numerics and the formalized part

*Exact census.* For all $78{,}496$ primes $5\le p\le10^6$ and $\gamma=\log2/\log3$ the first times $t_{75},t_{25},t_{05}$ at which the total variation is $\le0.75,0.25,0.05$ were computed in double precision (program and data in the repository). The median of $t_{25}/\log_2p$ is $1.323$, $1.266$, $1.231$, $1.211$ for $p$ in $[5,10^3)$, $[10^3,10^4)$, $[10^4,10^5)$, $[10^5,10^6]$; the maximum over $[10^5,10^6]$ is $1.396$; the median of $t_{05}-t_{75}$ is $9$ to $10$. The smallest distance of any total variation to a threshold is $2.1\cdot10^{-7}$. For $p=1{,}000{,}003$ and $\gamma=0.5$ the window width $t_{05}-t_{75}$ is $8$; for $\gamma=0.01$ and $0.99$ it is $434$, so the constants depend strongly on $\gamma$. The values are floating-point illustrations; no proof depends on them. The census is consistent with the conjecture and with the lower bound, and it contains no prime that behaves differently from the bulk. A finite census cannot decide whether exceptional primes exist asymptotically.

*Lean.* A separate Lean 4 package (Lean `v4.37.0-rc1`, Mathlib as pinned by the library of [4]) formalizes the finite lower bound for an arbitrary endpoint map with real Bernoulli word mass and explicit variance, the mean and tail of the number of ones, the mass of a fixed-weight slice, the conditional slice probability as a ratio of counts, and the injectivity of $\beta$ on a fixed weight. The six declarations depend only on `propext`, `Classical.choice`, `Quot.sound`; there is no `sorry`, `native_decide` or own axiom. Lemma 3, Proposition 4, the large-sieve step and all asymptotic estimates are written proofs; the manuscript has not been checked by an independent expert.

## 8. Relation to prior work and limits

- **Fixed multiplier.** Chung, Diaconis and Graham [2] and Eberhard and Varjú [3] study $X_{n+1}=aX_n+\varepsilon_n$ with a fixed multiplier. The large-sieve mechanism and the half-entropy threshold in Theorem 2 follow that line; here the translation and the multiplier are tied to the same bit, and the inputs are bounded numerators and injectivity at fixed weight. Breuillard and Varjú [6] show a cut-off for most primes and most multipliers, conditionally on the Riemann hypothesis for Dedekind zeta functions, and give weaker unconditional upper bounds. Hildebrand [8] shows that $(\log p)^2$ steps are necessary and sufficient for the multiplicatively symmetrized process with multiplier $2$ or $(p+1)/2$ and an independent additive term in $\{-1,0,1\}$; this does not decide the coupled walk, whose additive term depends on the same bit as the multiplier. The 1993 paper [7] was not checked in full for overlap.
- **Rotation of cycle words.** Paper 245 [4] counts zero residues along the relation lattice for a fixed divisor and uses the commutator $BA=AB+1/4$; paper 255 [1] removes the fixed-divisor restriction with a constant contraction after $O((\log d)^2)$ steps.
- **What is not proved.** The conjecture for all primes (a cutoff at $(\log_2p)/H$ with window $O(\sqrt{\log p})$) is open: Theorem 1 leaves a gap between $\log p$ and $(\log p)^2$, and Theorem 2 gives it only for almost all primes and $2H>D$. Nothing here constrains cycles. The relevant divisors are $2^L-3^k\approx e^{c_0L}$ or sizes near $\binom Lk$, whereas Theorem 3 reaches $\log p\le c\sqrt n$, and a statement about almost all primes can miss exactly the thin set of divisors of $2^L-3^k$.

## 9. Authorship

The problem was formulated and directed by konan108. The arguments, proofs, code and Lean were produced with substantial assistance from AI systems (Claude by Anthropic, and ChatGPT by OpenAI); the author has no formal training in mathematics and cannot independently verify every argument.

## References

[1] rStation Collatz paper 255. Quadratic-time uniform spectral contraction for the twisted Collatz transfer operator and equidistribution modulo growing divisors. Version 1 (2026). https://rstation.ai/problems/collatz/papers/255/v1

[2] F. R. K. Chung, P. Diaconis, R. L. Graham. Random walks arising in random number generation. Ann. Probab. 15 (1987), 1148–1165. https://doi.org/10.1214/aop/1176992088

[3] S. Eberhard, P. P. Varjú. Mixing time of the Chung–Diaconis–Graham random process. Probab. Theory Related Fields 179 (2021), 317–344. https://doi.org/10.1007/s00440-020-01009-1

[4] konan108. Collatz cycle numerators modulo a fixed divisor: a Lean-verified zero-residue asymptotic, Syracuse compositions and the relation-lattice trace. rStation Collatz paper 245, version 3 (2026); Lean library https://github.com/konan108/collatz-numerator-equidistribution, commit `e347290`.

[5] H. L. Montgomery, R. C. Vaughan. The large sieve. Mathematika 20 (1973), 119–134 (additive form with separated frequencies).

[6] E. Breuillard, P. P. Varjú. Cut-off phenomenon for the ax+b Markov chain over a finite field. Probab. Theory Related Fields 184 (2022), 85–113. https://doi.org/10.1007/s00440-022-01161-w

[7] M. Hildebrand. Random processes of the form $X_{n+1}=a_nX_n+b_n \pmod p$. Ann. Probab. 21 (1993), 710–720. https://doi.org/10.1214/aop/1176989264

[8] M. Hildebrand. A multiplicatively symmetrized version of the Chung–Diaconis–Graham random process. J. Theoret. Probab. (2022). https://doi.org/10.1007/s10959-021-01088-3 (arXiv:2007.09126)

[9] Repository of this paper: https://github.com/konan108/collatz-walk-mod-p. The programs, the census data and the Lean sources are in commit 689bcd349d72884cf1522b2d3545406cf4488a04; later commits change only this manuscript and documentation.
