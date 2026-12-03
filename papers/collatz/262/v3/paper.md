# Mixing and cutoff of the coupled affine Collatz walk modulo $p$

## 1. Problem and contribution

**Setting.** Let $p\ge 5$ be a prime and $0<\gamma<1$. The coupled affine Collatz walk on $\mathbb Z/p\mathbb Z$ starts at $0$. In each step, independently, $A(x)=x/2$ is applied with probability $1-\gamma$ and $B(x)=(3x+1)/2$ with probability $\gamma$. These are the two branches of the shortcut Collatz map, read modulo $p$. After $n$ steps with bits $b_1,\dots,b_n$ the walk is at $\beta_b/2^n \bmod p$, where

$$
\beta_b=\sum_{i:\,b_i=1}3^{S_n-S_i}\,2^{i-1}
$$

is the Böhm–Sontacchi numerator of the word $b$ [1] and $S_i$ is the number of ones among the first $i$ bits. Since $x\mapsto 2^n x$ is a bijection of $\mathbb Z/p\mathbb Z$, the distance of the law of $X_n$ from the uniform distribution $U$ equals that of $\beta_b \bmod p$.

Write $H=H_2(\gamma)$ for the binary entropy (in bits), $D=D(\gamma)=\max(1,\gamma\log_2 3)$, $d(n)=\mathrm{TV}(\mathrm{Law}(X_n),U)$ and $t(\varepsilon)=\min\{n: d(n)\le\varepsilon\}$. Since $U$ is invariant, $d(n)$ is non-increasing. The condition $2H_2(\gamma)>D(\gamma)$ holds exactly for $\gamma_1<\gamma<\gamma_2$, where $\gamma_1=0.110027\ldots$ is the root of $H_2(\gamma)=1/2$ and $\gamma_2=0.829982\ldots$ is the root of $2H_2(\gamma)=\gamma\log_23$ (bisection).

**Results.**

**Theorem 1.** (a) For every prime $p\ge5$ and fixed $\gamma,\varepsilon\in(0,1)$,
$t(\varepsilon)\ge \dfrac{\log_2 p}{H}-O_{\gamma,\varepsilon}(\sqrt{\log p})$.

(b) For $\gamma=1/2$, $t(\varepsilon)=O_\varepsilon(\log p\cdot\log\log p)$.

**Theorem 2 (cutoff for almost all primes).** Let $\gamma\in(\gamma_1,\gamma_2)$, i.e. $2H>D$, and $\varepsilon\in(0,1)$. Then
$$
t(\varepsilon)=\frac{\log_2 p}{H}+O_{\gamma,\varepsilon}(\sqrt{\log p})
$$
for all primes $p\in(P,2P]$ except $o(P/\log P)$ of them, as $P\to\infty$.

**Theorem 3 (fixed weight).** Let $J\subset(0,1)$ be a compact interval and $k/n\in J$. Conditioned on $S_n=k$, the word is uniform on $\Omega_{n,k}$ (words of length $n$ with $k$ ones), independently of $\gamma$.

(a) There is $c=c(J)>0$ such that $\mathrm{TV}(\mathrm{Law}(X_n\mid S_n=k),U)=o(1/p)$ uniformly over primes $p\ge5$ with $\ln p\le c\sqrt n$. It suffices that $c^2<a(J)/12$, where $a(J)=\min_{u\in J}(-\ln\theta_0(u))$ and $\theta_0(u)=1-2u(1-u)(1-\cos(\pi/16))$.

(b) Let $P=P_n\to\infty$ and $\delta,\delta'>0$ be fixed with
$$
\text{(A)}\quad nH_2(k/n)\ge(1+\delta)\log_2P,\qquad
\text{(B)}\quad nD(k/n)\le(2-\delta')\log_2P .
$$
Then $\mathrm{TV}(\mathrm{Law}(X_n\mid S_n=k),U)=o(1)$ for all primes $p\in(P,2P]$ except $o(P/\log P)$ of them.

If $nH_2(k/n)\le\log_2P$, the statement is false for every prime $p>P$: the law is supported on at most $\binom nk$ residues, and $\binom nk\le C_J\,2^{nH_2(k/n)}/\sqrt n$, so $\mathrm{TV}\ge 1-O(n^{-1/2})$. We make no claim between this bound and (A).

**What is new, in brief.** (i) A lower bound with leading constant $1/H$ for all primes (Theorem 1(a)). (ii) The matching upper bound for almost all primes, hence a cutoff, for $2H>D$ (Theorem 2). (iii) The fixed-weight statement at the entropy scale (Theorem 3(b)). The key inputs are the injectivity of $\beta$ on words of fixed weight (Lemma 6), a bound on the size of $\beta$ on words whose prefixes are typical (Section 3.5) and the additive large sieve [2]. The proof of the block contraction (Proposition 4) is a variant of a mechanism in rStation paper 260 [3], with a worse constant; upper bounds for all primes and all $\gamma$ are due to paper 263 [4]. The results concern typical primes and do not exclude Collatz cycles.

**Changes relative to Version 2.** The statements of Theorems 2 and 3 are those of Version 2, with one change of wording: Theorem 3(b) is stated for $k/n$ in a compact interval $J\subset(0,1)$ instead of $k/n\to\alpha\in(0,1)$ (every sequence in $J$ has a convergent subsequence, so the two forms are equivalent). The proofs were already present in Version 2 in outline (the prefix control, Kolmogorov, the large sieve, the stopping-time argument, the Fourier identity and the hypothesis $t=0$ of Corollary 5). What is new: (i) the support bound in Theorem 2 and Theorem 3(b), the sum-of-squares estimate and the choice of constants are derived step by step; (ii) in Theorem 1(b) the expectation $\mathbb E\beta$ is computed and the good/bad decomposition is written with sub-probability measures; (iii) Corollary 5 is proved for measures of total mass $a\le1$ and the necessity of $t=0$ is shown by an example; (iv) the bound $O((\log p)^2)$ for all $\gamma$ is no longer listed as a result, because it follows from [3] and [4]; the fair-start bound of Theorem 1(b) is kept; (v) the comparison with papers 260 and 263 and with the literature is revised (Section 2), and the exact maximum of $\beta$ at fixed weight, with its source [4, Eq. (6.7)], is recorded in a remark; (vi) the manuscript follows the rStation section structure.

## 2. Related work and distinction

Mixing times of processes $X_{n+1}=a_nX_n+b_n \pmod p$ were studied by Chung, Diaconis and Graham [5] for $a_n=2$ and $b_n\in\{-1,0,1\}$ uniform. They showed that order $\log p\log\log p$ steps always suffice and that $1.02\log_2p$ steps suffice for almost all odd moduli. Hildebrand [6] obtained upper bounds of order $(\log p)^2$ for processes whose multiplier and innovation sequences are independent, with fixed integer-valued distributions and restrictions on the moduli, as stated in the abstract; we have checked the abstract but not the full text, and we do not claim that [6] applies or fails to apply to the present walk. Eberhard and Varjú [7] identified the constant $c=1.01136\ldots$ such that the mixing time is $(c+o(1))\log_2q$ for almost all odd $q$ in the Chung–Diaconis–Graham process, and showed more generally that the mixing time of $x\mapsto ax+b_n \pmod q$ with i.i.d. steps and a fixed integer multiplier $a$ is governed by the entropy of a self-similar Cantor-like measure (such as a Bernoulli convolution), up to a factor $1+o(1)$ when this entropy exceeds $(\log a)/2$. Their argument (entropy, truncation, large sieve) is the methodological precursor of Section 3.5. Breuillard and Varjú [8] prove cutoff for the chain $x_{n+1}=ax_n+b_n$ with a fixed multiplier $a\in\mathbb F_p^\times$ for most primes and most $a$, conditionally on the Riemann hypothesis for all Dedekind zeta functions, and weaker unconditional upper bounds. Hildebrand [9] studies a walk with independent innovation uniform on $\{-1,0,1\}$ and multiplier $2$ or $(p+1)/2$ chosen with equal probability, and shows that order $(\log p)^2$ steps are necessary and sufficient.

*Distinction.* In the walk studied here the multipliers are $1/2$ and $3/2$ modulo $p$ (that is, $(p+1)/2$ and $3(p+1)/2$), chosen with probabilities $1-\gamma$ and $\gamma$. They depend on $p$ and are not integers independent of $p$. After the affine change $Y=4X+2$ both branches have the constant innovation $1$ ($Y\mapsto Y/2+1$ and $Y\mapsto 3Y/2+1$), so the coupling of the additive term is not the essential difference; the difference is the random pair of rational multipliers. In [7] the relevant entropy may be smaller than the Shannon entropy of one step, because different words can give the same value. For the present walk, $\beta$ is injective on words of fixed weight (Lemma 6), so at most $n+1$ words collide, and the cutoff constant is the Shannon entropy $H$. This is our observation, not a result of [7]. Our method is elementary and unconditional, but it gives "almost all primes" and only for $2H>D$. We have not searched the literature exhaustively and make no priority claim beyond the cited works.

*Predecessors and concurrent work on the same operator.* The twisted transfer operator $P_{\theta,t}$ below and the commutator identity (Lemma 1) come from rStation papers 245 [10] and 255 [11]. Paper 255 proves a contraction after $O((\log d)^2)$ steps, a total-variation bound $O((\log d)^3)$ for $\theta\in[1/3,2/3]$ and fixed-weight equidistribution for coprime $d\le\exp(cL^{1/3})$; its Theorem 2 already extracts the weight coefficient by Fourier inversion and then applies Minkowski's inequality, which is the route of our Theorem 3(a). Paper 260 [3] was not used in the proofs below. It proves a logarithmic contraction time for the same operator, fixed-weight and ballot-conditioned equidistribution for coprime $d\le\exp(c\sqrt L)$ and a mean-square large-sieve bound over moduli for the ballot ensemble $E_0$ at slopes in $[1/2,\log_32]$ (its Theorem 4, for $Q\le2^{(H-\varepsilon)L}$). Paper 263 [4] extends the individual-modulus window to $\exp(cL/(\log L)^2)$, proves a total-variation bound $O(\log d(\log\log d)^2)$ for all $\theta$, and a lower bound of order $\log d$ for the half-life of the operator norm (not for total variation). Consequently Proposition 4 and Theorem 3(a) are concurrent with [3] and not new relative to it in substance, and the window of Theorem 3(a) is exceeded in [4], whose larger window is for total variation and relative errors of single residues, not for a rate $o(1/p)$. Theorem 3(b) concerns the full fixed-weight slice and general slopes; it is not implied by [3, Theorem 4], which is restricted to $E_0$, to slopes in $[1/2,\log_32]$ and to $Q\le2^{(H-\varepsilon)L}$. What we did not find in [3], [4], [10], [11] is the total-variation lower bound, the cutoff constant, the entropy-scale statement for the full slice and the fair-start bound of Theorem 1(b). The point-mass bound $O((\log p)^2)$ is not new: it follows from [3] and [4]. We found no theorem in these sources from which Theorem 1(a), Theorem 2 or Theorem 3(b) follows directly, but we have not carried out an exhaustive priority check.

## 3. Methods and proofs

### 3.1 Transfer operator

Let $d\ge5$ with $\gcd(d,6)=1$ (in the applications $d=p$ is prime). Let $\chi_\xi(x)=d^{-1/2}\mathrm{e}_d(\xi x)$ with $\mathrm{e}_d(y)=e^{2\pi i y/d}$ and
$$
P_{\theta,t}=(1-\theta)U_0+\theta e^{it}U_1,\qquad (U_0f)(x)=f(x/2),\quad (U_1f)(x)=f\bigl((3x+1)/2\bigr).
$$
The law of $X_n$ is $(P^*)^n\delta_0$ for $\theta=\gamma$, $t=0$. The same setting is used in [3] and [4]. The uniform distribution is invariant because $A$ and $B$ are bijections of $\mathbb Z/d\mathbb Z$. The operators $U_0,U_1$ are permutation operators, hence unitary on $\ell^2(\mathbb Z/d\mathbb Z)$, so $\|P_{\theta,t}\|\le1$ and $\|P_{\theta,t}^*\|\le1$. The space $\ell^2_0=\mathrm{span}\{\chi_\xi:\xi\ne0\}$ is invariant under $P_{\theta,t}$ and $P^*_{\theta,t}$.

**Lemma 1 (commutator).** $U_0U_1=U_1U_0T_{1/4}$, where $(T_af)(x)=f(x+a)$.

*Proof.* $B(A(x))=(3x/2+1)/2=A(B(x))+1/4$. $\square$ (The same identity appears in [10] and [11].)

**Lemma 2 (two-step majorant).** Let $r(\xi)$ be the centered representative of $\xi/4$ modulo $d$. The matrix of $P^2$ on $\ell^2_0$ has in column $\xi$ exactly three entries, in rows $\xi/4$, $9\xi/4$, $3\xi/4$, of modulus at most $(1-\theta)^2$, $\theta^2$ and $2\theta(1-\theta)|\cos(\pi r(\xi)/d)|$. The matrix $Q$ of these moduli has row and column sums at most $1$.

*Proof.* $U_0\chi_\xi=\chi_{\xi/2}$ and $U_1\chi_\xi=\mathrm{e}_d(\xi/2)\chi_{3\xi/2}$. The words $AA$, $BB$ and $\{AB,BA\}$ send $\chi_\xi$ to multiples of $\chi_{\xi/4}$, $\chi_{9\xi/4}$, $\chi_{3\xi/4}$. For the mixed pairs the amplitude is $\theta(1-\theta)e^{it}\bigl(\mathrm{e}_d(\xi/4)+\mathrm{e}_d(\xi/2)\bigr)=\theta(1-\theta)e^{it}\mathrm{e}_d(\xi/4)\bigl(1+\mathrm{e}_d(\xi/4)\bigr)$, of modulus $2\theta(1-\theta)|\cos(\pi r/d)|$. The three target frequencies are distinct, because the differences $(\xi/4)\cdot\{2,6,8\}$ are units modulo $d$ times $\xi$ and $\gcd(d,6)=1$. The sums follow from $(1-\theta)^2+\theta^2+2\theta(1-\theta)=1$ and from the fact that $\xi\mapsto\xi/4,\,9\xi/4,\,3\xi/4$ are bijections. $\square$

**Lemma 3 (escape).** Let $m=\lceil\log_4d\rceil$. For every $\xi_0\not\equiv0$ and every choice $K_0,\dots,K_{m-1}\in\{0,1,2\}$ there is $j\in\{0,\dots,m\}$ with $|r_j|\ge d/16$, where $\xi_{j+1}=3^{K_j}\xi_j/4$ and $r_j$ is the centered representative of $\xi_j/4$.

*Proof.* Suppose not. Then for all $j<m$: $4r_{j+1}\equiv3^{K_j}r_j \pmod d$, $|4r_{j+1}|<d/4$ and $|3^{K_j}r_j|<9d/16$. The difference has modulus below $13d/16<d$ and is a multiple of $d$, hence zero. By induction $4^mr_m=3^{\sum K_j}r_0$, so $4^m\mid r_0$. But $0<|r_0|<d\le4^m$, a contradiction. $\square$

(The same statement with threshold $d/13$ and length $\lceil\log_4(d/13)\rceil$ is Lemma 3.1 of [3]. The idea is not new relative to [3].)

**Proposition 4 (block contraction).** Let $\alpha=2\theta(1-\theta)$, $\theta_0=1-\alpha(1-\cos(\pi/16))$, $m=\lceil\log_4 d\rceil$ and $b=2(m+1)$. For all $d\ge5$ with $\gcd(d,6)=1$, all $\theta\in(0,1)$ and all $t\in\mathbb R$,
$$
\bigl\|P_{\theta,t}^{\,b}\big|_{\ell^2_0}\bigr\|\le\sqrt{\theta_0}.
$$

*Proof.* The entries of $P^b=(P^2)^{m+1}$ are majorized in modulus by those of $Q^{m+1}$. A column of $Q$ is a sub-probability distribution on three targets (probabilities $(1-\theta)^2,\theta^2,\alpha$), damped by $|\cos(\pi r_j/d)|$ at the target of weight $\alpha$. The column sum of $Q^{m+1}$ is therefore $\mathbb E\prod_{j=0}^{m}w_j$ along a forward path with independent $K_j\in\{0,1,2\}$, $\Pr(K_j=1)=\alpha$, where $w_j=|\cos(\pi r_j/d)|$ if $K_j=1$ and $w_j=1$ otherwise. By Lemma 3 every path has a first index $\tau\le m$ with $|r_\tau|\ge d/16$. The event $\{\tau=j\}$ and the value $r_j$ depend only on $K_0,\dots,K_{j-1}$, and $K_j$ is independent of them. Conditionally on the past and on $\{\tau=j\}$, the factor $w_j$ has expectation $1-\alpha+\alpha|\cos(\pi r_j/d)|\le1-\alpha(1-\cos(\pi/16))=\theta_0$, because $|r_j|\ge d/16$ and $|r_j|<d/2$. All other factors are at most $1$. Hence $\mathbb E\prod_jw_j\le\sum_j\Pr(\tau=j)\theta_0=\theta_0$. The column sums of $Q^{m+1}$ are at most $\theta_0$ and the row sums are at most $1$ (Lemma 2). The Schur test gives $\|Q^{m+1}\|\le\sqrt{\theta_0\cdot1}$. $\square$

*Comparison with [3, Theorem 1].* There $\|\mathcal T^{(L)}\|^2\le(1-\gamma_2)^{J(L,d)}$ with $\gamma_2=\alpha\sin^2(\pi/13)$ and blocks of length $2(B_d+1)$, $B_d=\lceil\tfrac12\log_2(d/13)\rceil$. The structure is the same. At $\theta=1/2$, on $\ell^2_0$ (on the full space the untwisted norm is $1$), Proposition 4 guarantees $\|P^N|_{\ell^2_0}\|\le1/2$ after $144$ blocks of length $2(m+1)$, e.g. $3168$ steps for $d=10^6+1$, while the explicit constants of [3] guarantee the same bound after $J_0=48$ blocks of length $2(B_d+1)$, i.e. $960$ steps. These are guaranteed upper bounds, not exact half-lives, and the comparison depends on the norm convention of [3], which we read as the norm on the space of functions with sum zero. Proposition 4 is included because its proof is short and explicit.

**Corollary 5.** Let $P=P_{\theta,0}$ (no twist), and let $\mu$ be a finite measure on $\mathbb Z/d\mathbb Z$ of total mass $a$. For all $N$,
$$
\tfrac12\|(P^*)^N\mu-aU\|_1\le\tfrac12\,\theta_0^{\lfloor N/b\rfloor/2}\Bigl(d\sum_x\mu(x)^2\Bigr)^{1/2}.
$$

*Proof.* Set $t=0$. Then $P^*$ preserves total mass and $U$, so $(P^*)^N\mu-aU=(P^*)^N(\mu-aU)$ and $\mu-aU\in\ell^2_0$ (its sum is zero). Write $N=qb+s$ with $q=\lfloor N/b\rfloor$, $0\le s<b$. Since $\|P^*\|\le1$ and $\|(P^*)^b|_{\ell^2_0}\|=\|P^b|_{\ell^2_0}\|\le\sqrt{\theta_0}$, we get $\|(P^*)^N(\mu-aU)\|_2\le\theta_0^{q/2}\|\mu-aU\|_2$. Moreover $\|f\|_1\le\sqrt d\|f\|_2$ and $\|\mu-aU\|_2^2=\sum_x\mu(x)^2-a^2/d\le\sum_x\mu(x)^2$. $\square$

The restriction to $t=0$ is necessary: for $\theta=1/2$, $t=\pi$, $\mu=U$ and $N=b$ one has $P^*U=0$, so the left-hand side is $1/2$ while the right-hand side is smaller than $1/2$. For the point mass $\delta_0$, Corollary 5 gives $t(\varepsilon)=O((\log p)^2)$ for all $\gamma$. This is not new; it follows from [3] and from [4, Theorem 2(2) and Theorem 3(1)], which give $O(\log d(\log\log d)^2)$ for all $\theta$.

### 3.2 Proof of Theorem 1(a)

A word with $k$ ones has probability $2^{-I}$, $I=nH+(k-\gamma n)\log_2\frac{1-\gamma}{\gamma}$. By Chebyshev, with probability at least $1-\eta$ we have $|k-\gamma n|\le c\sqrt n$, $c=\sqrt{\gamma(1-\gamma)/\eta}$. These words have probability at least $2^{-nH-cL\sqrt n}$, $L=|\log_2\frac{1-\gamma}{\gamma}|$, so their endpoints lie in at most $2^{nH+cL\sqrt n}$ residue classes and $d(n)\ge1-\eta-2^{nH+cL\sqrt n}/p$. With $\eta=(1-\varepsilon)/2$ and $n=\lfloor(\log_2p)/H-C\sqrt{\log_2p}\rfloor$, $C$ large, the right-hand side exceeds $\varepsilon$. Monotonicity of $d(n)$ gives $t(\varepsilon)\ge n$. $\square$

### 3.3 Injectivity and Theorem 1(b)

**Lemma 6 (injectivity).** For fixed $n$ and fixed weight, $w\mapsto\beta_w$ is injective. Hence every integer has at most $n+1$ preimages under $w\mapsto\beta_w$ among words of length $n$.

*Proof.* For a word $bw$ with first bit $b$, $\beta(bw)=2\beta(w)+b\,3^{|w|_1}$. The parity of $\beta(bw)$ is $b$, so $\beta$ determines the first bit. If the weight $k$ of $bw$ is known, the weight of $w$ is $k-b$, so the term $b\,3^{k-b}$ is known and $\beta(w)$ is determined. Induction on the length proves injectivity. There are $n+1$ possible weights. $\square$

*Proof of Theorem 1(b).* Let $\gamma=1/2$, $n_0=\lfloor\log_2p\rfloor$ and $\eta>0$. Write $X_j=\beta_j/2^j$ for the position (as a rational number, before reduction modulo $p$) after $j$ steps. For fair bits $\mathbb E[X_{j+1}\mid X_j]=\tfrac12\cdot\tfrac{X_j}2+\tfrac12\cdot\tfrac{3X_j+1}2=X_j+\tfrac14$, so $\mathbb EX_{n_0}=n_0/4$ and $\mathbb E\beta=n_02^{n_0}/4$. Let $G$ be the set of words of length $n_0$ with $\beta\le M:=n_02^{n_0}/(4\eta)$. By Markov, $G^c$ has mass at most $\eta$. Let $\mu_G$ be the law (mod $p$) of the endpoints of words in $G$, of mass $a\ge1-\eta$, and $\mu_B$ that of the other words, of mass $1-a\le\eta$. Each integer in $[0,M]$ has at most $n_0+1$ preimages (Lemma 6), each word has mass $2^{-n_0}<2/p$, and each residue class contains at most $1+M/p$ integers of $[0,M]$. Since $2^{n_0}\le p$, $M/p\le n_0/(4\eta)$, so $\|\mu_G\|_\infty\le2(n_0+1)(1+n_0/(4\eta))/p$ and $p\sum\mu_G^2\le p\|\mu_G\|_\infty=O_\eta((\log p)^2)$. The law after $n_0+N$ steps is $(P^*)^N(\mu_G+\mu_B)$ with $P=P_{1/2,0}$. Both $(P^*)^N\mu_B$ and $(1-a)U$ are measures of mass $1-a$, so $\tfrac12\|(P^*)^N\mu_B-(1-a)U\|_1\le1-a\le\eta$. Corollary 5 applied to $\mu_G$ gives
$$
d(n_0+N)\le\tfrac12\theta_0^{\lfloor N/b\rfloor/2}\,O_\eta(\log p)+\eta .
$$
With $\eta=\varepsilon/2$ and $N=b\cdot O(\log\log p)$, $b=O(\log p)$, we get $t(\varepsilon)=O(\log p\log\log p)$. $\square$

Paper 263 [4] (Theorem 2(2), (4.4)) gives $O(\log d(\log\log d)^2)$ at $\gamma=1/2$. The bound here is better by a factor $\log\log p$, for primes.

### 3.4 Large sieve

**Lemma 7 (large sieve over primes).** Let $\nu$ be a measure on the integers in $[0,R]$ of total mass $a$. Let $\pi_P=\pi(2P)-\pi(P)>0$, and $\nu_p$ the image of $\nu$ modulo $p$. Then
$$
\frac1{\pi_P}\sum_{P<p\le2P}\Bigl(\tfrac12\|\nu_p-aU_p\|_1\Bigr)^2\le\frac{R+1+4P^2}{4\pi_P}\sum_j\nu(j)^2.\tag{1}
$$

*Proof.* With $f=\nu_p-aU_p$, $\|f\|_1^2\le p\|f\|_2^2=\sum_{t\ne0}|\hat\nu(t/p)|^2$, where $\hat\nu(s)=\sum_j\nu(j)e(-js)$ (Parseval for the non-normalized transform; the zero frequency cancels). The fractions $t/p$, $P<p\le2P$, $0<t<p$, are pairwise at circular distance (modulo $1$) at least $(2P)^{-2}$: for different prime denominators $p\ne q$ the distance is a positive integer multiple of $1/(pq)$, and for equal denominators it is at least $1/p$. The additive large sieve inequality of Montgomery and Vaughan [2] gives $\sum_p\sum_{t\ne0}|\hat\nu(t/p)|^2\le(R+1+4P^2)\sum_j\nu(j)^2$. $\square$

### 3.5 Proof of Theorem 2

Let $2H>D$ and $\varepsilon\in(0,1)$. Choose $C=C(\gamma,\varepsilon)$ with $\gamma(1-\gamma)/C^2\le\varepsilon/4$, then $B$ with $BH\ge LC\sqrt{2/H}+1$, and put $n=\lceil(\log_2P)/H+B\sqrt{\log_2P}\rceil$.

*Good words.* Let $G=\{\max_{i\le n}|S_i-\gamma i|\le C\sqrt n\}$ (all prefixes are typical). By Kolmogorov's maximal inequality $\Pr(G^c)\le n\gamma(1-\gamma)/(C^2n)=\gamma(1-\gamma)/C^2\le\varepsilon/4$. Let $\nu(j)=\Pr(\beta=j,\ G)$ and $a=\Pr(G)\ge1-\varepsilon/4$. Then
$$
\mathrm{TV}(\mathrm{Law}(X_n),U)\le\tfrac12\|\nu_p-aU_p\|_1+(1-a)\le\tfrac12\|\nu_p-aU_p\|_1+\varepsilon/4 .
$$
The factor $2^{-n}$ only permutes the residue classes.

*Support.* On $G$, $|S_i-\gamma i|\le C\sqrt n$ and $|S_n-\gamma n|\le C\sqrt n$ give $S_n-S_i\le\gamma(n-i)+2C\sqrt n$ for every $i$. Hence each term of $\beta$ satisfies
$$
3^{S_n-S_i}2^{i-1}\le2^{\,i+\gamma(n-i)\log_23+2C\log_23\sqrt n}.
$$
The exponent is linear in $i$ on $[1,n]$, so it is at most $\max(n,\gamma n\log_23)+2C\log_23\sqrt n=Dn+2C\log_23\sqrt n$. Therefore, on $G$,
$$
\beta\le n\,2^{Dn+2C\log_23\sqrt n}=:R=P^{D/H+o(1)}\le P^{2-\eta_0}\quad(P\ \text{large}),
$$
for some $\eta_0>0$, because $D/H<2$.

*Sum of squares.* A word with $k$ ones has probability $2^{-I}$, $I=nH+(k-\gamma n)\log_2\frac{1-\gamma}{\gamma}$ (Section 3.2). On $G$, $|k-\gamma n|\le C\sqrt n$, so each word has probability at most $2^{-nH+LC\sqrt n}$, and each integer has at most $n+1$ preimages (Lemma 6). So $\sum\nu^2\le\|\nu\|_\infty a\le(n+1)2^{-nH+LC\sqrt n}$.

*Insert into (1).* $R+1+4P^2\le6P^2$, $2^{-nH}\le P^{-1}2^{-BH\sqrt{\log_2P}}$ and $\sqrt n\le\sqrt{2\log_2P/H}$ for large $P$. Hence
$$
\frac1{\pi_P}\sum_p\Bigl(\tfrac12\|\nu_p-aU_p\|_1\Bigr)^2\le\tfrac32(n+1)\frac P{\pi_P}\,2^{-\sqrt{\log_2P}}=:\delta_P\to0,
$$
since $P/\pi_P=O(\log P)$ and $n=O(\log P)$. By Markov's inequality at most $4\delta_P\pi_P/\varepsilon^2=o(\pi_P)$ primes in $(P,2P]$ have $\tfrac12\|\nu_p-aU_p\|_1>\varepsilon/2$. For all other primes $d_p(n)\le3\varepsilon/4<\varepsilon$, and by monotonicity $t_p(\varepsilon)\le n\le(\log_2p)/H+B\sqrt{\log_2p}+1$. Together with Theorem 1(a) (applied with $p\le2P$) this proves Theorem 2. $\square$

*Remark (why the prefixes are controlled).* The exponent $D$ is not the maximum of $\beta$ over all words of weight $\approx\gamma n$. By an exchange argument, swapping adjacent bits "10" to "01" doubles exactly one term of $\beta$ and changes no other, so $\max_{w\in\Omega_{n,k}}\beta_w=2^{n-k}(3^k-2^k)$, attained at $0^{n-k}1^k$. This is $2^{n\kappa(k/n)+o(n)}$ with $\kappa(u)=1+u(\log_23-1)>D(u)$ for $0<u<1$, and is the content of [4, Eq. (6.7)]. The sorted word has $S_i=0$ at $i=n-k$, far outside $G$. Hence the global maximum is not the right quantity for the argument above, which excludes such words through the prefix control. Controlling only the terminal weight would make the same sieve argument work only for $2H>\kappa$, approximately $0.1222<\gamma<0.7947$; we do not use this and make no claim about other methods.

*The boundary $2H=D$.* At $2H=D$ the support bound is $R=P^{2+o(1)}$, and the $o(1)$ in the exponent is not controlled by the saving $2^{-\sqrt{\log_2P}}$ in the right-hand side of (1), so the method gives nothing. For $\gamma\notin(\gamma_1,\gamma_2)$ this paper makes no statement about the cutoff.

### 3.6 Proof of Theorem 3

*(b).* Put $u=k/n\in J$ and let $b_k=\binom nku^k(1-u)^{n-k}=\Pr_u(S_n=k)\asymp n^{-1/2}$ uniformly on $J$. Let $G'=\{\max_{i\le n}|S_i-ui|\le n^{2/3}\}$, an event on words of length $n$. The uniform law on $\Omega_{n,k}$ equals the Bernoulli($u$) law conditioned on $S_n=k$. By Hoeffding and a union bound, $\Pr_u(G'^c)\le2ne^{-2n^{1/3}}$, so dividing by $b_k$ gives $\Pr(G'^c\mid S_n=k)=O(n^{3/2}e^{-2n^{1/3}})=o(1)$. (The truncation is centred at $ui$, the mean under Bernoulli($u$), not at $\alpha i$ for a limit $\alpha$.) On $G'$, $S_n-S_i=k-S_i\le u(n-i)+n^{2/3}$ and the argument of Section 3.5 gives $\beta\le n2^{nD(u)+O(n^{2/3})}=:R$. Let $\nu$ be the measure $\Pr(\beta=j,\ G')$ of mass $a=1-o(1)$. By Lemma 6 its support has $\le\binom nk$ points of mass $1/\binom nk$ each, so $\sum\nu^2\le1/\binom nk\le(n+1)2^{-nH_2(u)}$. From (A) and (B) and $H_2\le1\le D$ we get $(1+\delta)\log_2P\le n\le2\log_2P$, so $n=\Theta(\log P)$ and $2^{O(n^{2/3})}=P^{o(1)}$. Then $R\le P^{2-\delta'+o(1)}$, and by (1)
$$
\frac1{\pi_P}\sum_p\Bigl(\tfrac12\|\nu_p-aU_p\|_1\Bigr)^2\le\frac{(n+1)}{4\pi_P}\bigl(P^{2-\delta'+o(1)}+1+4P^2\bigr)P^{-(1+\delta)}\le(n+1)\frac P{\pi_P}P^{-\delta}\,(1+o(1))\to0 .
$$
Since $\mathrm{TV}\le\tfrac12\|\nu_p-aU_p\|_1+(1-a)$ and $1-a\to0$, Markov's inequality (with an error threshold tending to zero, e.g. the fourth root of the mean) gives the claim. $\square$

*(a).* The conditional law given $S_n=k$ does not depend on the Bernoulli parameter $u$; take $u=k/n$. Then $b_k=\Pr_u(S_n=k)\asymp n^{-1/2}$ uniformly on $J$ (for fixed $u=1/2$ and $k=n/4$ it would be exponentially small and the bound below useless). Let $P^*_{u,s}$ be the adjoint of $P_{u,s}$, so that the $B$-step of $P_{u,s}$ carries $e^{is}$ and that of $P^*_{u,s}$ carries $e^{-is}$; hence $P^*_{u,-t}$ carries $e^{+it}$ on the $B$-step, which extracts the weight. With $\mu_k=\mathrm{Law}(X_n\mid S_n=k)$, Fourier inversion in the number of ones (the route of [11, Theorem 2]) reads
$$
b_k\big(\mu_k-U\big)=\frac1{2\pi}\int_0^{2\pi}e^{-ikt}\,(P_{u,-t}^{*})^{n}(\delta_0-U)\,dt .
$$
The constant frequency $\xi=0$ contributes exactly the mass $b_kU$, and $\delta_0-U\in\ell^2_0$ with $\|\delta_0-U\|_2=\sqrt{1-1/p}$. Minkowski's inequality and Proposition 4 (uniform in the twist; the remaining $n\bmod b$ steps have norm at most $1$) give
$$
\mathrm{TV}\bigl(\mu_k,U\bigr)\le\frac{\sqrt{p-1}\,\theta_0(u)^{\lfloor n/b\rfloor/2}}{2\,b_k}.
$$
For $p\ge5$ we have $b\le(\ln p)/\ln2+4\le4\ln p$. With $\ln p\le c\sqrt n$ and $a=a(J)$,
$$
\ln(p\cdot\mathrm{TV})\le1.5\ln p+\tfrac12\ln n-\frac{n\,a}{8\ln p}+O(1)\le1.5\,c\sqrt n-\frac{a\sqrt n}{8c}+\tfrac12\ln n+O(1),
$$
which tends to $-\infty$ when $c^2<a/12$. $\square$

## 4. Results and supporting evidence

*The range of Theorem 2.* The condition $2H_2(\gamma)>D(\gamma)$ defines the interval $(\gamma_1,\gamma_2)=(0.110027\ldots,0.829982\ldots)$. For $\gamma\le1/\log_23\approx0.6309$ it reads $H_2(\gamma)>1/2$, with root $\gamma_1$; for larger $\gamma$ it reads $2H_2(\gamma)>\gamma\log_23$, with root $\gamma_2$. The conclusion of Theorem 2 is a statement for each fixed $\gamma$ in this interval; no numerical computation enters the proof.

*Formal verification.* A separate Lean 4 package (see Section 6) formalizes the finite lower bound for an arbitrary endpoint map with real Bernoulli word mass and explicit variance, the mean and tail of the number of ones, the mass of a fixed-weight slice, the conditional slice probability as a ratio of counts, and the injectivity of $\beta$ on a fixed weight. Lemma 3, Proposition 4, the large-sieve step, the support bound of Section 3.5 and all asymptotic estimates are written proofs and are not formalized.

## 5. Limitations and scope

- Theorem 1(a) holds for all primes. Theorems 2 and 3(b) hold for almost all primes, and Theorem 2 only for $\gamma_1<\gamma<\gamma_2$. For $\gamma$ outside this interval no cutoff is shown.
- The upper bound for all primes and all $\gamma$ is that of paper 263 [4], not ours. The block contraction (Proposition 4) is weaker in its constant than [3].
- The Lean package does not formalize the large-sieve step, Lemma 3, Proposition 4 or the support bound. The manuscript has not been checked by an independent expert.
- The results say nothing about Collatz cycles. The primes relevant for cycles divide $2^L-3^k$; this is a thin set that a statement about almost all primes can miss. The fixed-weight range $\ln p\le c\sqrt n$ of Theorem 3(a) is far from the cycle range $p\approx2^n$.

## 6. Reproducibility

- *Lean package, programs and census data:* public repository [12], commit `689bcd349d72884cf1522b2d3545406cf4488a04`. The directory `research/walk_mod_p/lean` contains the Lean sources. The scripts `scripts/check_axioms.sh` and `scripts/check_forbidden.sh` check that the six declarations depend only on `propext`, `Classical.choice`, `Quot.sound`, with no `sorry`, `native_decide` or own axiom.
- The interval endpoints $\gamma_1,\gamma_2$ are roots of one-variable equations and can be reproduced by bisection of $2H_2(\gamma)-D(\gamma)$.
- All proofs in the manuscript are self-contained apart from the cited results [2], [3], [4], [10], [11].

## 7. Authorship statement

The problem was formulated and directed by konan108. The arguments, proofs, code and Lean were produced with substantial assistance from AI systems (Claude by Anthropic and ChatGPT by OpenAI). The author has no formal training in mathematics and cannot independently verify every argument.

## References

[1] C. Böhm, G. Sontacchi. On the existence of cycles of given length in integer sequences like $x_{n+1}=x_n/2$ if $x_n$ even, and $x_{n+1}=3x_n+1$ otherwise. Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Natur. (8) 64 (1978), 260–264. https://www.bdim.eu/item?id=RLINA_1978_8_64_3_260_0

[2] H. L. Montgomery, R. C. Vaughan. The large sieve. Mathematika 20 (1973), 119–134. https://doi.org/10.1112/s0025579300004708

[3] rStation Collatz paper 260, version 1. 2026. https://rstation.ai/problems/collatz/papers/260/v1

[4] rStation Collatz paper 263, version 1. 2026. https://rstation.ai/problems/collatz/papers/263/v1

[5] F. R. K. Chung, P. Diaconis, R. L. Graham. Random walks arising in random number generation. Ann. Probab. 15 (1987), 1148–1165. https://doi.org/10.1214/aop/1176992088

[6] M. Hildebrand. Random processes of the form $X_{n+1}=a_nX_n+b_n \pmod p$. Ann. Probab. 21 (1993), 710–720. https://doi.org/10.1214/aop/1176989264

[7] S. Eberhard, P. P. Varjú. Mixing time of the Chung–Diaconis–Graham random process. Probab. Theory Related Fields 179 (2021), 317–344. https://doi.org/10.1007/s00440-020-01009-1

[8] E. Breuillard, P. P. Varjú. Cut-off phenomenon for the $ax+b$ Markov chain over a finite field. Probab. Theory Related Fields 184 (2022), 85–113. https://doi.org/10.1007/s00440-022-01161-w

[9] M. Hildebrand. A multiplicatively symmetrized version of the Chung–Diaconis–Graham random process. J. Theoret. Probab. 35 (2022), no. 2, 1216–1225. https://doi.org/10.1007/s10959-021-01088-3

[10] konan108. Collatz cycle numerators modulo a fixed divisor: a Lean-verified zero-residue asymptotic, Syracuse compositions and the relation-lattice trace. rStation Collatz paper 245, version 3. 2026. https://rstation.ai/problems/collatz/papers/245/v3

[11] rStation Collatz paper 255, version 1. 2026. https://rstation.ai/problems/collatz/papers/255/v1

[12] konan108. Repository of this paper. https://github.com/konan108/collatz-walk-mod-p (commit `689bcd349d72884cf1522b2d3545406cf4488a04`).
