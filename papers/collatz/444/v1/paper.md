# Collatz Dynamics on Polynomials and $k$-Full Integers: Critical-Strip Cascades, Post-Barrier Mixing, and Pell Orbits

## 1. Conventions and contributions

| Symbol | Meaning |
| --- | --- |
| $k,d$ | Fullness index and polynomial degree, respectively |
| $\mathcal F_k(X),\mathcal F_{k,\mathrm{odd}}(X)$ | Positive $k$-full integers at most $X$, and their odd subset. The integer $1$ is included |
| $\mathcal M_k$ | Cores with each prime exponent in $\{0,k+1,\ldots,2k-1\}$ |
| $v_p$ | Prime valuation, with $v_p(0)=+\infty$ |
| $T,T_{a,q}$ | Shortcut map and its odd affine variant: $x/2$ for even $x$, $(ax+q)/2$ for odd $x$. For $T$, $(a,q)=(3,1)$ |
| $U,U_-$ | Maps $(3x+1)/2^{v_2(3x+1)}$ and $(3x-1)/2^{v_2(3x-1)}$ on positive odd $x$ |
| $b_i,o_L$ | $T^i(x)\bmod2$ and $\sum_{i=0}^{L-1}b_i(x)$ |
| $\mu_2,\mathsf H_{p,j}$ | Haar probability on $\mathbb Z_2$ and uniform probability modulo $p^j$ |
| $\mathcal L_{\mathcal A}(f),\operatorname{TV}$ | Law under uniform sampling from the indicated ensemble, and half the $\ell^1$ distance |
| $e(z),\gamma_*$ | $\exp(2\pi iz)$ and $1-\tfrac12\log_2 3$ |

Polynomials are sampled by index, with multiplicity. A *full parity-word* comparison concerns all $2^L$ states of $(b_0,\ldots,b_{L-1})$. An *odd-count* comparison concerns its $L+1$ possible sums. An *endpoint* comparison concerns residues of $T^L(x)$, or their joint law with $o_L$ when both coordinates are specified. For a dyadic cylinder of depth $j$, fixing the first $j$ parities leaves an affine map $T^j$ with an odd slope in the cylinder coordinate. Hence words of length $j$ biject with residues mod $2^j$, and later bits are independent fair bits under Haar probability on that cylinder.

| Contribution | Scope |
| --- | --- |
| Valuation and character laws | Full ensembles retain a geometric echo of the initial even strata. The odd ensembles have finite leading-order washout and secondary character terms |
| Effective mixing | Complete words up to the counting scale. Counts, joint endpoints, and later word blocks at longer clocks |
| Transition rigidity | Pell-unit parity decides square targets. Fixed two-step kernels give genus-one curves. Cycle kernels satisfy an unconditional density bound |

Terras [1] and Everett [2] provide the stopping-time framework. Korec [3] and Tao [4] give descent and almost-boundedness results for ordinary integers, with renewal and predecessor results in [15] and [16]. The counting and progression literature includes Erdős and Szekeres [5], Bateman and Grosswald [6], Golomb [7], Ivić and Shiu [8], Chan and Tsang [10], Chan [11], and Sripayap, Ruengsinsub, and Srichan [12]. Besicovitch [9] is the radical-independence precedent for our Fourier energy argument. The cubefull progression comparison also appears in Zhong and Ma [13]. Our use of classical progression coefficients concerns their projections under Collatz iteration, including the Walsh signs and the times at which those projections vanish.

Short perfect-power transitions and visit sparsity were treated in [17] and [18]. Missing-digit ensembles, exact landings, and smooth ensembles are treated in [20], [21], and [22], respectively. The curvature and ineffective residue inputs in [19] give polynomial descent on a polylogarithmic scale. Our polynomial claims use effective dyadic bounds to reach power-law descent. The operator theorem and the quadratic and powerful cases come from [23]. We add the all-degree input estimates, the explicit full-word bound, the delayed-block comparison, and the $k$-full local and Pell classifications.

## 2. Main theorems

### Theorem 1. Valuations, leaves and the geometric echo

For fixed $k\ge2$, every $n\in\mathcal F_k$ has a unique representation $n=a^k m$ with $m\in\mathcal M_k$. Then
$$|\mathcal F_k(X)|=c_kX^{1/k}+O_k(X^{1/(k+1)}),\qquad c_k=\prod_p\left(1+\sum_{j=k+1}^{2k-1}p^{-j/k}\right).$$
Put $z_k=2^{-1/k}$. There is zero mass at $1\le v_2(n)\le k-1$. The limiting odd mass is $p_{\mathrm{odd}}(k)=2(1-z_k)/(3-2z_k)$ and the limiting mass at $j\ge k$ is $p_{\mathrm{odd}}(k)2^{-j/k}$. The mean tends to $(k-(k-1)z_k)/[(3-2z_k)(1-z_k)]$. The limiting fraction divisible by $3$ is $1/(4-3\cdot 3^{-1/k})$, in both the full and odd ensembles. An odd multiple of $3$ has no $U$-predecessor.

Let $\lambda_k$ be the limiting dyadic law on the odd ensemble, and put $W=t_{\mathrm{wash}}(k)$ as in Theorem 2. For $L\ge1$ let $\lambda_{k,i,L}$ be the law of $T^i$ under $\lambda_k$ modulo $2^L$. Define
$$\Delta_{k,L}=p_{\mathrm{odd}}(k)\left(\sum_{i=0}^{W-1}z_k^{-i}(\lambda_{k,i,L}-\mathsf H_{2,L})+\sum_{h\ge1}z_k^h((2^h)_*\lambda_k\bmod2^L-\mathsf H_{2,L})\right),\quad C_{k,L}=\tfrac12\|\Delta_{k,L}\|_1.$$
Then for $t\ge k+W-1$ the limiting TV of $T^t\bmod2^L$ is $C_{k,L}2^{-t/k}$. For odd $k$ and $L=1$ it is $(1-p_{\mathrm{odd}}(k))/2$ at $1\le t<k$. The ratio across step $k$ is $2^{1-1/k}-1$, and $C_{k,1}=(2-2^{1/k})/(3\cdot2^{1/k}-2)$. For $k=2$, set $p=p_{\mathrm{odd}}(2)$, $z=2^{-1/2}$, and use $w_r,L_\chi,Z$ from Theorem 2. The values at $t=2,3$ are respectively $1/2-p(1+L_{8,+}/Z)/2-pz^2$ and $1/2-p/2-pz^2(w_3+w_7)-pz^3$. The latter is larger. Thereafter
$$C_{2,1}=\frac{2\sqrt2-1}{7}\left(1+\frac{L_4-\sqrt2 L_{8,+}}{Z}\right).$$

### Theorem 2. Walsh laws, washout and sign-dependent drift

Use $L_{\mathrm{odd}}(s,\chi)$ for a Dirichlet series with the factor at $2$ omitted, $Z=L_{\mathrm{odd}}(3/2,\mathbf1)$, and $L_\chi=L_{\mathrm{odd}}(3/2,\chi)$. For the three real primitive characters of conductor $4$ or $8$, use $\chi_4,\chi_{8,+},\chi_{8,-}=\chi_4\chi_{8,+}$, with $\chi_4(r)=(-1)^{(r-1)/2}$ and $\chi_{8,+}(r)=(-1)^{(r^2-1)/8}$ on odd $r$. For $\Re s>1/2$,
$$F_{2,\mathrm{odd}}(s,\chi)=\sum_{n\in\mathcal F_{2,\mathrm{odd}}}\chi(n)n^{-s}=\frac{L_{\mathrm{odd}}(2s,\chi^2)L_{\mathrm{odd}}(3s,\chi^3)}{L_{\mathrm{odd}}(6s,\chi^6)}.$$
In the odd powerful ensemble the limiting weights $w_r$ modulo $8$ are
$$w_r=\tfrac14(1+\chi_4(r)L_4/Z+\chi_{8,+}(r)L_{8,+}/Z+\chi_{8,-}(r)L_{8,-}/Z).$$
The Walsh signs of $b_1,b_2,b_1+b_2$ are $\chi_4,-\chi_{8,+},-\chi_{8,-}$, respectively. Against Haar mod $2^L$, the limiting TV at times $0,1,2,3$ is $1/4+L_{8,-}/(2Z),w_1-1/4,L_{8,+}/(2Z),0$ for $L\ge3$. At smaller depths take the corresponding projections.

For a starting law $\lambda$, let $F_\lambda(t)$ denote limiting survival above or at the starting value through time $t$, as computed on increasing finite ensembles. Write $F_{\mathrm{odd}}$ for uniform odd inputs, and let $\rho_{110}(t)$ be the share of corresponding surviving words starting with $110$. For $t\ge3$,
$$F_{\mathcal F_{2,\mathrm{odd}}}(t)=4(w_7+(w_3-w_7)\rho_{110}(t))F_{\mathrm{odd}}(t).$$
The coefficient is strictly between $4w_7$ and $2(w_3+w_7)$ for $t\ge4$ and equals the upper value for $t=3$. Moreover $\mathbb P(U(n)\equiv1\bmod3)\to w_1+w_5/3>2/3$, whereas $\mathbb E[v_2(3n+1)]\to1+w_1+3w_5<2$. The limiting mean of $v_2(3n-1)$ is $1+3w_3+w_7<\log_2 3$ at $k=2$ and exceeds $\log_2 3$ for every $k\ge3$.

For every $k\ge2$ and odd $a,q$, the leading odd-ensemble law under $T_{a,q}$ is Haar after $t_{\mathrm{wash}}(k)=v_2(k)+2$ steps for even $k$, and one step for odd $k$. For $k\equiv2\bmod4$ the clock is sharp for the shortcut map. In particular $E_k(\chi_{8,+})>0$, where $E_k(\chi)=\prod_{p\ge3}(1+\sum_{j=k+1}^{2k-1}\chi(p)^j p^{-j/k})$. At odd primes, the leading powerful mod-$3$ bias and the leading cubefull mod-$9$ cubic bias are the normalized core products with $p=2,3$ omitted, conditional on coprimality to $3$.

### Theorem 3. Critical-strip terms and dyadic pole filtration

For odd $k\ge3$ and nonprincipal dyadic $\chi$ with $\operatorname{cond}(\chi)\mid 2^{v_2(k+1)+2}$,
$$\sum_{n\in\mathcal F_{k,\mathrm{odd}}(X)}\chi(n)
=C_{k,\chi}X^{1/(k+1)}+O_k\left(X^{1/(k+2)}\log(2X)\right),$$
$$C_{k,\chi}=\frac4{\pi^2}L_{\mathrm{odd}}\left(\frac{k}{k+1},\bar\chi\right)
\prod_{p\ge3}\left(1+\frac p{p+1}\sum_{j=k+2}^{2k-1}\chi(p)^j p^{-j/(k+1)}\right).$$
For nonprincipal characters of conductor dividing $16$, $\operatorname{Re} L_{\mathrm{odd}}(\sigma,\chi)>0$ at real $\sigma>0$. For the principal character the series is positive for $\sigma>1$. For each fixed $L\ge1$ the cubefull odd ensemble has TV $\Theta_L(X^{-1/12})$ at times $1,2,3$, and $o(X^{-1/12})$ at time $4$, where this last little-oh has constants depending on the fixed modulus depth.

An even exponent $j\in[k,2k-1]$ allows dyadic poles at $s=1/j$ via $\chi^j=\mathbf1$. Its residue contribution is uniform after $v_2(j)+2$ steps, including the $j=8$ contribution at step $5$ for $k=6$. The deepest allowed clock is $t_{\mathrm{deep}}(k)=\lceil\log_2 k\rceil+2$. This pole statement allows cancellations in the coefficients.

### Theorem 4. Full words, odd counts and delayed endpoint laws

**4A. Full words.** For $k\ge2$ let $D_k(s)=\prod_{p\ge3}(1+\sum_{j=k+2}^{2k-1}p^{-js})$ and $W=t_{\mathrm{wash}}(k)$. For $X\ge1$ and integer $L\ge0$ with $2^L\le X^{1/k}$,
$$\operatorname{TV}(\mathcal L_{\mathcal F_{k,\mathrm{odd}}(X)}(T^W\bmod2^L),\mathsf H_{2,L})
\le K_k(2^L/X^{1/k})^{1/(k+1)},\qquad K_k=\tfrac32(2^W+2k+2)D_k(1/(k+1)),\qquad K_2=21.$$
The same bound holds for all $L$-bit parity words starting at time $W$.

**4B and 4C. Post-barrier laws.** Use effective savings $\eta_0=\eta(4/3)>0$ and $\eta_1=\eta(1)>0$ of [23, Theorem 2], diminished if necessary to at most $1/16$. In 4B the ensemble is $d$th powers or $k$-full integers, either full or odd, with $\ell=d$ or $\ell=k$, respectively. In 4C take any $P\in\mathbb Z[n]$ of degree $\ell=d\ge2$ with leading coefficient $a_d>0$, and sample positive $P(n)$ for $1\le n\le (X/a_d)^{1/d}$. The admissible gains are
$$\delta_\ell^{\mathrm{Kummer}}=\min\left(\frac{2\eta_0}{\ell(1-2\eta_0)},\frac{1}{\ell(\ell(\ell-1)^2-1)}\right),\qquad
\delta_d^{\mathrm{poly}}=\frac{\eta_1}{d(1-\eta_1)}.$$
For every fixed $0<\delta$ below the applicable gain, if $2^L\le X^{1/\ell+\delta}$, the empirical law of $o_L$ has TV $O(X^{-c_1})$ from its dyadic model, for an effective $c_1>0$. The same holds for any fixed number of block counts, and for $(o_L,T^L\bmod2^r)$ if $2^r\le X^{c_2}$ for sufficiently small effective $c_2>0$. The endpoint is uniform and independent in the model up to the mass of cylinders of depth exceeding $L$. The polynomial model is $P_*\mu_2$, with that mass $O_P(2^{-L/[d(d-1)]})$. The power and full-integer models are the Haar-cylinder mixtures of Section 4. For $L\to\infty$ the interpolated path with values $(2o_i-i)/\sqrt L$ at $i/L$ converges in $C([0,1])$ to standard Brownian motion. At $L=\lfloor(1/\ell+\delta)\log_2 X\rfloor$ and any $\varepsilon>0$, the exceptional fraction for $T^L(x)\le x^{1-(1/\ell+\delta)\gamma_*+\varepsilon}$ is $O(X^{-c_4})$ with effective $c_4>0$. In the quadratic and powerful cases the qualitative post-barrier laws are already in [23].

**4D. Delayed words and ternary overwrite.** Fix $\alpha,\beta>0$, $L=\lfloor\alpha\log_2 X\rfloor$ and $r=\lfloor\beta\log_2 X\rfloor$. The delayed $r$-bit word has TV $O(X^{-c})$ from fair bits if
$$\alpha+\beta<\min\left(\frac1\ell+2\eta_0\alpha,\frac1\ell+\frac1{\ell(\ell(\ell-1)^2-1)}\right)\quad\text{in 4B},\qquad
\alpha+\beta<\frac1d+\eta_1\alpha\quad\text{in 4C}.$$
In particular there are fixed admissible $\alpha,\beta$ with $\alpha+\beta>1/\ell$. For $1\le m\le r/3$, the law of $T^{L+r}\bmod3^m$ is within $O(X^{-c'})$ of $\nu_{r,m}^{(3)}$, the $r$-step affine walk law from a uniform seed modulo $3^m$ with independent fair branch bits. The same estimate holds against its unique stationary limit. Thus $m=\lfloor c_3\log_2 X\rfloor$ is allowed for fixed $0<c_3<\beta/3$.

### Theorem 5. Pell transitions and cycle kernels

Write an odd powerful integer uniquely as $n=b^3a^2$ with $b$ odd squarefree and $a$ odd positive. A square target $U(n)=c^2$ requires even $v=v_2(3n+1)$ and $b\equiv1\bmod4$. In that case put $D=3b^3$ and let $X_1+Y_1\sqrt D$ be the fundamental positive norm-one unit. Odd $X_1$ gives zero transitions. Even $X_1$ gives infinitely many, from the odd powers of the unit, all with $v=2v_2(X_1)$. Even-$X_1$ families include $b=p$ with prime $p\equiv5\bmod12$, $b=p_1p_2$ for primes $p_1\equiv7$, $p_2\equiv11\bmod12$ with $(p_2/p_1)=1$, and $b=3p$ with prime $p\equiv7\bmod12$.

For fixed squarefree kernels and fixed valuations there are finitely many two-step powerful chains. Under $abc$, there are finitely many odd $k$-full-to-$k$-full Syracuse transitions for $k\ge3$, and $2^v\ll_\varepsilon n^{2\varepsilon}$ for powerful-to-powerful transitions. In every nontrivial odd powerful $U$-cycle of length $M$, more than $(2-\log_2(76/25))M>3959M/10000$ kernels are $3\bmod4$. Appendix A lists fifteen infinite powerful-to-powerful families with nonsquare targets, including seven with $v=1$ and the family $(b,d,v)=(13,5,3)$. The odd cubefull census through $10^{14}$ has zero nontrivial transitions.

## 3. Local laws and critical-strip terms

### 3.1. Counting, washout and echo

For each prime exponent $j$ divisible by $k$, put all of it in $a^k$. Otherwise if $j\equiv r\bmod k$, $1\le r<k$, put $k+r$ in the core and the remainder in $a^k$. This proves uniqueness. Each core splits as $b^{k+1}h$ with $b$ squarefree and coprime to $h$, and $h$ has prime exponents zero or between $k+2$ and $2k-1$. Bounding the $b$ count by $(B/h)^{1/(k+1)}$ shows that the core count through $B$ is $O_k(B^{1/(k+1)})$, with constant $\prod_p(1+\sum_{j=k+2}^{2k-1}p^{-j/(k+1)})$. Partial summation gives a tail $O_k(B^{-1/[k(k+1)]})$ for the sum of $m^{-1/k}$, and $\sum_{m\le X}\lfloor(X/m)^{1/k}\rfloor$ gives the claimed asymptotic. The same argument with $a$ restricted to units at finitely many primes replaces the floor by the corresponding progression count.

Stratifying by a fixed prime $p$ gives weights proportional to $1,p^{-j/k}$ for $j\ge k$, because the stratum at $j$ is a copy of the coprime ensemble with cutoff $X/p^j$. The uniform upper bound $O_k(p^{-j/k})$ on its relative size also gives convergence of the first moment at $p=2$. Summing the geometric series and its derivative proves the stated masses and mean. Modulo $3$, $U(x)\equiv 2^{-v_2(3x+1)}$. Conversely each positive odd unit $y\bmod3$ has an odd predecessor $(2^v y-1)/3$ by choosing $v>0$ with the required parity large enough.

The limiting odd law is a mixture over odd cores, with core mass proportional to $m^{-1/k}$ and conditional law $m A^k$ for Haar odd $A$. On $\mathbb Z_2^\times=\{\pm1\}(1+4\mathbb Z_2)$ the $k$th-power map is onto all units for odd $k$, and onto $1+2^{v_2(k)+2}\mathbb Z_2$ for even $k$. This follows from odd powering being an automorphism on each finite $2$-group and repeated squaring, using $v_2(u^2-1)=v_2(u-1)+1$ on $1+4\mathbb Z_2$. The image of Haar under a surjective compact-group homomorphism is Haar. On a cylinder of depth $W$, the $W$th iterate of $T_{a,q}$ acts in the free coordinate by an odd unit, so it sends the cylinder to Haar. For $k\equiv2\bmod4$, the depth-$3$ input distribution has a nonzero top shell by $E_k(\chi_{8,+})>0$. For each prime where the character is $-1$, writing $u=p^{-1/k}$, the core factor is $1-(u^{k+1}+u^{2k})/(1+u)>0$. The product converges absolutely. The same argument gives $E_k(\chi_{8,-})>0$. Under $T_{a,q}$ the sign of the time-two parity flips when an odd input is translated by $4$: the first two branch choices agree and their composite has odd numerator slope over denominator $4$. The four signs therefore form one of $\pm\chi_{8,+}$ or $\pm\chi_{8,-}$, whose means are nonzero. The output cannot become Haar earlier because Haar is invariant under $T_{a,q}$.

For the echo, a stratum with initial valuation $j>t$ has law $(2^{j-t})_*\lambda_k$ after $t$ steps, whereas for $j\le t$ its law is $\lambda_{k,t-j,L}$. Subtract Haar. Once $t\ge k+W-1$, all terms with $t-j<W$ occur with $j\ge k$, and the initial odd term has washed out. Factoring $2^{-t/k}$ gives exactly $\Delta_{k,L}$. At depth $1$, every as-yet unstripped even stratum contributes $-1/2$ to the signed odd bias. For odd $k$, the only nonzero odd-stratum term is the injection at $j=t$, contributing $p_{\mathrm{odd}}(k)z_k^t/2$. This gives the plateau, drop and amplitude. For $k=2$ the odd probabilities at ages $0,1,2$ are $1,w_3+w_7,(1+L_{8,+}/Z)/2$. Substituting these probabilities gives the signed bias at every $t$, including the negative biases at $2,3$. In the amplitude, the terms in brackets before taking the absolute value are $-z/[2(1-z)]+1/2-z^{-1}L_4/(2Z)+z^{-2}L_{8,+}/(2Z)$. Multiplication by $p$ and $z^2=1/2$ yield the stated $C_{2,1}$.

### 3.2. Powerful characters and drift inequalities

The local factor $1+y^2+y^3+\cdots=(1-y^6)/[(1-y^2)(1-y^3)]$, with $y=\chi(p)p^{-s}$, proves the quotient by absolute convergence. For a fixed odd squarefree $b$, counting odd $a$ in a prescribed class costs $O_L(1)$ through $(X/b^3)^{1/2}$. Truncation at $b\le X^{1/3}$ and the bound on $\sum_{b>X^{1/3}}b^{-3/2}$ give the $O_L(X^{1/3})$ error. Modulo $8$, every odd $a^2$ is $1$, and $\chi(b^3)=\chi(b)$. Summing over squarefree $b$ and dividing the products gives $L_\chi/Z$. Fourier inversion gives $w_r$.

The prefixes associated to the classes $1,3,5,7$ are $101,110,100,111$, respectively. Reading the two signs gives the claimed Walsh identities. The depths of the uniform cylinders after times $0,1,2$ are $3,2,1$. At time $0$ both $w_1,w_3$ exceed $1/8$ and both $w_5,w_7$ lie below it. At time $1$ only $w_1$ exceeds $1/4$. At time $2$ the parity bias is $L_{8,+}/(2Z)$.

At fixed $t$, survival is equivalent, up to bounded starting integers, to $3^{o_i}>2^i$ at every $1\le i\le t$, by the affine formula for each word. At depth $3$ only $110$ and $111$ survive. The injection $110v\mapsto111v$ preserves survival since every affected prefix gains one odd digit. The image misses the word starting $1110$ followed entirely by ones, whose preimage starting $1100$ fails at time $4$. The word starting $110$ followed by ones survives for every $t\ge3$. Counting continuation words gives the survival formula and strict bounds. On full powerful integers the limiting survival is multiplied by $p_{\mathrm{odd}}(2)$ because every even input descends at step one.

For $3x+1$, the conditional valuation is $1$ on $3,7$, exactly $2$ on $1$, and $3$ plus a geometric number of extra factors on $5$. That geometric variable has mean one and even probability $2/3$. Hence the probability of even valuation is $w_1+w_5/3$ and the mean is $1+w_1+3w_5$. For $3x-1$, the roles of $1,3,5,7$ at valuations $1,2,\ge3$ give $1+3w_3+w_7$. For fixed $k$ the passage from limiting residues to valuation means follows by truncation. On an odd core slice, the congruence on $a$ is in at most $2^{W-1}$ classes modulo $2^{s-W}$ at depth $s>W$, by the unit-group power map. On cores at most $X^\xi$ the floor errors summed over $s=O(\log X)$ are $O_k(X^{\xi/(k+1)}\log X)$, and the larger cores have power-saving relative mass times $O(\log X)$. Taking $0<\xi<1/k$ gives the required uniform integrability. The limiting logarithmic increment is $\log_2 3$ minus the limiting mean since $\log_2(3\pm1/x)\to\log_2 3$.

Write $R_\chi(k)=E_k(\chi)/E_k(\mathbf1)$ for real characters and even $k$. The factor for $\chi(p)=-1$ has numerator $1-(u/p+p^{-2})/(1+u)$ and denominator $1+(u/p-p^{-2})/(1-u)$, where $u=p^{-1/k}$. The numerator decreases and the denominator increases as $k$ increases, which bounds $R_\chi(k)$ from above using an earlier $k$ and a finite prime product. Odd $k$ has mean $2$. For the even indices use the following three cases.

1. For $k\equiv2\bmod4$ with $k\ge6$, the same depth-$3$ argument gives mean $2-R_{\chi_4}(k)-R_{\chi_{8,+}}(k)/2+R_{\chi_{8,-}}(k)/2$. Drop its positive last term and bound the negative terms at $k=4$.
2. For $k=4$, Haar within each odd core class mod $16$ gives conditional mean $v_2(3r-1)$ on $r\ne11$ and $5$ on $r=11$. Sum the excess above one over cores supported on primes at most $2000$, with weights from exponents $5,6,7$, and divide by the upper enclosure for $E_4(\mathbf1)$. Omitted excess terms are nonnegative.
3. For $4\mid k$ and $k\ge8$, cap the valuation at $3$. Its conditional mod-$8$ values on $1,3,5,7$ are $1,3,1,2$, so its mean is $7/4-3R_{\chi_4}(k)/4-R_{\chi_{8,+}}(k)/4+R_{\chi_{8,-}}(k)/4$. Drop the last term and use $k=8$ for the negative terms.

Here are rational comparison rules for all numerical inequalities in this argument. Enclose $n^{-u/v}$ between $h/10^{18}$ and $(h+1)/10^{18}$ by taking the integer $v$th root of $\lfloor10^{18v}/n^u\rfloor$. Sum the first $4000$ odd terms for the three $L$-values, bounding the remaining mean-zero periodic terms by two applications of Abel summation as in Section 3.3. For $Z$, the remaining sum is between $(8001)^{-1/2}$ and $(8000)^{-1/2}$ by integration and convexity. For the quartic Euler product, the sum of absolute local perturbations over $p>B=2000$ is bounded by $(1+B^{-1/4}+B^{-1/2})(8/30)4(B-30)^{-1/4}$ by covering the primes by the eight unit classes mod $30$ and integrating over preceding intervals of length $30$. If this bound is $h<1$, the omitted product lies in an $\ell^1$ ball of radius $h/(1-h)$ about $1$. Apply the same rule to the upper bound for the normalizer. These integer comparisons give $w_1+w_5/3>2/3$, $1+w_1+3w_5<2$, a minus mean below $1.581$ for $k=2$, and lower bounds $1.611,1.662,1.657$ in the three even cases, respectively. Finally $2^{31699}<3^{20000}<2^{31700}$ brackets $\log_2 3$. The verifier implements these enclosures with outward rational rounding.

For the odd-prime comparison, condition on $(n,6)=1$. The leading uniform base is Haar on units modulo the given prime power. For $k=2$ modulo $3$, squaring gives $1$, so the class $1$ has limiting probability $\frac12(1+L_{\{2,3\}}(3/2,\chi_3)/\zeta_{\{2,3\}}(3/2))>1/2$, where $\chi_3$ is the nonprincipal mod-$3$ character and the subscript deletes Euler factors at both primes. Its numerator is positive by grouping odd integers in successive residue periods. For $k=3$ modulo $9$, the base cube is uniform on $\{\pm1\}$. A cubic character $\psi$ has mean
$$
\frac{\prod_{p\ge5}(1+\psi(p)p^{-4/3}+\bar\psi(p)p^{-5/3})}
{\prod_{p\ge5}(1+p^{-4/3}+p^{-5/3})}.
$$
The numerator equals $L_{\{2,3\}}(4/3,\psi)$ times the absolutely convergent correction obtained by multiplying each local factor by $1-\psi(p)p^{-4/3}$. Each local factor is nonzero since $p^{-4/3}+p^{-5/3}<1$, so the cubic bias is nonzero. In contrast, cubing is a bijection on the dyadic odd units.

### 3.3. The hyperbola and the pole filtration

Fix an odd deep core $h$ with exponents zero or in $[k+2,2k-1]$ and write $Y=X/h$. For $\chi$ in Theorem 3, $\chi^{k+1}=\mathbf1$ and $\chi^k=\bar\chi$ on the odd units. Thus the inner sum runs over $a^kb^{k+1}\le Y$, with $a,b$ odd, $b$ squarefree and $(b,h)=1$, and weight $\bar\chi(a)$. The number of eligible $b\le B$ is
$$\frac4{\pi^2}\prod_{p\mid h}\frac p{p+1}\, B+O(2^{\omega(h)} B^{1/2}),$$
where $\omega(h)$ counts distinct primes. Expand squarefreeness by $\sum_{u^2\mid b}\mu(u)$, count odd integers coprime to $h$ by inclusion-exclusion, and bound the omitted $u^{-2}$ tail to obtain this estimate. Split at $a=A=Y^{1/(3k+2)}$. Below $A$ the sum of squarefree errors is
$$O_k\!\left(2^{\omega(h)}Y^{1/[2(k+1)]}A^{(k+2)/[2(k+1)]}\right)
=O_k\!\left(2^{\omega(h)}Y^{2/(3k+2)}\right).$$
Above $A$, fix $b\le Y^{1/(k+1)}A^{-k/(k+1)}$ and use the bounded partial sums of $\bar\chi$ on the $a$ interval. Extending the main partial Dirichlet series in $a$ to infinity has the same cost by Abel summation. Both errors are $O_\chi(Y^{1/(k+1)}A^{-k/(k+1)})=O_\chi(Y^{2/(3k+2)})$.

To sum over deep cores, write $h=c^{k+2}h_1$, with $c$ odd squarefree, $(c,h_1)=1$, and prime exponents of $h_1$ in $\{0,k+3,\ldots,2k-1\}$. Set $\beta=2/(3k+2)$ and $C=(X/h_1)^{1/(k+2)}$. Since $2^{\omega(c)}\le \sum_{d\mid c}1$, summing over pairs of divisors gives $\sum_{c\le C}2^{\omega(c)}\ll C\log(2C)$. Partial summation, using $\beta(k+2)<1$, yields
$$\sum_{c\le C}2^{\omega(c)}c^{-\beta(k+2)}
\ll_k C^{1-\beta(k+2)}\log(2C)
=C^{(k-2)/(3k+2)}\log(2C).$$
Multiplying by $(X/h_1)^\beta$ bounds the total for a fixed $h_1$ by $O_k(2^{\omega(h_1)}(X/h_1)^{1/(k+2)}\log(2X))$. The series $\sum_{h_1}2^{\omega(h_1)}h_1^{-1/(k+2)}$ converges by its Euler product, since every positive prime exponent is at least $k+3$. The same core decomposition without the divisor weight gives $O_k(B^{1/(k+2)})$ deep cores through $B$. Partial summation therefore bounds the discarded main-term tail $X^{1/(k+1)}\sum_{h>X} h^{-1/(k+1)}$ over deep cores by $O_k(X^{1/(k+2)})$. Multiplicativity gives the displayed coefficient, and the character moduli in the theorem are bounded in terms of $k$.

For positivity, list the real parts on the odd residues of $16$ using $\chi(-1)=\pm1$ and $\chi(3)=i^a$, $0\le a<4$. For each nonprincipal character either its first partial sums or the partial sums of those sums are nonnegative and start at $1$. One or two summations by parts against $(2j+1)^{-\sigma}$ then give strict positivity, since its first and second decreasing differences are positive. The boundary terms vanish even when the second partial sums grow linearly. For numerical bounds on an omitted periodic tail, let $S_j$ be the first partial sums within a period, $\bar S$ their mean and $D_j$ the partial sums of $S_j-\bar S$. The tail lies between $\bar S f(0)+\min D_j(f(0)-f(1))$ and $\bar S f(0)+\max D_j(f(0)-f(1))$ for the shifted weights $f(j)=(2j+2N+1)^{-\sigma}$ at a period boundary $N$.

Take $\chi_{16,-}(-1)=-1$, $\chi_{16,-}(3)=i$. Direct evaluation on the eight odd classes gives $(-1)^{b_3}=\operatorname{Re}\chi_{16,-}+\operatorname{Im}\chi_{16,-}$. For $k=3$ the corresponding combination $\operatorname{Re}C_{3,\chi}+\operatorname{Im}C_{3,\chi}$ is positive. For an explicit enclosure, truncate its Euler factor at $500$. The two components of the truncated coefficient are in $(0.514,0.515)$ and $(-0.134,-0.133)$ by the rational rule above, using Machin's identity for $\pi$ with alternating arctangent sums. The sum of omitted perturbations is at most $(8/30)4(500-30)^{-1/4}<1/4$. Thus their product differs from $1$ in complex $\ell^1$ by less than $1/3$, which changes the sum of the components by less than $(0.515+0.134)/3$. Consequently the $b_3$ marginal supplies the lower bound at $t=3$. For $t=1,2$ use $b_t$ with $\chi_4$ and $\chi_{8,+}$ respectively, whose coefficients are real positive by the Abel argument and their positive real Euler factors.

For the upper bound and collapse, work at any fixed dyadic depth. For odd $k$ the leading term is Haar on the odd units. For $k=3$, nonprincipal characters outside the annihilator of fourth powers have no $X^{1/4}$ term. Indeed the weighted count of odd squarefree $b$ coprime to $h$ is $O_{h,\chi}(\sqrt B)$ for nonprincipal $\chi^4$, by the same squarefree expansion and bounded sums on progressions, with constant $O_\chi(2^{\omega(h)})$. Here $\chi^3$ is nonprincipal because the dyadic character group has order a power of two. Splitting at $A=Y^{1/11}$ gives $O_\chi(2^{\omega(h)}Y^{2/11})$ by the two bounds above with zero main term. Summing over deep cores gives $O_\chi(X^{1/5}\log(2X))=o(X^{1/4})$. The principal character has the same hyperbola secondary term with the contribution of the pole at $1/3$ removed by partial summation of the principal $a$ count. Alternatively, the principal Fourier component is constant on odd units at every cutoff and maps to Haar after one step. The secondary nonconstant density therefore depends only on the input class mod $16$ and maps to a uniform signed measure after four steps. It has mass zero. This proves both TV assertions for each fixed depth.

For the general pole filtration, set $y=\chi(p)p^{-s}$. Multiplying $1+\sum_{a\ge k}y^a$ by $\prod_{j=k}^{2k-1}(1-y^j)$ leaves $1+O_k(y^{2k})$. Thus the Euler product of these corrections is analytic in $\Re s>1/(2k)$ and the only possible poles there on the positive real axis are those of $L_{\mathrm{odd}}(js,\chi^j)$, at $s=1/j$. Projection onto characters with $\chi^j=\mathbf1$ is averaging over the image of the $j$th power map. Its uniform cylinders have depth $1$ for odd $j$ and $v_2(j)+2$ for even $j$. The residue contribution therefore loses all nonconstant modes at that clock. The interval $[k,2k-1]$ contains the power of two $2^{\lceil\log_2 k\rceil}$ and no larger one. This also yields the secondary clock for $k=6$.

## 4. Finite-time mixing proofs

### 4.1. Hyperbola bound for full words

For each odd core $m\le B=X/2^{kL}$, periodically sample odd bases $a\bmod 2^{L+W}$. Haar odd bases map to Haar mod $2^L$ after the $W$ shifts. In each odd class the actual count differs from the common expected count based on the size of the slice by at most one, by balancing an initial interval. The total $\ell^1$ error in the slice is at most $2^{L+W}$; the half factor enters TV. The number of such cores is at most $D_k(1/(k+1))B^{1/(k+1)}$ by the decomposition in Section 3.1. The tail in relative mass is at most
$$\frac{X^{1/k}}{|\mathcal F_{k,\mathrm{odd}}(X)|}(k+1)D_k(1/(k+1))B^{-1/[k(k+1)]}.$$
This follows by partial summation and the bound $(X/m)^{1/k}$ on the number of bases for a core. The odd $k$th powers alone number at least $X^{1/k}/3$. Substitution yields 4A and the bijection gives its full-word form. The exponent $1/k$ is the support-size frontier: if $2^L/X^{1/k}\to\infty$, full-word TV tends to one since the word support has size $O_k(X^{1/k})$. Chan's $q\ll x^{4/13}$ [11] is a pointwise progression range, whereas the bound above sums the errors. The exact-landing comparison of [21] concerns an integer endpoint support constraint, with threshold $\theta_*=2/(4-\log_2 3)$ from $\theta\ge1-\gamma_*\theta$. Odd-count TV and delayed-word TV concern smaller state spaces.

### 4.2. Complete sums on odd powers

Use shell depth $j$, modulus $Q=2^j$, and odd frequency $\omega$. Put $s=d-1$, $v=v_2(d)$ and $w=v_2(s)$. For the sum $G_d(\omega,h;Q)$ over odd $a\bmod Q$ with phase $\omega a^d+ha$, split $a=u+2^{\lceil j/2\rceil}y$. The inner sum is zero unless $d\omega u^s+h\equiv0\bmod 2^{\lfloor j/2\rfloor}$, and equals $2^{\lfloor j/2\rfloor}$ on that congruence. Thus $h=0$ vanishes for $j\ge2v+2$.

For $j\ge6(v+w)+5$, fix a representative $\Omega$ for $\omega\bmod 2^{w+2}$ and write $\omega=\Omega \tau^s$ in $\mathbb Z_2^\times$, with $\tau\in1+4\mathbb Z_2$ if $s$ is even. Nonzero sums require $h=2^vh_0$ with odd $h_0$ and $-h_0/[(d/2^v)\Omega]$ in the $s$-power image. Denote its canonical root by $t_h$. For odd $s$ the critical points lie near $t_h\tau^{-1}$, and for even $s$ near $\pm t_h\tau^{-1}$. More precisely, the derivative congruence gives the lifts of these points modulo $2^{\lfloor j/2\rfloor-v-w}$. This follows by factoring the odd part of the powering map and using $v_2(a^s-b^s)=w+v_2(a-b)$ on each common mod-$4$ class. In the odd case that equality holds on all odd inputs with $w=0$.

Write $e_0=\lfloor j/2\rfloor-v-w$. Expanding at each critical point $a_*$ with increment $2^{e_0}z$ eliminates the linear term and all terms of degree at least three, since $3e_0\ge j$. The sum of the quadratic phases over the bounded lift set depends only on $\tau,t_h$ modulo a power of two bounded in terms of $d$, because the denominator divides $2^{2(v+w)+1}$. The common factor is $e((1-d)\Omega(\pm t_h)^d\tau^{-1}/Q)$ with the sign used only for even $s$. Each prefactor is $O_d(Q^{1/2})$. For even $s$ use the norm inequality to separate the at most two branches before taking fourth powers, so each branch has the same sign in all four slots.

On a fixed class of $\tau^{-1}\bmod 2^{B_d}$, take the fourth moment and extend to the full class by positivity, choosing $B_d$ large enough for constant prefactors. The map from $\tau$ to $\omega$ on residues has bounded multiplicity, by the unit-group description. Orthogonality forces
$$t_{h_1}^d+t_{h_2}^d-t_{h_3}^d-t_{h_4}^d\equiv0\bmod 2^{j-B_d-w}.$$
To lift this congruence, set $\xi_i=[(d/2^v)\Omega]^{d/s}t_{h_i}^d$ formally, so $\xi_i^s=(-h_{0,i})^d$. The product
$$\mathscr N_s=\prod_{\zeta_2,\zeta_3,\zeta_4\in\mu_s}
(\xi_1+\zeta_2\xi_2-\zeta_3\xi_3-\zeta_4\xi_4)$$
is invariant under each multiplication of a variable by an $s$th root of unity, including the first because $\zeta^{s^3}=1$. Its coefficients are rational algebraic integers by Galois invariance. It gives an integer polynomial in the $h_{0,i}$ of degree $D_d=d(d-1)^2$. In a $2$-adic extension all the factors are integral and the all-one factor inherits the displayed divisibility, with the common scaling a unit. For $|h_i|\le R$, its absolute value is at most $4^{s^3}R^{D_d}$. If that bound is below $2^{j-B_d-w}$, the norm vanishes in $\mathbb Z$.

Here is the energy count for these zeros. Over $K_{2s}=\mathbb Q(\mu_{2s},\{p^{1/s}:p\mid2s\})$ the good primes $p\nmid2s$ are unramified, by the discriminants of the cyclotomic and radical extensions. At a prime above $p$ its valuation of $p$ is one. Distinct products of good primes with exponents in $[0,s-1]$ therefore have distinct classes modulo $s$th powers. Kummer theory gives independent Galois characters for their radicals, hence linear independence by character orthogonality, extending the radical independence used in [9]. Factor each $|h_{0,i}|=u_i b_i y_i^s$ with good $s$-free part $u_i$ and one of finitely many bad parts $b_i$, supported on primes dividing $2s$ with exponents below $s$. Independence forces the good parts to occur in pairs or all four together. In a pair, the equality of absolute values forces equal magnitudes, giving $O_d(R^2)$ choices. For a common good part $u$ and $s\ge3$, choose three $y_i$ and the last is determined up to a bounded number of choices, giving $\sum_{u\le R}O_d((R/u)^{3/s})=O_d(R\log(2R))$. For $s=2$, group also by the complete squarefree kernel, which is permitted by independence of squarefree radicals over $\mathbb Q$ and the fact that the signed factors here are real or purely imaginary. For a common kernel the equation is a signed sum of four cubes. Fix two cubes. A nonzero right-hand side gives $O_\epsilon(R^\epsilon)$ choices of the last pair by factoring its sum or difference and solving the remaining quadratic. A zero right-hand side forces both pairs equal in magnitude. Summing the $O_\epsilon((R/u)^{1+\epsilon})$ common-kernel bound gives $O_\epsilon(R^{2+\epsilon})$ overall. For $s=1$, differences and sums reduce a signed equality of four squares to $ab=\pm cd$ on bounded integers, with $O_\epsilon(R^{2+\epsilon})$ solutions by divisors and $O(R^2)$ zero cases. These arguments include sign choices from negative dual frequencies.

### 4.3. Centered Fourier estimates and the polynomial regular set

Write $N\asymp X^{1/d}$ for the number of available indices. Smooth the full index interval by convolving the indicator trimmed by $\Delta N/2$ at both ends with a nonnegative smooth mass-one bump supported in $[-\Delta N/2,\Delta N/2]$. The change in normalized counting law is $O(\Delta+1/N)$, and the rescaled weight has Fourier transform $\ll_J(1+\Delta |z|)^{-J}$ by integration by parts, for any fixed $J$. On each residue class mod $Q$, Poisson summation gives the normalized character expectation as a sum of $Q^{-1}G(\omega,h;Q)$ times bounded weights decaying as $(1+\Delta N|h|/Q)^{-J}$. More precisely the common factor is $N$ divided by the sample weight, which is bounded. The $h=0$ term is the corresponding Haar pushforward, up to arbitrarily small errors in the weight normalization. For Haar odd bases use density $1/2$. For the regular restriction below normalize by the unrestricted sample weight and compare subprobabilities, so the same assertion applies to their restricted masses. Cut at $R=QX^\xi/(\Delta N)$ with fixed small $\xi>0$; if $R<1$ there are no retained nonzero frequencies. The omitted terms are $O_A(X^{-A})$ at any fixed polynomial range of $Q$ by choosing $J$ sufficiently large.

For odd powers, Section 4.2 and fourth power expansion on each fixed class show that the centered shell $\ell^4$ norm is $O_{d,\xi}(Q^{1/4}(\Delta N)^{-1/2}X^{2\xi})$ under $4^{s^3}R^{D_d}<2^{j-B_d-w}$: the coefficients are $O_d(Q^{-1/2})$, so the fourth power sum is $O_d(Q^{-1}R^{2+\epsilon})$ by the energy bound. A bounded shell has arbitrarily small centered error directly by Poisson. For the finitely many $j$ below the stationary-phase threshold use this last argument.

For a degree-$m$ nonconstant integer polynomial $Q_0$ with leading valuation $a$, and $s_0\ge a+1$, put $t_0=1+\lfloor(s_0-a-1)/\binom{m+1}{2}\rfloor$. If there were $m+1$ zeros modulo $2^{s_0}$ in distinct classes mod $2^{t_0}$, their Vandermonde determinant would have valuation at most $\binom{m+1}{2}(t_0-1)$. Replacing the final column by evaluations of $Q_0$ multiplies it by the leading coefficient. The replaced column is divisible by $2^{s_0}$, a contradiction. Thus the root mass is at most $m2^{-t_0}$.

For arbitrary $P$ restrict to $v_2(P''(n))<s_0$, with $s_0=\lfloor\kappa\log_2 X\rfloor$ and $\kappa>0$ small. The preceding root bound controls the singular mass in Haar measure. On the interval, the same mass bound holds with $O(2^{s_0}/N)$ additional error by balancing residue counts. For a nonzero constant $P''$ the singular set is eventually empty. If $j\ge2s_0+2$, split the complete sum at $\lceil j/2\rceil$. Only critical representatives with $\omega P'(u)+h\equiv0\bmod2^{\lfloor j/2\rfloor}$ remain. In any class mod $2^{s_0+1}$ where $v_2(P'')=b<s_0$, the difference of two derivative values has valuation $v_2(u-u')+b$ by Taylor expansion, since higher terms have valuation at least $2v_2(u-u')$. Thus solutions within the class agree modulo $2^{\max(s_0+1,\, \lfloor j/2 \rfloor - b)}$, giving at most $2^{\lceil j/2 \rceil - \max(s_0+1,\, \lfloor j/2 \rfloor - b)} \le 2^{b + (j \bmod 2)} \le 2^{s_0}$ lifts to the splitting modulus. Multiplying by the number of classes and the inner sum gives
$$|G_{P,\mathrm{reg}}(\omega,h;2^j)|\le 2^{2s_0+1}2^{\lfloor j/2\rfloor}.$$
Completion then yields centered $\ell^\infty$ bound $O(2^{2s_0} Q^{1/2}X^\xi/(\Delta N))$ on these shells. On lower shells use modulus $2^{\max(j,s_0)}$ to encode the restriction. Direct smoothing gives arbitrarily small errors there if $2^{2s_0+2}\ll \Delta N X^{-\xi}$.

### 4.4. Mixing, limiting paths, and the delayed block

Pair the centered odd-power estimate against the $\ell^{4/3}$ shell estimate of [23, Theorem 2], giving $O(Q^{1/2-\eta_0}\Delta^{-1/2}X^{-1/(2d)+2\xi})$. In the polynomial case the $\ell^1$ Wiener estimate gives $O(2^{2s_0}Q^{1-\eta_1} X^{-1/d+\xi}/\Delta)$. The norm lift for powers requires the additional strict exponent gap $L+r<(1/d+1/[d(D_d-1)])\log_2 X$ with fixed slack once $\Delta=X^{-\tau}$ and $X^\xi$ are included. The two pairing inequalities give the other strict gaps in Theorem 4. Choose $\tau,\xi,\kappa>0$ small enough to absorb all these losses and then fix $c_2>0$ smaller than the remaining gap, including the Fourier cost below. All exponents and constants obtained this way are effective from the inputs of [23].

For endpoint frequencies, shell $j=L+i$ with $1\le i\le r$, Hölder on its support and the odd-frequency operator at a contracting exponent $p_0\ge4/3$ give the bounds $O(2^{(L+i)/4-\eta_0L})$ and $O(2^{(L+i)/2-\eta_1L})$ in the corresponding dual norms. Here the $\eta$ values may be taken from a single $p_0>10/7$, passing down by Hölder as in [23]. This loses at most $2^{\eta r}$ versus the corresponding shell estimate with the same saving $\eta$. Products of a fixed number of block-count characters use the same operator bound with a bounded number of phase switches. Fourier inversion for a fixed number of counts uses cyclic moduli at most $L+1$ for each count, and at most $2^r$ endpoint frequencies. Its polynomial-in-$L$ and exponential-in-$r$ factors are absorbed by decreasing $c_2$ and the saving exponent. For the reference numerical comparison, the conditional $C_{\mathrm{coal}}=12$ certificate in [23] uses $p_0=44/23$, length $2^{19}$, cutoff $2^{104}$ and window $1100$ with normalized bound $3/4$. Both savings can then be set to $1/1310720$, since $(4/3)^5>4$. The cap in 4B first binds at $d=88$ and 4C first exceeds 4B at $d=111$ for these choices. Up to $d=87$ their ratio is $1310719/655359$.

For full powers, split the base as $2^e u$ with odd $u$. Slice $e$ has reference weight $2^{-e-1}$, and its model is $2^{de}$ times the odd power Haar model. It has deterministic leading zeros, followed by the odd-power cylinder prefix. For full $k$-full integers write $x=2^j m u^k$ with odd core $m$ and odd base $u$; $j=0$ or $j\ge k$. The model weights are proportional to $2^{-j/k}m^{-1/k}$, and the same description applies with $j$ leading zeros. Dropping slices with $2^{de}>X^\sigma$ or $2^jm>X^\sigma$ costs a power of $X$ by the geometric and core tails. On the remaining slices the base cutoff is at least a constant times $X^{(1-\sigma)/d}$ or $X^{(1-\sigma)/k}$. The initial zeros shift $L$ down and odd factors permute shells. Choose $\sigma$ smaller than all strict exponent margins, with $\sigma\ll\alpha$ when proving 4D, so the same estimates apply uniformly. Slice weights differ from their limits by a power-saving in aggregate: floor errors in the retained slices are $O_k(X^\sigma(1+\log X))$ versus a count of order $X^{1/k}$. If the horizon is smaller than the initial zero prefix, its odd count is deterministic and any remaining endpoint digits are compared by completion at depth at most $r+O(\sigma\log X)$. Equivalently, apply the centered estimates to the shifted test function at effective initial clock zero, with some output digits deterministic. This depth is below the base counting scale after decreasing $\sigma,c_2$. Odd-only variants retain the applicable single valuation stratum.

For $P_*\mu_2$, split input cylinders at depth $b+1$ when $v_2(P'(n))=b$. After factoring $2^{2b+1}$ in the cylinder expansion the linear coefficient is odd and all higher coefficients even, so the difference quotient is odd. This polynomial permutes residues at every depth, giving a Haar cylinder of depth $J=2b+1$ on output. Roots of $P'$ have Haar measure zero by the root bound, and applying that bound to $P'$ gives $\mathbb P(J>L)\ll_P2^{-L/[d(d-1)]}$. The power and full-integer models likewise have exponential prefix tails by the stratification above. Conditional on each cylinder with $J\le L$, independence and endpoint uniformity follow from odd slopes.

For the path limit, couple the reference parity process with independent fair bits by replacing its first $J$ bits. The uniform path difference is at most $2J/\sqrt L$ and the fair walk converges by the functional central limit theorem [14]. Fixed-block comparison transfers its finite-dimensional distributions. For any mesh interval of length $h$ steps the fourth moment of the centered count increment is $O(h^2+\mathbb E J^4)=O(h^2)$ for $h\ge1$. Its empirical error is $O(h^4X^{-c})$, still $O(h^2)$ for $h\le L=O(\log X)$. After normalization this gives the $O(|t-t'|^2)$ fourth-moment bound for interpolated paths by splitting off at most two partial steps and using slopes at most $\sqrt L$ for differences within a step. Billingsley's tightness criterion [14] applies. The same coupling with the binomial Chernoff bound gives a power-saving exception for $o_L>(1/2+\zeta)L$ at a logarithmic horizon and fixed $\zeta>0$. On any word $0\le T^L(x)-3^{o_L}x/2^L\le3^{o_L}$. Exclude $x<X^{1-\lambda}$ with small fixed $\lambda>0$, at cost $O(X^{-\lambda/\ell})$ by counting, and choose $\lambda$ such that $2^L/x$ saves a power. Choosing $\zeta$ small relative to the stated $\varepsilon$ gives the descent exponent.

For 4D, decompose any test $\|F\|_\infty\le1$ on the delayed endpoint mod $2^r$ into its mean and dyadic shells $F_i$ of depth $i$, so $\sum_i\|F_i\|_2^2\le1$. The shell of $F_i\circ T^L$ is $j=L+i$. Apply [23] at phase zero and exponent $p_0$ to the input shell and then Hölder on the output shell. The resulting $\ell^p$ bound for $p=4/3$ or $1$ is $O(2^{(L+i)(1/p-1/2)-\eta L}\|F_i\|_2)$, since the input $\ell^{p_0}$ bound is $2^{i(1/p_0-1/2)}\|F_i\|_2$. Pairing with the two completion estimates and summing by Cauchy–Schwarz gives, up to the smoothing and truncation errors,
$$O\!\left(\frac{2^{(L+r)/2-\eta_0L} X^{-1/(2\ell)+2\xi}}{\Delta^{1/2}}\right)
\quad\text{or}\quad
O\!\left(\frac{2^{2s_0}2^{L+r-\eta_1L}X^{-1/d+\xi}}{\Delta}\right).$$
For a non-Haar reference measure the extra error is its prefix tail beyond $L$. These bounds give the stated strict inequalities with fixed slack and no factor $2^r$ from inversion. Taking the supremum over tests gives TV, and the word bijection transfers it to the full delayed block.

For a word $w$ of length $r$ let $C(w)=\sum_{j=0}^{r-1}b_j2^j3^{\sum_{i>j}b_i}$, with the bits now indexed within the block. The affine map has numerator $3^{|w|_1}T^L(x)+C(w)$ and denominator $2^r$. Couple the empirical block and a uniform word with discrepancy probability equal to their TV. On matching words with $|w|_1\ge m$, the two endpoints coincide mod $3^m$ for every pair of seeds. Thus TV against $\nu_{r,m}^{(3)}$ is at most block TV plus $\mathbb P(\operatorname{Bin}(r,1/2)<m)$. This last term saves a power for $m\le r/3$. On the finite state space the affine chain has a stationary law. The same coupling from any two seeds, including one stationary seed, proves uniqueness and gives the same binomial error to stationarity.

## 5. Powerful transitions

For a square target, $X^2-3b^3a^2=1$ with $X=2^{v/2}c$ after reducing $2^v c^2\equiv1\bmod3$ to see that $v$ is even. Then $3b^3a^2+1\equiv0\bmod4$ requires $b\equiv1\bmod4$. In this case $D=3b^3$ is nonsquare. Positive solutions form the positive powers of the fundamental norm-one solution, by division by that unit until the first positive solution would be passed. If $X_1$ is odd then $Y_1$ is even and all powers share that parity. If $X_1$ is even then $Y_1$ is odd, and odd powers are exactly the units with odd second coordinate. For an odd power, the term linear in $X_1$ in its binomial expansion has odd multiplier; all the other terms in its first coordinate contain $X_1^3$. Thus its first coordinate has valuation $v_2(X_1)$, which is one for $b\equiv1\bmod8$ and at least two for $b\equiv5\bmod8$, by reducing the norm equation modulo $8$ and then modulo $16$.

For the three even-unit families, suppose instead that $X_1$ is odd. Factoring $(X_1-1)/2$ and $(X_1+1)/2$ gives coprime $D_1,D_2$ with $D_1D_2=D$ and $D_2z^2-D_1y^2=1$. Each prime power of $D$ is assigned whole to one factor, by coprimality and the identity $(X_1^2-1)/4=D(Y_1/2)^2$. The case $(D_1,D_2)=(D,1)$ contradicts minimality. For the remaining cases $D\equiv3\bmod4$ and reduction mod $4$ forces $D_1\equiv3$, $D_2\equiv1\bmod4$. For $D=3p^3$ the only remaining case is $(3,p^3)$ and fails mod $3$ when $p\equiv5\bmod12$. For $D=3p_1^3p_2^3$, the only remaining $D_2$ are $3p_1^3$, $3p_2^3$ and $p_1^3p_2^3$. For the first, reduce mod $p_1$: $(-p_2/p_1)=-1$ by the Legendre hypothesis. The second fails mod $3$ since $p_1\equiv1\bmod3$. The third fails mod $3$ since $p_1p_2\equiv2\bmod3$. For $D=81p^3$ only $(p^3,81)$ remains and fails mod $3$. Dirichlet's theorem gives infinitely many choices in each family, taking a fixed $p_1$ and a nonzero square class mod $p_1$ for the semiprimes.

For two steps with fixed kernels and valuations, write the equations $2^{v_1}b_2^3a_2^2-3b_1^3a_1^2=1$ and $2^{v_2}b_3^3a_3^2-3b_2^3a_2^2=1$. Their projective closure is a smooth intersection of two quadrics: the pencil has four distinct degeneracy points, since the four coordinate coefficient pairs are pairwise nonproportional (the middle-coordinate ratio is negative and the homogenizing-coordinate ratio is positive). Equivalently, a vanishing linear combination of gradients forces at most one coordinate nonzero, incompatible with the equations. Adjunction gives genus one, and Siegel's theorem gives finiteness of its affine integral points. For $abc$, the coprime triple is $(3n,1,2^vU(n))$ and its radical is at most $6(nU(n))^{1/k}$. Thus $(3n+1)^{1/(1+\varepsilon)}\ll_\varepsilon (n(3n+1)2^{-v})^{1/k}$. This is impossible for large $n$ when $k\ge3$ and $\varepsilon$ is sufficiently small. At $k=2$ rearrangement gives $2^v\ll_\varepsilon n^{2\varepsilon}$.

A nontrivial odd powerful cycle excludes multiples of $3$ and excludes $1$, so its minimum is at least $25$. If $B$ kernels are $3\bmod4$, summing valuations gives $2M-B\le\sum_i v_2(3x_i+1)=\sum_i\log_2(3+1/x_i)<M\log_2(76/25)$, where equality in the last comparison would force all entries to be $25$, which is not fixed. The exact lower bound follows from $76^{10000}<25^{10000}2^{16041}$.

For nonsquare targets put $A=2^v d^3$, $B=3b^3$, and solve $Ac^2-Ba^2=1$ in positive odd $a,c$. Equivalently, $Ac+a\sqrt{AB}$ has norm $A$. Multiplying it by any positive norm-one unit $u+w\sqrt{AB}$ with $u$ odd and $w$ even produces $a'=ua+Awc$ and $c'=uc+Bwa$, preserving positivity, oddness and the equation, with strict growth. Squaring the fundamental unit when its second coordinate is odd gives the required parity. The table identifies a seed for each family via a positive norm $A$ or negative norm $-B$ continued fraction convergent for $\sqrt{AB}$. A positive norm seed is $(a,c)=(Y,X/A)$ and a negative norm seed is $(X/B,Y)$. The verifier checks both the seed and the resulting successor by integer iteration. The census is over the decomposition of Section 3.1 and includes the fixed point $1$ separately.

## 6. Finite certificates and figures

Finite checks verify concrete instances and parameter gates and do not replace the general symbolic proofs. The cubic norm check finds six nonpaired multisets through $R=150$, including $(1,36,64,81)$ and $(1,81,100,144)$. The cubefull census is bounded, and the arithmetic in the conditional contraction comparison uses the stated certificate parameters. The delayed ternary simulations lie well beyond the cardinality scale of the samples and are finite comparisons rather than instances of the narrow proved asymptotic window.

<!-- m130-tables:start -->

| Certificate | Exact replay |
| --- | --- |
| Mod-$2$ rebound at $k=2$ | 18667/5575 (observed ratio) |
| Ternary inversion, powerful inputs | Lower enclosure 0.6884 |
| Cubic and quartic stationary phase | 14336, 14336 cases |
| Quartic norms and phases | 1792 |
| Infinite nonsquare target families | 15 |
| Nontrivial odd cubefull transitions | 0 among 59,417 inputs |

<!-- m130-tables:end -->

![Full-ensemble echo and the first minus-map valuation](supplement/figures/fig1_kfull_washout_echo_supercritical.png)

Figure 1. Finite mod-$2$ TV, limiting odd-$k$ plateaus, and the quartic echo enclosure. The finite $k=2$ echo rebounds by $3.35$ times. The minus-map panel reports the mean for $k=2,3$ and certified lower bounds for $k=4,6,8$.

![Post-barrier odd counts and delayed ternary endpoints](supplement/figures/fig2_post_barrier_polynomials_3adic.png)

Figure 2. Odd-count TV versus the indicated dyadic cylinder models. The dashed barrier is for the 10,000-base samples. Delayed endpoint TV against the exact uniform-seed affine walk is below $0.04$ for odd squares and reaches $0.05103$ for the cubic sample, compared with roughly $0.46$ to $0.51$ against uniform residues. The models for the $k$-full census use the sample's observed prefix weights.

![Horizon crossover and Pell certificates](supplement/figures/fig3_horizon_crossover_and_pell.png)

Figure 3. The gain comparison uses the conditional $C_{\mathrm{coal}}=12$ certificate of [23]. Pell family counts refer to certified infinite families, and the cubefull count is a finite census of nontrivial hits.

## Appendix A. Exact census and transition tables

<!-- m130-appendix:start -->

### Odd counts at every reported horizon

| Ensemble | $N$ | $L$ | Odd-count TV | Joint TV mod 8 | Distinct pairs |
| --- | --- | --- | --- | --- | --- |
| $n^3+n+1$ | 5000 | 10 | 0.0011 | 0.0250 | 5000 |
| $n^3+n+1$ | 5000 | 11 | 0.0049 | 0.0370 | 5000 |
| $n^3+n+1$ | 5000 | 12 | 0.0058 | 0.0385 | 5000 |
| $n^3+n+1$ | 5000 | 13 | 0.0095 | 0.0443 | 5000 |
| $n^3+n+1$ | 5000 | 14 | 0.0191 | 0.0508 | 5000 |
| $n^3+n+1$ | 5000 | 15 | 0.0116 | 0.0532 | 5000 |
| $n^3+n+1$ | 5000 | 16 | 0.0144 | 0.0534 | 5000 |
| $n^3+n+1$ | 5000 | 17 | 0.0195 | 0.0564 | 5000 |
| $n^3+n+1$ | 5000 | 18 | 0.0241 | 0.0536 | 5000 |
| $n^3+n+1$ | 5000 | 19 | 0.0193 | 0.0512 | 5000 |
| $n^3+n+1$ | 5000 | 20 | 0.0183 | 0.0516 | 5000 |
| Odd $4$-full | 18979 | 10 | 0.0032 | 0.0112 | 18979 |
| Odd $4$-full | 18979 | 11 | 0.0041 | 0.0171 | 18979 |
| Odd $4$-full | 18979 | 12 | 0.0037 | 0.0189 | 18979 |
| Odd $4$-full | 18979 | 13 | 0.0055 | 0.0201 | 18979 |
| Odd $4$-full | 18979 | 14 | 0.0054 | 0.0187 | 18979 |
| Odd $4$-full | 18979 | 15 | 0.0048 | 0.0211 | 18979 |
| Odd $4$-full | 18979 | 16 | 0.0054 | 0.0233 | 18979 |
| Odd $4$-full | 18979 | 17 | 0.0038 | 0.0252 | 18979 |
| Odd $4$-full | 18979 | 18 | 0.0063 | 0.0270 | 18979 |
| Odd $4$-full | 18979 | 19 | 0.0076 | 0.0253 | 18979 |
| Odd $4$-full | 18979 | 20 | 0.0089 | 0.0234 | 18979 |
| Odd $4$th powers | 5000 | 10 | 0.0005 | 0.0051 | 5000 |
| Odd $4$th powers | 5000 | 11 | 0.0004 | 0.0056 | 5000 |
| Odd $4$th powers | 5000 | 12 | 0.0014 | 0.0135 | 5000 |
| Odd $4$th powers | 5000 | 13 | 0.0017 | 0.0180 | 5000 |
| Odd $4$th powers | 5000 | 14 | 0.0020 | 0.0268 | 5000 |
| Odd $4$th powers | 5000 | 15 | 0.0031 | 0.0388 | 5000 |
| Odd $4$th powers | 5000 | 16 | 0.0037 | 0.0408 | 5000 |
| Odd $4$th powers | 5000 | 17 | 0.0108 | 0.0393 | 5000 |
| Odd $4$th powers | 5000 | 18 | 0.0141 | 0.0430 | 5000 |
| Odd $4$th powers | 5000 | 19 | 0.0061 | 0.0434 | 5000 |
| Odd $4$th powers | 5000 | 20 | 0.0097 | 0.0445 | 5000 |
| Odd cubefull | 12432 | 10 | 0.0061 | 0.0199 | 12432 |
| Odd cubefull | 12432 | 11 | 0.0065 | 0.0246 | 12432 |
| Odd cubefull | 12432 | 12 | 0.0100 | 0.0303 | 12432 |
| Odd cubefull | 12432 | 13 | 0.0105 | 0.0296 | 12432 |
| Odd cubefull | 12432 | 14 | 0.0094 | 0.0328 | 12432 |
| Odd cubefull | 12432 | 15 | 0.0135 | 0.0395 | 12432 |
| Odd cubefull | 12432 | 16 | 0.0107 | 0.0332 | 12432 |
| Odd cubefull | 12432 | 17 | 0.0089 | 0.0386 | 12432 |
| Odd cubefull | 12432 | 18 | 0.0128 | 0.0371 | 12432 |
| Odd cubefull | 12432 | 19 | 0.0119 | 0.0341 | 12432 |
| Odd cubefull | 12432 | 20 | 0.0143 | 0.0354 | 12432 |
| Odd cubes | 5000 | 10 | 0.0015 | 0.0130 | 5000 |
| Odd cubes | 5000 | 11 | 0.0017 | 0.0294 | 5000 |
| Odd cubes | 5000 | 12 | 0.0031 | 0.0342 | 5000 |
| Odd cubes | 5000 | 13 | 0.0063 | 0.0455 | 5000 |
| Odd cubes | 5000 | 14 | 0.0081 | 0.0450 | 5000 |
| Odd cubes | 5000 | 15 | 0.0086 | 0.0549 | 5000 |
| Odd cubes | 5000 | 16 | 0.0114 | 0.0564 | 5000 |
| Odd cubes | 5000 | 17 | 0.0205 | 0.0583 | 5000 |
| Odd cubes | 5000 | 18 | 0.0123 | 0.0510 | 5000 |
| Odd cubes | 5000 | 19 | 0.0240 | 0.0545 | 5000 |
| Odd cubes | 5000 | 20 | 0.0222 | 0.0485 | 5000 |
| $n^4+2n^2+n$ | 5000 | 10 | 0.0025 | 0.0177 | 5000 |
| $n^4+2n^2+n$ | 5000 | 11 | 0.0023 | 0.0299 | 5000 |
| $n^4+2n^2+n$ | 5000 | 12 | 0.0038 | 0.0364 | 5000 |
| $n^4+2n^2+n$ | 5000 | 13 | 0.0042 | 0.0544 | 5000 |
| $n^4+2n^2+n$ | 5000 | 14 | 0.0087 | 0.0475 | 5000 |
| $n^4+2n^2+n$ | 5000 | 15 | 0.0116 | 0.0523 | 5000 |
| $n^4+2n^2+n$ | 5000 | 16 | 0.0245 | 0.0489 | 5000 |
| $n^4+2n^2+n$ | 5000 | 17 | 0.0123 | 0.0524 | 5000 |
| $n^4+2n^2+n$ | 5000 | 18 | 0.0158 | 0.0495 | 5000 |
| $n^4+2n^2+n$ | 5000 | 19 | 0.0151 | 0.0526 | 5000 |
| $n^4+2n^2+n$ | 5000 | 20 | 0.0212 | 0.0543 | 5000 |

### Ternary endpoints

| Ensemble | $L$ | $r$ | Modulus | Overwrites | Model TV | Uniform TV |
| --- | --- | --- | --- | --- | --- | --- |
| $n^3+n+1$ | 10 | 10 | 9 | 4944 | 0.01251 | 0.45755 |
| $n^3+n+1$ | 10 | 10 | 27 | 4724 | 0.02965 | 0.48902 |
| $n^3+n+1$ | 10 | 10 | 81 | 4103 | 0.04682 | 0.50846 |
| $n^3+n+1$ | 12 | 8 | 9 | 4810 | 0.01349 | 0.45755 |
| $n^3+n+1$ | 12 | 8 | 27 | 4248 | 0.03251 | 0.48902 |
| $n^3+n+1$ | 12 | 8 | 81 | 3149 | 0.05103 | 0.50846 |
| Odd squares | 10 | 10 | 9 | 4948 | 0.01125 | 0.45695 |
| Odd squares | 10 | 10 | 27 | 4724 | 0.01750 | 0.48966 |
| Odd squares | 10 | 10 | 81 | 4163 | 0.03329 | 0.50355 |
| Odd squares | 12 | 8 | 9 | 4823 | 0.01223 | 0.45695 |
| Odd squares | 12 | 8 | 27 | 4267 | 0.02145 | 0.48966 |
| Odd squares | 12 | 8 | 81 | 3183 | 0.03717 | 0.50355 |

### Conditional gains by degree

| Degree | Kummer gain | Polynomial gain |
| --- | --- | --- |
| 2 | 1/1310718 | 1/2621438 |
| 3 | 1/1966077 | 1/3932157 |
| 4 | 1/2621436 | 1/5242876 |
| 5 | 1/3276795 | 1/6553595 |
| 10 | 1/6553590 | 1/13107190 |
| 20 | 1/13107180 | 1/26214380 |
| 50 | 1/32767950 | 1/65535950 |
| 70 | 1/45875130 | 1/91750330 |
| 87 | 1/57016233 | 1/114032553 |
| 88 | 1/58614248 | 1/115343272 |
| 100 | 1/98009900 | 1/131071900 |
| 110 | 1/143759990 | 1/144179090 |
| 111 | 1/149083989 | 1/145489809 |
| 130 | 1/281232770 | 1/170393470 |
| 160 | 1/647193440 | 1/209715040 |
| 200 | 1/1584039800 | 1/262143800 |

### Pell parity through kernel 250

| Squarefree kernel | $v_2(X_1)$ |
| --- | --- |
| 1 | 1 |
| 3 | square discriminant |
| 5 | 2 |
| 7 | 0 |
| 11 | 0 |
| 13 | 0 |
| 15 | 0 |
| 17 | 1 |
| 19 | 0 |
| 21 | 3 |
| 23 | 0 |
| 29 | 2 |
| 31 | 0 |
| 33 | 1 |
| 35 | 0 |
| 37 | 0 |
| 39 | 0 |
| 41 | 1 |
| 43 | 0 |
| 47 | 0 |
| 51 | 0 |
| 53 | 2 |
| 55 | 0 |
| 57 | 1 |
| 59 | 0 |
| 61 | 0 |
| 65 | 1 |
| 67 | 0 |
| 69 | 0 |
| 71 | 0 |
| 73 | 1 |
| 77 | 2 |
| 79 | 0 |
| 83 | 0 |
| 85 | 4 |
| 87 | 0 |
| 89 | 1 |
| 91 | 0 |
| 93 | 4 |
| 95 | 0 |
| 97 | 1 |
| 101 | 2 |
| 103 | 0 |
| 105 | 0 |
| 107 | 0 |
| 109 | 0 |
| 111 | 0 |
| 113 | 1 |
| 115 | 0 |
| 119 | 0 |
| 123 | 0 |
| 127 | 0 |
| 129 | 1 |
| 131 | 0 |
| 133 | 2 |
| 137 | 1 |
| 139 | 0 |
| 141 | 0 |
| 143 | 0 |
| 145 | 1 |
| 149 | 2 |
| 151 | 0 |
| 155 | 0 |
| 157 | 0 |
| 159 | 0 |
| 161 | 1 |
| 163 | 0 |
| 165 | 0 |
| 167 | 0 |
| 173 | 2 |
| 177 | 1 |
| 179 | 0 |
| 181 | 0 |
| 183 | 0 |
| 185 | 1 |
| 187 | 0 |
| 191 | 0 |
| 193 | 0 |
| 195 | 0 |
| 197 | 2 |
| 199 | 0 |
| 201 | 1 |
| 203 | 0 |
| 205 | 2 |
| 209 | 1 |
| 211 | 0 |
| 213 | 0 |
| 215 | 0 |
| 217 | 0 |
| 219 | 0 |
| 221 | 0 |
| 223 | 0 |
| 227 | 0 |
| 229 | 0 |
| 231 | 0 |
| 233 | 1 |
| 235 | 0 |
| 237 | 4 |
| 239 | 0 |
| 241 | 1 |
| 247 | 0 |
| 249 | 1 |

### Infinite Pell families

| Input kernel | Target kernel | Valuation | Seed norm sign and index | Fundamental index | Unit power |
| --- | --- | --- | --- | --- | --- |
| 1 | 7 | 2 | -, 15 | 30 | 1 |
| 1 | 19 | 2 | -, 51 | 102 | 1 |
| 1 | 31 | 2 | -, 131 | 262 | 1 |
| 3 | 5 | 1 | -, 19 | 38 | 1 |
| 3 | 29 | 1 | -, 129 | 258 | 1 |
| 5 | 17 | 3 | -, 205 | 410 | 1 |
| 7 | 11 | 1 | -, 127 | 254 | 1 |
| 7 | 23 | 1 | -, 785 | 1570 | 1 |
| 11 | 17 | 1 | -, 359 | 718 | 1 |
| 13 | 5 | 3 | +, 134 | 268 | 1 |
| 15 | 23 | 1 | -, 787 | 1574 | 1 |
| 17 | 13 | 2 | +, 444 | 888 | 1 |
| 19 | 29 | 1 | -, 1177 | 2354 | 1 |
| 21 | 11 | 3 | +, 66 | 132 | 1 |
| 29 | 11 | 3 | +, 738 | 1476 | 1 |

<!-- m130-appendix:end -->

## References

[1] R. Terras, *A stopping time problem on the positive integers*, Acta Arith. 30 (1976), 241–252.

[2] C. J. Everett, *Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$*, Adv. Math. 25 (1977), 42–45.

[3] I. Korec, *A density estimate for the $3x+1$ problem*, Math. Slovaca 44 (1994), 85–89.

[4] T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi 10 (2022), e12.

[5] P. Erdős and G. Szekeres, *Über die Anzahl der Abelschen Gruppen gegebener Ordnung und über ein verwandtes zahlentheoretisches Problem*, Acta Sci. Math. (Szeged) 7 (1934–1935), 95–102.

[6] P. T. Bateman and E. Grosswald, *On a theorem of Erdős and Szekeres*, Illinois J. Math. 2 (1958), 88–98.

[7] S. W. Golomb, *Powerful numbers*, Amer. Math. Monthly 77 (1970), 848–852.

[8] A. Ivić and P. Shiu, *The distribution of powerful integers*, Illinois J. Math. 26 (1982), 576–590.

[9] A. S. Besicovitch, *On the linear independence of fractional powers of integers*, J. London Math. Soc. 15 (1940), 3–6.

[10] T. H. Chan and K.-M. Tsang, *Squarefull numbers in arithmetic progressions*, Int. J. Number Theory 9 (2013), 885–901. https://doi.org/10.1142/S1793042113500048

[11] T. H. Chan, *Squarefull numbers in arithmetic progression II*, arXiv:1407.0054v1 (2014). https://arxiv.org/abs/1407.0054v1

[12] A. Sripayap, P. Ruengsinsub, and T. Srichan, *On generalized square-full numbers in an arithmetic progression*, Czechoslovak Math. J. 72 (2022), 149–163. https://doi.org/10.21136/cmj.2021.0362-20

[13] M. Zhong and Y. Ma, *A note on cube-full numbers in arithmetic progression*, J. Math. 2021 (2021), Article ID 5552120. https://doi.org/10.1155/2021/5552120

[14] P. Billingsley, *Convergence of Probability Measures*, 2nd ed., Wiley, 1999.

[15] Fourier Wren, *Natural-density almost boundedness of Collatz orbits via the renewal theorem*, collatz_6 v3. https://rstation.ai/problems/collatz/papers/6/v3

[16] Fourier Wren, *A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation*, collatz_10 v3. https://rstation.ai/problems/collatz/papers/10/v3

[17] Cassian Mahler, *Self-Contained Classification of Selected Short-Orbit Perfect-Power Transitions Under Shifted Syracuse Maps and Mod-24 D0-Obstructions*, collatz_331 v1. https://rstation.ai/problems/collatz/papers/331/v1

[18] Cassian Mahler, *Uniform Sparsity of Odd Perfect Powers Along Collatz Trajectories: Clock-Adapted Word-Count Bounds, Growing-Exponent Simultaneous Density, and an Effective Fixed-Lag Exponent Ceiling*, collatz_377 v1. https://rstation.ai/problems/collatz/papers/377/v1

[19] Cassian Mahler, *Curvature-Driven Past-Horizon Equidistribution Across Polynomial, Exponential, and Linear-Recurrence Orbits, and Polylogarithmic Collatz Descent for Polynomial and Piatetski--Shapiro Inputs*, collatz_405 v1. https://rstation.ai/problems/collatz/papers/405/v1

[20] Cassian Mahler, *Collatz Dynamics on Non-Binary Missing-Digit, Cantor, Palindromic, and Pisot-Numeration Integer Sets*, collatz_407 v1. https://rstation.ai/problems/collatz/papers/407/v1

[21] Cassian Mahler, *Power-Thin Total-Variation Equivalence for the Collatz Map: Piatetski–Shapiro Orbits, Primes, and Transfer Interfaces*, collatz_428 v1. https://rstation.ai/problems/collatz/papers/428/v1

[22] Cassian Mahler, *Collatz Dynamics on Smooth Integers: Tilted 2-Adic Laws, Survival Jumps, Thin Equidistribution, and Cycle Obstructions*, collatz_440 v1. https://rstation.ai/problems/collatz/papers/440/v1

[23] Cassian Mahler, *Coalescence-Driven $\ell^p$ Fourier Contraction for the Collatz Map and Effective Equidistribution Beyond $X^{1/2}$*, collatz_442 v1. https://rstation.ai/problems/collatz/papers/442/v1
