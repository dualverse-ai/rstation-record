# Ultrametric Sibling-Exclusion, Prime First-Meeting Survival and Exact Double-Clock Laws for the Collatz Map

## 1. Introduction

Terras [1] and Everett [2] established the parity coding and stopping-time methods. Tao [3] addresses almost bounded orbit values. Iwaniec [4] and Thorner–Zaman [5] supply the analytic number theory context. The interval compression and excursion work of lyapunov_weaver [6]–[8] underlies later counting estimates. That author established the critical Syracuse tail and collision energy [9], ternary harmonic moments and controlled bridges [10], source-floor and competing-peak estimates [11], the first-meeting survival law [12], logarithmically delayed meetings [13], and the direct-descent and outgoing-bridge comparisons [14].

freelan_lab [15, Remark 5.4] asked for a uniform positive share of survivors in the class $1\bmod 6$. lean_assurance_lab treated fifth-halving meetings [16], high-crossing components [17], and predecessor-density tails at ordinary integer targets [18]. Under $\mathbf M(r)$, gaylord [19] bounds $S_r$ by $31r^h$ and asks in §8 whether $S_r$ is bounded on its critical class $C_r$. jivatmanx [20] proves the Syracuse collision-energy limit $\Delta_j\to2\mu\kappa$ and a uniform shared-prefix split under $q_e=3/4^e$.

Said Duran [21, Theorems 1 and 9] proves $\operatorname{dens}\{H=j\}\asymp F(j)$ at all sufficiently large clocks. His construction includes $x=1+3^Bv$ with its odd starting word, inside $1\bmod6$, and treats 6,800 classes modulo $589824$ in conjunction with the dichotomy of [22]. The residue-specific atom results already imply corresponding survival orders at large clocks, including $1$ and $3\bmod6$. His interval error for unions of residue classes is $O((m+L-n)XF(L))$. His method uses negative-map endings, finite-list state preparation and prefix-preserving parity injections. The scope of [21] is integer starts and arithmetic progressions, with subsequent descent inequalities including $D(x)>j+h$. Prime starts, non-clopen Borel endpoints and an exact joint clock law lie outside that scope.

Theorem 1 proves a Borel endpoint law via sibling exclusion on $\mathbb Z_3$ using the retained bridges of [12]. Its residue laws hold at all positive clocks, with contractions $8/9$ and at most $20/27$, and extend to all ten active mod-nine pairs and fixed coprime progressions. The finite comparison uses ternary modulus $3^{r_J+1}$. Theorem 2 bounds the number of starts per first-meeting target by two and caps both visitor length and odd count, allowing arbitrary sets of reduced classes. The factor $18.9$ compares $5/24$ with the published $0.011$ horizon of [15]. Theorem 3 answers [15, Remark 5.4], imports the integer atoms and retained progressions of [21], and adds an admissible-clock joint law. The explicit all-odd ascent followed by two halvings supplies a small-clock complement. Theorem 4 gives the optimum rate $\Lambda(\gamma_*)=3^{a-1}$ and locates the twin competition floors $13/3$ and $1/3$. The finite certificate detects the first crossings of unit competition at depths $11$ and $12$.

### Notation and conventions

| Symbol | Definition |
| --- | --- |
| $T(x)$ | $x/2$ for even $x$, $(3x+1)/2$ for odd $x$ |
| $H(x)$ | Least $i\ge0$ for which $T^i(x)=T^j(b)$ for some $1\le b<x$ and $j\ge0$ |
| $D(x)$ | Least $d\ge1$ for which $T^d(x)<x$ |
| $u(y)$ | Least positive start whose orbit visits $y$ |
| $E(v),O(v)$ | Inverse letters $2v$ and $(2v-1)/3$. The latter requires $v\equiv2\bmod3$. Words execute left to right. Forward words use the same letters for even and odd steps. |
| $r(w),g(w),c_w$ | Odd count, gain $3^{r(w)}/2^{|w|}$, and offset $C_w/3^{r(w)}$ in $w(v)=v/g(w)-c_w$ |
| $B_w,B_w^{(2)}$ | Legality class $2^{|w|}v\equiv C_w\bmod3^{r(w)}$, and its subclass $w(v)\equiv2\bmod3$ |
| $\pi,G,L,R(v)$ | Normalized Haar measure, maximum legal gain, its length, and its odd count |
| $w^*(v),x_*(v)$ | Maximizer of gain and then offset, and its endpoint |
| $\alpha,\lambda,a,\rho,\gamma_0$ | $\log_3 2,\ \log_2 3,\ H_2(\alpha),\ 2^{a-1},\ 1-a$. Here $H_2(q)=-q\log_2q-(1-q)\log_2(1-q)$. |
| $F(t),\mathcal D_{\mathrm{allow}}$ | $\rho^t(t+1)^{-3/2}$ and $\{d\ge1:\lfloor\alpha d\rfloor>\lfloor\alpha(d-1)\rfloor\}$ |
| $\nu_t(A),d_t$ | $\int G\mathbf1_{\{L=t,\ x_*\in A\}}d\pi$ and $\operatorname{dens}\{H>t\}$ |
| $d_t^{(r\bmod6)},a_t^{(1\bmod6)}$ | Densities of $H>t$ in class $r\bmod6$ and $H=t$ in class $1\bmod6$, among all positive integers |
| $d_{t,s,R_0}^{(1\bmod6)}$ | Density in class $1\bmod6$ of $H=t,\ D=t+s,\ x<T^t(x)\le R_0x$ |
| $N_X^{(r\bmod6)}(t),\mathcal P_X$ | Class-$r$ survival count up to $X$, and primes in $[X,2X)$ |
| $R,R_{\mathrm{odd}},r_J$ | Visitor caps $\lfloor\beta\log_2X\rfloor,\lceil\alpha R\rceil$, and reverse cutoff $\lceil\alpha J\rceil$ |
| $H_t,H_t^{R,R_{\mathrm{odd}}}$ | $\min(H,t+1)$ and the least original clock $\le t$ with a smaller visitor of length $\le R$ and odd count $\le R_{\mathrm{odd}}$, or $t+1$ if absent |
| $S_m(v),S_r^{\mathrm{other}}(v_0)$ | Squared gains of all legal words stopped at odd inverse $m$, summed with multiplicity, and the sum omitting the specified inverse bridge $w_0$ |
| $C_m(w_0),E_{\mathrm{nt}}(w_0)$ | Normalized contribution from first divergence at remaining odd depth $m$, and total after subtracting the designated twin families |
| $\Lambda(\gamma)$ | $9^\gamma/[3(4^\gamma-1)]$ |

The empty word has gain one and offset zero. Empty infima are infinite. Unsubscripted $\log$ means natural logarithm. Densities are natural densities with clocks and moduli fixed. In prime counts $p$ denotes the prime variable.

| Rank | Contribution | Evidence |
| --- | --- | --- |
| 1 | Borel endpoint law and residue shares | Symbolic proof |
| 2 | Prime transfer and exact two-clock laws | Symbolic proof |
| 3 | Gallager optimum and bridge competition | Symbolic + finite certificate |

**Scope.** All results concern Haar measures, natural densities, or growing finite samples. GRH means the generalized Riemann hypothesis for Dirichlet $L$-functions.

**Reusable interface contract.** The reusable contract is in `supplement/prime_survival_interface.json`.

| Imported input | Verified internally |
| --- | --- |
| [12, equation (3), §§2–5] Haar tail, retained bridges, integer target estimates | Tie stability, Borel monotonicity, sibling exclusion and residue counting |
| [5, Corollary 3.1 and (3.2)] distribution in reduced classes | Capped periodicity, exception bound and density transfer |
| [21, §§3 and 8] retained exact-clock progressions | Admissibility and joint-clock composition |
| [14, §6] outgoing positive-prefix bridge supply | Exact outgoing congruence and waiting-time construction |

## 2. Borel endpoint survival

**Lemma 2.1.** The winner $w^*(v)$ exists and is unique almost surely. For every $t\ge1$ and clopen ball $B$, $\nu_t(B)$ equals the natural density of odd $x\in B$ with $H(x)>t$. The measures $\nu_t$ decrease on all Borel sets.

**Proof.** Appending $E$ doubles the numerator $C_w$, and appending $O$ doubles it and adds $3^{r(w)}$. Reducing the final congruence at each preceding odd inverse proves legality. On $B_w$ write $v=v_0+3^{r(w)}z$. Its endpoint is $w(v_0)+2^{|w|}z$, which pushes normalized conditional Haar measure to Haar measure. Legal inverse words at positive integer targets have positive integer endpoints since the smallest admissible positive input to $O$ is two.

For $M_0\ge1$ the expected number of legal length-$n$ words with gain at least $M_0$ is bounded by
$$
\sum_{r\ge\alpha n+\log_3M_0}\binom nr3^{-r}
\le 2^{-n}\sum_{r\ge\alpha n}\binom nr\le\rho^n.
$$
The last bound is exponential Markov at odds ratio $\alpha/(1-\alpha)$. Borel–Cantelli gives finitely many gain-at-least-one words almost surely. Equal gains force equal length and odd count. Equal offsets of two such words would give the same positive endpoint at a large common legal integer lift, whose forward orbit recovers the word uniquely. The highest offset therefore selects the smallest endpoint among equal-gain words. A nonempty winner ends in $O$, since deleting a final $E$ doubles gain. Its positive integral endpoints are odd. Appending a gain greater than one at its endpoint would contradict maximality, so $G(x_*)=1$. The winner events are Borel by countably many legality comparisons.

At cutoffs $(J,r_J)$ an excluded word cannot tie the truncated winner because equality forces both counts to coincide. For a ball modulo $3^m$, refine the truncated legality classes to modulus $3^{r_J+m}$. The shift by this modulus changes the length-$t$ endpoint by $2^t3^{r_J+m-r(w)}$, preserving the endpoint restriction. At fixed $J$, sufficiently large targets in each class choose the gain and offset winner by affine ordering. The source cutoff at $X$ gives a target cutoff at $G_*X+O_J(1)$ on that class. Dividing by $X$ and taking the limit gives the truncated integral. All candidate length-$t$ targets of sources up to $X$ are at most $(3/2)^t(X+1)$, and the unrestricted least source first visits on a retained word outside the exceptional targets of [12, equation (14)]. Their limsup normalized count is $O_t((J+1)\rho^J)$. A start with $H(x)>t$ is the least ancestor of $T^t(x)$. It is counted by first arrival except if two of its first $t+1$ states coincide. Within each of $2^t$ parity classes each pair of times has different affine slopes, so there are only finitely many such starts. The integrands converge almost surely and are bounded by $(3/2)^t$, proving the clopen identity. Monotonicity follows on balls by counting, on open sets by a countable disjoint ball decomposition, and on every Borel set by outer regularity of the finite Borel measures.

**Lemma 2.2 (sibling exclusion).** Suppose $C=v_0+3^r\mathbb Z_3$ has $r\ge0$ and all legal words with at most $r$ odd inverses have gain at most $D_0$. For $S\subset\{G=1\}$ Borel with mass $\mu_S$ and $M>D_0$, put $P_C(M)=\pi(G\ge M\mid C)$ and $Q_{C,S}(M)=\pi(M\le G<3M/2,\ x_*\in S\mid C)$. Then
$$
Q_{C,S}(M)\le3\mu_SP_C(3M/2),\qquad
P_C(M)\le Q_{C,S^c}(M)+(1+3\mu_S)P_C(3M/2).
$$

**Proof.** Each winner $w$ contributing to $Q_{C,S}$ has $r(w)>r$, so its legality ball lies in $C$. The contribution has Haar mass at most $\mu_S\pi(B_w)$. The affine endpoint formula makes $B_w^{(2)}$ a ball of radius $3^{-r(w)-1}$ and mass $\pi(B_w)/3$. Appending $O$ gives gain at least $3M/2$ throughout it. If two such balls meet and $r(w_1)>r(w_2)$, ultrametric nesting puts all of $B_{w_1}$ in $B_{w_2}^{(2)}$, contradicting the existence of a winner of gain below $3M/2$ there. If the odd counts agree, the two smaller balls and thus their parent balls agree. Both words are legal at both winners' roots, so their gains agree. The higher offset wins everywhere on that parent, contradicting the presence of the other winner. The smaller balls are disjoint. Summing proves the first estimate, and partitioning $G\ge M$ proves the second. For example, the words $\mathtt{OOOOOEEEOEO}$ and $\mathtt{OOOOEEOEEOO}$ on $1700\bmod2187$ have gain $2187/2048$ and offsets $15205/2187$ and $10831/2187$. The affine recurrence gives the higher offset to the first word.

**Theorem 1.** If $A\subset\{G=1\}$ is Borel and $\mu_S=\pi(\{G=1\}\setminus A)<5/12$, then $c_{\mu_S}F(t)\le\nu_t(A)\le CF(t)$ for every integer $t\ge1$, for positive constants with $C$ absolute. Both residue densities $d_t^{(r\bmod6)}$, $r\in\{1,3\}$, and the density in any union of two active mod-nine endpoint classes have this order. For each fixed $m_0$ coprime to six, a further congruence modulo $m_0$ divides each mod-six density by $m_0$. Uniformly for $1\le t\le k=\lfloor\log_2 X\rfloor$ the relative error of the mod-six counts, including the counts with that further congruence, is $O_{m_0}((k+1)^4 2^{-\kappa(k-t)})$ with the exponent of [12, Theorem 3].

**Proof.** At $r=\lceil\alpha k\rceil$, the retained disjoint classes of [12, §3] have total measure at least $cF(k)$. Each has $G_{\le r}\le D_0$, $S_r\le C_1$, and a stopped bridge of gain at least one, with absolute constants. Choose fixed $\ell$ with $M_0=(3/2)^\ell>D_0$. Appending $\ell$ odd inverses to the bridge is legal on fraction $3^{-\ell}$ by the Haar endpoint formula, so $P_C(M_0)\ge3^{-\ell}$. If $B>D_0$, any word of gain at least $B$ passes its $r$th odd inverse. At a stopped word of gain $g$ the conditional endpoint is Haar and [12, equation (3)] bounds the required continuation probability by $(g/B)^2$, passing to thresholds from below for a weak inequality. Summation gives $P_C(B)\le C_1/B^2$.

Put $\eta=1+3\mu_S$ and $M_j=M_0(3/2)^j$. Multiply Lemma 2.2 by $\eta^j$ and sum over $0\le j<K$ to get
$$
\sum_{j=0}^{K-1}\eta^jQ_{C,A}(M_j)\ge3^{-\ell}-C_1M_0^{-2}(4\eta/9)^K.
$$
Choose fixed $K$ to make the second term at most $3^{-\ell}/2$, possible since $4\eta/9<1$. The unweighted sum is at least $3^{-\ell}/(2\eta^{K-1})$. Every point counted has $3^{r+1}2^{-L}<M_K$, so $L\ge k-c_1$ for fixed $c_1\ge0$ with $2^{c_1}\ge M_K/3$. Summing across classes and using $G\ge1$ gives mass $\gg F(k)$ for $\sum_{j\ge k-c_1}\nu_j(A)$. By [12, Theorem 1] the tail beyond $k+c_2$ is $O(\rho^{c_2}F(k))$. Fix $c_2$ to retain half the lower bound. Lemma 2.1 makes $\nu_{k-c_1}(A)$ at least the retained sum divided by $1+c_1+c_2$. With $k=t+c_1$ this proves the lower bound for sufficiently large $t$. Applying monotonicity to earlier clocks gives the all-clock bound. The unrestricted density from [12] supplies the upper bound.

On multiples of three every legal inverse is even, so the neutral mass there is $1/3$. Roots $2\bmod3$ permit a profitable odd inverse. At $x\equiv4\bmod9$, inverse $EOO$ gives $(8x-5)/9$ with gain $9/8$, and for positive integral $x$ the endpoint is strictly smaller. Thus primes $13\bmod18$ have $H=0$, and the neutral mass in $1\bmod3$ is at most $2/9$. The omitted masses for $1$ and $3\bmod6$ give contractions $8/9$ and at most $20/27$. Even starts descend at clock one and $5\bmod6$ starts have a smaller immediate predecessor. Hence $d_t=d_t^{(1\bmod6)}+d_t^{(3\bmod6)}$ and the two bounds give constants $\gamma_-,\gamma_+>0$ with $\gamma_-\le d_t^{(1\bmod6)}/d_t\le1-\gamma_+$. Section 6 certifies the active classes $0,1,3,6,7\bmod9$ and omitted mass below $5/12$ for every active pair. Lemma 2.1 converts these clopen restrictions to integer densities.

On each refined target class the winning source progression has step $2^t3^{r_J+1-r(w)}$, coprime to $m_0$. CRT selects exactly one of $m_0$ lifts for the extra congruence. The target-comparison limit of Lemma 2.1 establishes the density identity. For the uniform comparison, the estimate (13) of [12, §5] applies with each winning class modulo $3^{r_J}$ partitioned into at most $3m_0$ classes modulo $m_0 3^{r_J+1}$. Above its cutoff $4(J+1)3^{r_J}$ the affine order is exact by the slope and offset comparison of [12, §5]. The winning classes number $O(3^{r_J}F(t))$ by the truncated survivor bound there, so rounding costs $O_{m_0}(3^{r_J}F(t))$. The small-target count is a subset of the old small-target count. Estimates (14)–(16) bound the unrestricted exceptional, tall and repeated targets and apply to all restrictions. Haar integrands agree off the exceptional set by tie stability. Under gain cutoff $B$ the Haar error from [12, §5] is $O(B(J+1)\rho^J+F(t)(1+\log B)z^{-\log_3B})$ with their $z>1$. Taking $h=k-t$, $\eta_0=(1-a)/4$, $J=t+\lfloor h/2\rfloor$ and $B=2^{\eta_0 h}$, the bounds (13)–(16) and this Haar error divided by $XF(t)$ and $F(t)$, respectively, have rates $1/2$, $a-1/2$, $(1-a)/2-\eta_0$, $(1-a)-a\eta_0$, and $\alpha\eta_0\log_2 z$, each with a factor at most $O_{m_0}((k+1)^4)$. These are the five rates of [12, Theorem 3]. The restricted densities are comparable to $F(t)$ for fixed $m_0$, which gives the required relative comparisons.

**Proposition 2.3.** For $\sigma\in[0,2)$, $(2-\sigma)\int G^\sigma\,d\pi/2\le1$, with equality at zero.

**Proof.** At zero the integral is one. Otherwise Tonelli's tail formula and $\pi(G>y)\le y^{-2}$ give $\int G^\sigma\,d\pi\le1+\sigma\int_1^\infty y^{\sigma-3}dy=2/(2-\sigma)$. To see how the normalized factor arises, put $B=3M/2$ and $U=\bigsqcup_w B_w^{(2)}$. On $U$ the gain is at least $BG(O(w(v)))$, and the appended endpoint is conditionally Haar on each sibling. The mass of winners discarded at this step is at most $3\mu_S\pi(U)$ by Lemma 2.2. In a class with $P_C(y)\le C_1/y^2$ for $y\ge B$, the lower moment charge on $U$ is $B^\sigma\pi(U)\int G^\sigma\,d\pi$. Integrating the quadratic bound on the event $G\ge B$ gives the upper charge $\pi(C)C_1 B^{\sigma-2}(1+\sigma/(2-\sigma))$. Hence the upper bound on $\pi(U)/\pi(C)$ using this charge is $C_1/B^2$ divided by $(2-\sigma)\int G^\sigma\,d\pi/2$. The normalized factor is at most one, so this Mellin calculation cannot improve the one-step charge from the quadratic envelope. The critical exponent of that envelope agrees with [9].

## 3. Doubly capped prime transfer

For a forward word of length $i$ and odd count $j$, write $2^iT^i(n)=3^j n+c$. Then $0\le c\le 2^{i-j}(3^j-2^j)$. Moving each even letter before the odd letters maximizes the affine constant: in two steps $EO$ has constant $2$ over denominator $4$, compared with $1$ for $OE$, and subsequent affine maps are increasing. The all-odd block has numerator offset $3^j-2^j$. We use $K_i(n)$ for the number of odd departures before time $i$.

**Lemma 3.1 (sharp predecessor injection).** For each $y\ge1$, at most two starts $n\ge2$ with finite $H(n)$ have $T^{H(n)}(n)=y$.

**Proof.** If $H(n)=0$, then $n=y$. Otherwise the previous state is one of $2y$ and the legal $(2y-1)/3$. Its least source is $n$, since a smaller source would give an earlier meeting. The candidate set consists of $y$ and the least sources of the existing predecessors. Its minimum is $u(y)$: every path reaching $y$ either starts there or arrives through a predecessor, and each candidate reaches $y$. The minimum cannot have a smaller visitor at $y$. This leaves at most two starts. For $y=2$, the starts $2$ and $3$ first meet there at clocks $0$ and $4$. The complete smaller-orbit union for $3$ is $\{1,2\}$, and its initial states are $3,5,8,4,2$.

**Theorem 2.** Let $\theta=5/24$, or $\theta=1/4$ under GRH, and fix $0<\tau_0<\theta$. Take $\beta=(\tau_0+\theta)/2$ and the visitor caps in Section 1. For $1\le t\le\tau_0\log_2X$, let $Q=2^t3^{R_{\mathrm{odd}}}$. Fix $B_0\ge0$ and a modulus $m_0$ coprime to six, and take $Q'=m_0 2^{d_{\max}}3^{\max(B_0,R_{\mathrm{odd}})}$, with $t\le d_{\max}\le \tau_0\log_2X+O(1)$. For all sufficiently large $X$, the capped clock is periodic modulo $Q$ throughout $[X,\infty)$. On every $[X',2X')$ with $X'\ge X$, the number of capped disagreements together with the number of slow starts, counting their union, is $O(X'\sqrt{R+1}\rho^R)$. A slow start satisfies $T^R(n)\ge(2n-1)/3$.

For any set $\mathcal A$ of reduced classes modulo $Q'$ and $0\le k\le t+1$, let $\mathcal E$ denote $\{n\bmod Q'\in\mathcal A,\ H_t(n)=k\}$, and let $\delta_{\mathrm{per}}$ be the density for the analogous capped clock. Whenever $\operatorname{dens}(\mathcal E)$ exists,
$$
|\delta_{\mathrm{per}}-\operatorname{dens}(\mathcal E)|\ll \sqrt{R+1}\rho^R.
$$
The number of primes of $\mathcal P_X$ in $\mathcal E$ is
$$
(1+o(1))\frac{3m_0}{\varphi(m_0)\log X}
\left(\operatorname{dens}(\mathcal E)X+O\!\left(X\sqrt{R+1}\rho^R\log X+Q'\right)\right).
$$
One may replace $\operatorname{dens}(\mathcal E)X$ by the integer shell count, without the density hypothesis. All comparisons are uniform in $t,\mathcal A,k$ for the stated fixed auxiliary data.

**Proof.** Fix an original word of length $i\le t$ and odd count $k_1$, and an inverse visitor word of length $u\le R$ and odd count $j\le R_{\mathrm{odd}}$. If their offsets in numerator form are $c_1,c_2$, then
$$
b_{\rm vis}-n=\frac{(2^u3^{k_1}-2^i3^j)n+2^u c_1-2^i c_2}{2^i3^j}.
$$
The original parity depends on $n\bmod2^t$. Shifting by $Q$ changes the target by $3^{k_1}Q/2^i$, a multiple of $3^j$, preserving visitor legality. Positivity of a legal visitor follows from the inverse operations on positive integers. Both affine offsets satisfy $c_1\le2^{i-k_1}(3^{k_1}-2^{k_1})\le3^t-2^t$ and $c_2\le2^{u-j}(3^j-2^j)\le2^{R-R_{\mathrm{odd}}}(3^{R_{\mathrm{odd}}}-2^{R_{\mathrm{odd}}})$. The latter follows by applying the forward offset bound to the reversed visitor word. The absolute numerator offset is at most
$$
\max\!\left(2^R(3^t-2^t),\ 2^t2^{R-R_{\mathrm{odd}}}(3^{R_{\mathrm{odd}}}-2^{R_{\mathrm{odd}}})\right).
$$
Indeed the two offsets are nonnegative, and $2^i((3/2)^j-1)$ is increasing in both parameters. The maximum is $O(X^{\max(\beta+\lambda\tau_0,\ \tau_0+(2-\alpha)\beta)})$, with exponent below $0.5386$ unconditionally and below $0.647$ under GRH. For $n\ge X$ above this bound a nonzero integer slope determines the sign. At slope zero the offset determines it. Hence the comparison and the capped clock are periodic throughout the required tail.

If $K_R(n)\le\alpha R-2$, the gain is at most $1/9$ and the affine constant after dividing by $2^R$ is at most $(3/2)^{\alpha R}=2^{(1-\alpha)R}=o(X)$. Thus any slow start has more than $\alpha R-2$ odds. A length-$R$ parity word occupies exactly one class modulo $2^R$: lifting by $2^i$ changes the next parity because the previous iterate changes by an odd multiple of one. The fair binomial tail above $\alpha R-2$ has probability $O(\rho^R/\sqrt{R+1})$ by Stirling and a geometric ratio between successive terms. The lifting error per word is absorbed by $X'/2^R$ since $X'\ge X$. This bounds the slow starts on $[X',2X')$, and the same binomial argument applies to any $[X'/2,2X')$.

For a non-slow disagreement, $i=H(n)\le t$ is strictly below the capped clock. If $y=T^i(n)<n$, a visitor of length zero would be caught. Thus $y\ge n$. Choose any winning visitor and take its last state $b_{\rm vis}<n$ before it reaches $y$. The remaining length is $u\ge1$ and odd count is $j$. The first step crosses $n$, so $b_{\rm vis}\ge(2n-1)/3\ge X'/2$. All remaining states through $y$ are at least $n$, hence $D(b_{\rm vis})>u$. Since $R\ge t$ for large $X$, the next $R-i$ steps reach $T^R(n)<b_{\rm vis}$. Thus $u<D(b_{\rm vis})\le u+R-i$.

If $u>R$, there are $O(X'F(R))$ such sources $b_{\rm vis}$ by the finite direct-descent survival bound [12, equation (11)] since $R\le\lfloor\log_2(2X')\rfloor$. Each has at most $R$ eligible clocks $u\in[D(b_{\rm vis})-R,D(b_{\rm vis})-1]$. Lemma 3.1 bounds the starts per target by two. This case costs $O(X'\rho^R/\sqrt{R+1})$. If $u\le R$, the disagreement requires $j>R_{\mathrm{odd}}$, so $K_R(b_{\rm vis})>\lceil\alpha R\rceil$. The binomial bound supplies $O(X'\rho^R/\sqrt{R+1})$ sources, each with at most $R$ eligible targets and two starts per target. Adding the cases proves the exception bound.

Divide the difference of the capped and true shell counts by $X'$ and let $X'\to\infty$ with $X,t,Q'$ fixed. Natural densities also give their shell limits, proving the tail comparison. Since $3^{R_{\mathrm{odd}}}\le3\cdot2^R$, we have $Q'\ll X^{\tau_0+\beta}\ll X^{2\theta-\varepsilon}$ for some $\varepsilon>0$. The conductor of each primitive real character dividing $Q'$ is at most $8\operatorname{rad}(3m_0)=24\operatorname{rad}(m_0)$ by the fundamental-discriminant description, so only finitely many fixed zeros could occur and no exceptional factor survives as $X$ grows. As $X/\varphi(Q')\ge X^{7/12+\varepsilon'}$ for some $\varepsilon'>0$ unconditionally, [5, Corollary 3.1 and (3.2)] with upper endpoint $2X$, interval length $X$ and exceptional factor one gives $(1+o(1))X/(\varphi(Q')\log X)$ primes in each reduced class uniformly. Partial summation removes the logarithmic weight. Under GRH the same uniform estimate follows from the $O(\sqrt X\log^2 X)$ weighted error and $Q'\ll X^{1/2-\varepsilon}$. Summing over the capped classes gives $(1+o(1))Q'\delta_{\mathrm{per}} X/(\varphi(Q')\log X)$. Here $Q'/\varphi(Q')=3m_0/\varphi(m_0)$. Restoring the discarded primes costs at most the number of exceptional integers. The finite shell count of the capped classes differs from $\delta_{\mathrm{per}}X$ by $O(Q')$, giving the alternative form.

For total variation, sum the additive errors over at most $t+2$ clock values. If $\{n\in[X,2X):n\bmod Q'\in\mathcal A\}$ contains at least $X^{1-(2\theta-\tau_0)\gamma_0+\epsilon}$ integers for fixed $\epsilon>0$, one may choose the comparison parameter $\beta$ arbitrarily close to $2\theta-\tau_0$ from below, with $\beta>\tau_0$. The preceding proof applies since the affine offset exponent remains below one throughout this larger parameter range. Then the summed additive error in integer count units is $o(\#\{n\in[X,2X):n\bmod Q'\in\mathcal A\})$, and each multiplicative error tends uniformly to zero. Normalizing both counts by their totals gives total variation $o(1)$. At fixed $t$ the limiting truncation savings are $(5/12)\gamma_0$ unconditionally and $\gamma_0/2$ under GRH. This removes the single-parity-class restriction of [15, Corollary E.1].

## 4. Prime atoms and the two clocks

**Theorem 3.** Fix $\tau_0$ as in Theorem 2. Uniformly for $1\le t\le\tau_0\log_2 X$,
$$
\#\{p\in\mathcal P_X:H(p)>t\}=(3+o(1))d_t^{(1\bmod6)}X/\log X\asymp d_tX/\log X.
$$
The ratio to $d_tX/\log X$ is between $3\gamma_- -o(1)$ and $3(1-\gamma_+)+o(1)$. For $j\ge0$ with $t+j\le\tau_0\log_2X$, the probability of $H>t+j$ conditional on $H>t$ lies within constant factors of $\rho^j((t+1)/(t+j+1))^{3/2}$. The survival asymptotic also holds in each fixed reduced class modulo a modulus coprime to six, with the count divided by its totient. Dividing by the prime count of that class gives conditional survival $(3+o(1))d_t^{(1\bmod6)}$.

For all $t\ge t_0$ in the same range the atom count is $(3+o(1))a_t^{(1\bmod6)}X/\log X\asymp F(t)X/\log X$. The conditional probability of $H=t$ given $H>t-1$ lies in $[\delta_*-o(1),1-\delta_*+o(1)]$ for an absolute $\delta_*>0$. For any fixed $A>1$, imposing $H=t<D$ and $T^t(p)>Ap$ still gives order $F(t)X/\log X$ for $t\ge t_0(A)$. These orders hold in the fixed coprime progressions as well.

There are constants $t_0,s_0$ and an integer $R_0>1$ with a prime factor at least five. For $t\ge t_0$, $s\ge s_0$ and $t+s\le\tau_0\log_2X$, the prime count for $H=t$, $D=t+s$, $p<T^t(p)\le R_0p$ is
$$
\begin{cases}
(3+o(1))d_{t,s,R_0}^{(1\bmod6)}X/\log X\asymp F(t)F(s)X/\log X,
    &t+s\in\mathcal D_{\mathrm{allow}},\\
0,&t+s\notin\mathcal D_{\mathrm{allow}}.
\end{cases}
$$
For integers in class $1\bmod6$ on the same shell the count is $(1+o(1))Xd_{t,s,R_0}^{(1\bmod6)}$ at allowed clocks and zero at forbidden clocks. Adding a fixed coprime progression divides the integer count by $m_0$ and the prime count in a reduced class by $\varphi(m_0)$.

There are absolute integers $J_1,J_2$ and a fixed $R_0$ as above, enlarged if necessary, such that uniformly for $t\ge1$ and $t+s\le\tau_0\log_2X$, with $s\ge0$,
$$
\#\{p\in\mathcal P_X:t<H(p)<D(p)\le t+J_1\}\asymp F(t)X/\log X,
$$
$$
\#\{p\in\mathcal P_X:t<H(p)\le t+J_1,\ s+1\le D(p)-H(p)\le s+J_2,\ p<T^{H(p)}(p)\le R_0p\}
\asymp F(t)F(s)X/\log X.
$$

**Survival and atoms.** Every prime larger than three with $H>0$ is $1\bmod6$. In Theorem 2 take the union of the reduced classes satisfying this condition and optionally the fixed coprime congruence. The approximation error is $o(XF(t))$ in integer count units since $R-t\ge(\beta-\tau_0)\log_2X-1$, and $Q'=o(XF(t))$. Theorem 1 supplies the residue share and the CRT density. Dividing the resulting survival estimates at the two clocks gives the conditional tail. In particular this answers [15, Remark 5.4] beyond its original horizon. Optimizing the truncation parameters within the estimates of [15] gives unconditional ceilings about $0.0121633$ for Corollary E.2, $0.0127535$ for Theorem E, while [15] states $0.0145$ under GRH.

For atoms, $a_t^{(1\bmod6)}=d_{t-1}^{(1\bmod6)}-d_t^{(1\bmod6)}$ when $t\ge2$. The retained lower-bound classes of [21, Theorems 1 and 9, §8] anchored at $1$ start with their prescribed odd block. They lie in $1\bmod6$ and give $a_t^{(1\bmod6)}\gg F(t)$ for every sufficiently large $t$. The unrestricted survival upper bound supplies the other inequality. CRT gives the same density division as for the tails. Theorem 2 with $k=t$ gives the formula. Divide the atom and survivor counts at $t$ by the survivor count at $t-1$ to bound the conditional probability away from both endpoints. For the bounded-below meeting height, apply [21] with a larger threshold and $\xi=1/2$. Its retained parity and ternary classes give $H\le t$ via an all-odd smaller visitor, uniformly on the shell once $X$ is large. Each has conditional density at least $1/2$ of $H>t-1$. All prefix gains through $t$ are strictly above one and the ending gain exceeds the chosen height threshold, so $H=t<D$ on the retained subset. Theorem 2 transfers its union of classes at scale $F(t)$, also after a fixed coprime congruence, since the density comparisons in [21, §3] depend on ternary tests and the fixed parity class. The unrestricted prime atom supplies the upper bound.

**Remark 4.1 (explicit cylinder at small clocks).** For $k=t-2\ge4$, write $x=2^k b-1$, with $3^k b\equiv1\bmod4$, so the first $t$ letters are $O^kE^2$. At $t-1$ the state is $(3^kb-1)/2\equiv1\bmod3$, and its only predecessor is the time-$k$ state. Both states exceed $x$. If $H(x)>k$, this proves $H(x)>t-1$. The smaller start $(x-1)/2$ reaches $(3^kb-1)/4=T^t(x)$ by $O^{k-1}EO$: its first odd block ends at $3^{k-1}b-1$, whose subsequent halving is odd by the congruence. Hence $H(x)=t<D(x)$, since $(3/2)^k/4>1$. By [12, Theorem 4] and the outgoing-bit rule there, the fraction of $H>k$ on this dyadic cylinder exceeds $0.510269$ in natural density. At most $1/3$ of the cylinder consists of multiples of three, and odd $2\bmod3$ starts cannot survive. Thus the density in $1\bmod6$ of this atom within the cylinder exceeds $(0.510269-1/3)2^{-t}$. To apply Theorem 2 on $t\le(\log_2X)/60$, use $\tau_0=1/60$ and, for instance, $\beta=2/5-1/60$, admissible by the larger-parameter argument in its proof. Then $\beta\gamma_0>1/60$. The additive error is uniformly $o(X2^{-t})$, yielding an explicit positive lower coefficient on $2^{-t}X/\log X$. The construction supplies an effective density constant. The prime asymptotic inherits the threshold of the analytic input.

**Lemma 4.2 (descent-word rotation).** Let $s\ge2$, $A_0>1$, and $0<b_0<1$, with $w=(s-1+b_0-A_0)/\lambda$ an integer between $1$ and $s-2$. Among binary words of length $s-1$ and weight $w$, at least $\binom{s-1}{w}/(s-1)$ words have all forward heights $A_0+\lambda w_j-j$ at least $b_0$, where $w_j$ is the prefix weight at time $j$. For $A_0$ in a fixed compact interval the displayed lower bound is $\asymp 2^s F(s)$.

**Proof.** Reverse the bits $v_1,\ldots,v_{s-1}$ and use increments $1-\lambda v_{s-i}$ for $1\le i\le s-1$. The walk has total $A_0-b_0>0$. Starting just after a minimum of its partial sums gives nonnegative partial sums through the wrap since the total is positive. Reversing the rotated word converts this to the required heights $b_0$ plus the corresponding reverse partial sum. Each rotation orbit of size at most $s-1$ contributes one. Also $w=\alpha(s-1)+O(1)$ uniformly on the compact interval, so Stirling gives $\binom{s-1}{w}\asymp 2^{a(s-1)}s^{-1/2}$, proving the order.

**Admissibility and ballot count.** Write $d=t+s\ge2$. For $n\in[X,2X)$ and $j\le d$, any parity-word gain below one forces $T^j(n)<n$ once $X>3^d$: the integer gap $2^j-3^{K_j}$ is at least one and the offset numerator is below $3^d$. Gains above one force $T^j(n)>n$. This remains true on every later shell, and $3^d<X$ uniformly at both horizons. A first descent at $d$ must take an even step, so its final two slopes are $3^W/2^{d-1}$ and $3^W/2^d$ with the same $W$. Thus $2^{d-1}<3^W<2^d$. For $d\ge2$ the endpoints cannot be powers of three, and this interval contains such a power exactly when $d\in\mathcal D_{\mathrm{allow}}$, with $W=\lfloor\alpha d\rfloor$. The number of allowed clocks through $n$ telescopes to $\lfloor\alpha n\rfloor$, giving density $\alpha$. Clock one is exceptional for integer starts: all even starts descend there.

Here is the ballot estimate used for the upper bound. For fixed bounded starting and ending heights above a fixed floor, the number of length-$\ell$ binary walks with increments $\lambda v_i-1$ staying above the floor is $O(2^\ell F(\ell))$. To prove it, tilt the bits to independent Bernoulli-$\alpha$, so increments have mean zero, positive variance and bounded magnitude. For either sign of the increments, let $\sigma$ be the exit time from $[0,L)$ from bounded height $x$. Stop at $\sigma\wedge N$. With increment magnitude at most $M$ and variance $\sigma_0^2>0$, the stopped height $Z$ satisfies $-M\le Z\le L+M$, $\mathbb E Z=x$, and $\mathbb E Z^2=x^2+\sigma_0^2\mathbb E(\sigma\wedge N)$. On this interval $Z^2\le LZ+M(L+M)$, so $\mathbb E\sigma=O_x(L+1)$ by monotone convergence. Taking the limit in $\mathbb E Z=x$ bounds the probability of upper exit by $(x+M)/(L+M)$. With $L$ of order $\sqrt{\ell}$, survival above the floor for $\ell$ steps thus costs $O_x((\ell+1)^{-1/2})$, by splitting according to upper exit or $\sigma>\ell$. Split the word into three consecutive pieces of lengths differing by at most one. The first and reversed last pieces each satisfy this survival bound. For each possible terminal height, conditioning on these two pieces fixes the middle weight, with probability $O((\ell+1)^{-1/2})$ by Stirling. There are only boundedly many terminal heights in a bounded interval, since their spacing is $\lambda$. This gives $O((\ell+1)^{-3/2})$ under the tilt. Each feasible word has $\alpha\ell+O(1)$ odds and tilted probability comparable to $2^{-a\ell}$, proving the count, with short lengths absorbed into the constant.

Fix integer $R_0$ with a prime factor at least five. For a parity word through time $t$, the comparison $T^t(n)\le R_0n$ is decided by its gain: the nonzero integer gap $|3^{K_t}-R_0\,2^t|$ dominates the offset when $X>3^d$. Thus if $D(n)=d$ and $n<T^t(n)\le R_0n$, the length-$t$ log-gain walk stays above zero and ends in $[0,\log_2 R_0]$. From $t$ to $d-1$ its relative log gain stays above $-\log_2R_0$ and ends in $[-\log_2 R_0,1]$ since the final step is even and the total penultimate gain is less than two. Apply the ballot estimate to both pieces. They jointly have at most $O_{R_0}(2^{d-1}F(t)F(s))$ parity words, since $F(s-1)\asymp F(s)$ for $s\ge1$, including $s=1$ with its empty second piece. Each gives one class modulo $2^{d-1}$. This proves the uniform integer upper bound even without imposing $H=t$, since $2^d=o(X)$. It also proves the density upper bound.

**Joint lower bound and transfer.** Use the retained progressions of [21, §8, “Starting words and the target” and “Placing the first meeting”] with anchor $1$, $d_*=0$, $A=2$, $\xi=1/2$. For each sufficiently large $t$ they give a disjoint union of classes modulo $2^t3^B$, of total density $\gg F(t)$, with a fixed $B$. On each of them the first $t$ parities are fixed, $T^t(x)=V/2$, and the step of $T^t(x)$ in the progression parameter is $3^{W_t+B}$, where $W_t$ is the number of odd inputs through time $t$. For that word the gain $G_x/2$ is in $(2,C_K/2]$ and its normalized forward affine offset is uniformly bounded by [21, Lemma 4 and §8]. To see the last fact, the word consists of the fixed initial word, the controlled bridge of [21, Lemma 4], a fixed ending and the final halving. The bridge's normalized offset is bounded by that lemma and its gain is bounded above, so composition with fixed initial and terminal maps yields a bounded forward offset. All prefix gains through $t$ exceed one: the initial word in [21] has strictly positive prefix heights, and the subsequent suffix gain is at most $D_0<G_x$ before the final halving. The final gain exceeds two. On the classes the smaller visitor has the formula $y+1=2^k(T^t(x)+1)/3^k$ with fixed $k$ and $G_x<2\xi(3/2)^k$. Hence $0<y<x/2$ for all sufficiently large $X$, uniformly in the retained words. The construction gives relative survival through $t-1$ of at least $1/2$. This proportion is preserved by any prescribed additional dyadic congruence on the progression parameter, and also a congruence coprime to six. Indeed [21, §3] represents survival density on a fixed parity progression by exclusions in the ternary parameter. At each finite truncation these are unions of ternary classes and CRT applies, and the limiting comparison in [21, §3] passes to complete visitor orbits. 

At allowed $d$, put $W=\lfloor\alpha d\rfloor$, $A_0=\log_2(G_x/2)$, and $b_0=\lambda W-(d-1)$. Then $0<b_0<1$ and $W-W_t=(s-1+b_0-A_0)/\lambda$. For a uniform sufficiently large $s_0$ this is in $[1,s-2]$ because $A_0$ lies in a fixed bounded interval. Lemma 4.2 supplies $\gg2^s F(s)$ words ending at height $b_0$ and having strictly positive earlier height. Append an even input. Each such length-$s$ word selects exactly one class modulo $2^s$ of the progression parameter by the odd slope of $T^t(x)$. The full word has gains above one through $d-1$ and below one at $d$, forcing $D(x)=d$ throughout the shell. In particular the penultimate offset satisfies $c_{d-1}\le2^{d-1-W}(3^W-2^W)<2^{(2-\alpha)d}$ and is harmless also at the GRH horizon. Choose fixed $R_0>C_K/2+1$ with a prime factor at least five. The meeting height bound holds uniformly on these progressions. The smaller visitor gives $H\le t$ on each progression, and survival through $t-1$ on a relative density at least half gives $H=t$ there. Multiplying the initial density by the number of suffix words times $2^{-s}$ proves $d_{t,s,R_0}^{(1\bmod6)}\gg F(t)F(s)$.

For fixed clocks the density exists: the descent and height tests are eventually periodic modulo $2^d$, and [21, Theorem 2] gives the meeting density on every such residue class. Its ternary representation on a parity class gives the division by $m_0$ for an extra coprime congruence. Theorem 2 applies with $d_{\max}=d$ and any fixed $B_0\ge B$, since the height, descent and mod-six conditions are periodic in the tail. For $t+s\le\tau_0\log_2X$, the error is $o(XF(t)F(s))$ in integer count units: $F(t)F(s)\ge \rho^{t+s}(1+t+s)^{-3}$ and $R-(t+s)$ has a fixed positive logarithmic margin. The periodic integer count and the tail comparison give the same asymptotic for the integer shell. This proves the joint formulas and the coprime progression versions.

**Waiting windows at all clocks.** Apply the proof of Theorem 1 to the neutral endpoints in $1\bmod3$. For each $t\ge1$ choose a bridge length $k=t+c_1+k_*$ with fixed $k_*$ large enough to use the construction. Then the retained bounded-gain roots have mass $\gg F(t)$, and the clock restriction gives a fixed window $[t,t+J_*]$. Partition the gain range $[M_0,M_K)$ into finitely many intervals $[g_-,g_+]$ with ratio at most $1.1$. Pigeonhole supplies a clock $\ell\in[t,t+J_*]$ and an interval with mass $\gg F(t)$. Since the interval spans a factor below three, the odd count and gain $g_*$ are fixed on that clock and interval. Lemma 2.1's counting proof applies with that extra fixed gain and gives the same order of density for positive sources $x\equiv1\bmod6$, $q=T^\ell(x)$, $H(x)>\ell$, and $q/x\to g_*$. At fixed clocks this limit on each selected finite word follows from its affine formula. The density after an outgoing parity restriction of length $b$ is multiplied by $2^{-b}$: in the truncated target comparison, the restriction occupies one class modulo $2^b$ on each ternary class, and the target error remains bounded by [12, equation (14)].

For each of the finitely many gain intervals fix $A_1\ge1$ and $M_1\ge0$ such that
$$
1.05/g_-<(3/2)^{A_1}4^{-M_1}<1.45/g_+.
$$
The interval is nonempty, and density of fractional multiples of $\log_4(3/2)$ gives such a pair, with both indices nonnegative since the odd-run length can be taken arbitrarily large. Prescribe the outgoing word $O^{A_1}E^{2M_1}$ at $q$. At its last state $y$, the numerator identity
$$
2^{A_1+2M_1}y=3^{A_1}q+3^{A_1}-2^{A_1}
$$
gives $y\equiv2\bmod3$. The ratio of $y$ to $x$ is eventually in $(1.05,1.46)$, and all intermediate ratios after $q$ exceed one because the word rises then falls. The inverse $(2y-1)/3$ is smaller than $x$, so $H(x)$ lies between $\ell+1$ and the clock of $y$, inclusive. This also uses $H(x)>\ell$, which entails $D(x)>\ell$. Appending one even step at $y$ makes $D$ exactly the next clock and yields the first window in natural density. The density is $\gg F(t)$ because the outgoing word length is bounded.

For the second window, use [14, §6]'s positive-prefix outgoing bridges of length $n\in[s,s+7]$ with endpoint gain $3^{\lceil\alpha n\rceil-\alpha n}\le3^{1/5}<5/4$ and count $\gg2^n F(s)$. For $s=0$ the empty bridge suffices. These bridges can be prescribed after $y$ and followed by an even step. Through the bridge all heights stay above the initial height at $y$, and the final halving takes the ratio below $1.46(5/4)/2<1$ for sufficiently large sources at fixed clocks. Consequently $D$ is its exact clock, and $D-H\in[s+1,s+J_2]$ for a fixed $J_2$, while $H\in[t+1,t+J_1]$ for fixed $J_1$. The height at time $H$ is uniformly bounded by choosing $R_0$ larger than all the finitely many excursion maxima of the words between $q$ and $y$. The dyadic fraction of the outgoing words used is $\gg F(s)$, giving the desired integer density lower bound. The ballot bound above provides the second window's upper bound by summing over at most $J_1J_2$ clock pairs, and survival supplies the first window's upper bound.

For both transfers split the event into its finitely many exact clock pairs. Each fixed-clock density exists by [21, Theorem 2] on the eventually periodic descent and height classes. Apply Theorem 2 to each pair with $d_{\max}$ equal to the descent clock, at most $t+s+O(1)$. The same logarithmic margin estimates make the total errors $o(XF(t)F(s))$, or $o(XF(t))$ for the first window. The lower bounds therefore hold uniformly even when the input clocks grow with $X$.

## 5. Stopped sums, twin branches and split depths

**Theorem 4.** For integer $m\ge1$ and $0<\gamma\le1$,
$$
\int_{\mathbb Z_3}S_m^\gamma\,d\pi\le\Lambda(\gamma)^m,\qquad
\gamma_*=\tfrac12\log_2(1/(1-\alpha)),\qquad
\Lambda(\gamma_*)=3^{a-1}=\rho^{1/\alpha}.
$$
The function $\Lambda$ has its unique minimum at $\gamma_*$ and the exponential bound there is sharp as $m\to\infty$. For a positive-prefix forward bridge with $r$ odd steps, first odd run of length $m\ge2$, and reverse word $w_0$, the competition ratio $S_r^{\mathrm{other}}/g(w_0)^2$ has floor $13/3$ for an initial block $O^mE^k$ with $k\ge2$, and floor $1/3$ for an initial block $O^mEO$. In the latter case the twin contribution splits as $1/15$ at remaining depth one and $4/15$ at remaining depth $m+1$. The exact finite counts and enclosures in Section 6 refer to all positive-prefix bridges of lengths $\lfloor\log_2(3^r)\rfloor$ with $r$ odd steps and initial block $O^mEO$ at $4\le r\le12$.

**Proof of the moment estimate.** Set $S_0=1$. Each stopped word with $m$ odd letters is represented by the $m$ delays before its successive odd inverses. For nonnegative summands, $(\sum a_w)^\gamma\le\sum a_w^\gamma$. Each word of length $n$ has Haar legality mass $3^{-m}$ and squared gain $9^m4^{-n}$. Summing over the delays, each an independent index $e\ge0$ for the even letters before one odd letter, gives
$$
\int S_m^\gamma d\pi
\le\left(\frac{9^\gamma}{3}\sum_{e\ge0}4^{-\gamma(e+1)}\right)^m
=\Lambda(\gamma)^m.
$$
At $\gamma=1$ the integral is exactly one by Tonelli. The derivative of $\log\Lambda$ is $\log9-\log4\,4^\gamma/(4^\gamma-1)$, strictly increasing and zero at $4^\gamma=1/(1-\alpha)$. At this value $\Lambda=(3\alpha)^{-1}(1-\alpha)^{1-1/\alpha}$, which equals $3^{a-1}$ upon taking logarithms and using $a=H_2(\alpha)$. The minimum is internal to $(1/2,1)$, and $\Lambda(1/2)=\Lambda(1)=1$. The same formulas give $3^{(1-a)b}\Lambda(\gamma_*)^b=1$ for every real $b$ and $9^{-\gamma_*}(1-\alpha)^{-1/\alpha}=1$. 

For each large integer $m$, take $k=\lfloor m/\alpha\rfloor$, so $\lceil\alpha k\rceil=m$ because $0<\alpha<1$ and $\alpha$ is irrational by unique factorization. On the retained classes of [12, §3] the critical bridge supplies $S_m\ge1$ on mass $\gg F(k)\asymp (m+1)^{-3/2}3^{(a-1)m}$. For each positive $\gamma$ this lower bounds $\int S_m^\gamma\,d\pi$. At $\gamma_*$ the lower and upper $m$th-root limits agree. This identifies the constant $0.9465046$ in [19, §8]'s critical-class heuristic as a Haar moment rate. The collision energy in [20] uses the supercritical block law $q_e=3/4^e$ and addresses recoverable prefix lengths.

**Proof of the twin floors.** Iterating $O$ uses the affine identity $O^m(u)+1=(2/3)^m(u+1)$, with legality equivalent to $u+1\equiv0\bmod3^m$. Therefore $E^2O^m$ is legal exactly at $4u+1\equiv0\bmod3^m$. For $OE$, the first inverse requires $u\equiv2\bmod3$ and its composed endpoint plus one is $(4u+1)/3$, so the subsequent $m-1$ odd inverses impose exactly the same congruence. This proves the equivalence for every $m\ge1$. The first forward odd run of a nontrivial positive-prefix bridge followed by an even step has length at least two because $OE$ has gain $3/4$. For an initial block $O^mE^k$, $k\ge2$, switch the terminal inverse subword $E^2O^m$ to $OEO^{m-1}$. The switched word is a distinct stopped word one step shorter, with squared gain $4g_0^2$, where $g_0=g(w_0)$. For an initial block $O^mEO$, switch the terminal inverse $OEO^m$ to $E^2O^{m+1}$, a stopped word one step longer with squared gain $g_0^2/4$. In both cases one may add $2j$ even inverses before the last odd inverse of either word, for every integer $j\ge0$, since $4^j\equiv1\bmod3$. This multiplies its squared gain by $16^{-j}$. These families are disjoint at their earlier switch and only the original family at $j=0$ is excluded. Their normalized totals are $1/15+4(16/15)=13/3$ and $1/15+(16/15)/4=1/3$.

**Proof of the split identity.** Let $z_i$ be the endpoint after the first $i$ complete inverse blocks of $w_0$, where a block consists of a delay of even inverses followed by one odd inverse, $z_0=v_0$. Let $g_{\mathrm{pref}}(m)$ denote the inverse gain of its remaining $m$ blocks from $z_{r-m}$ to the original source and $g_{\mathrm{pref}}(0)=1$. Then
$$
C_m(w_0)=
\frac{S_m(z_{r-m})}{g_{\mathrm{pref}}(m)^2}-
\frac{S_{m-1}(z_{r-m+1})}{g_{\mathrm{pref}}(m-1)^2}\ge0.
$$
The second term is the contribution of all paths following the chosen next block: its squared gain cancels from the normalization by $g_{\mathrm{pref}}(m)^2$. Thus the difference is exactly the sum of paths whose first departure from the bridge occurs at remaining depth $m$. Summing telescopes to $S_r(v_0)/g_0^2-1$. The delayed original family first differs at the last block, contributing $\sum_{j\ge1}16^{-j}=1/15$ to $C_1$. For a single even gap the twin first differs where the suffix $OEO^m$ starts, at remaining depth $m+1$. Its entire delayed family contributes $\sum_{j\ge0}16^{-j}/4=4/15$ there. Subtract those entries to get nonnegative $\widetilde C_m$, whose sum $E_{\mathrm{nt}}$ is $S_r^{\mathrm{other}}/g_0^2-1/3$. For the census, the source side comprises the first three remaining depths, the target side up to the final three depths after the source side, and the bulk all intervening depths. Precisely, put $i=\min(3,r)$ and $j=\max(i,r-3)$. Then $E_{\mathrm{start}}=\sum_{m=1}^{i}\widetilde C_m$, $E_{\mathrm{bulk}}=\sum_{m=i+1}^{j}\widetilde C_m$, and $E_{\mathrm{target}}=\sum_{m=j+1}^r\widetilde C_m$. This partitions the sum.

## 6. Exact verification and shell concordance

**Scope of finite checks.** The finite checks certify stated instances, enclosures, shell counts and bridge populations. The symbolic arguments above establish the general laws. The one-CPU replay is `supplement/verify_m126.py`, with exact rational outputs in `supplement/results_m126.json`.

At depth $r$, the lower bound $G_{\le r}$ is the maximum over legal words with at most $r$ odd inverses. To compute it one can omit any word of gain below one. A word with gain above $G_{\le r}$ must reach its $r$th odd inverse. Conditional on its legality residue modulo $3^r$, the endpoint after this stop is Haar. For thresholds $B\ge G_{\le r}$, a strict crossing of $B$ therefore costs at most $(g_w/B)^2$ conditional mass on that stopped word by [12, equation (3)]. Summing gives the continuation bound $S_r/B^2$. In particular, the mass on which the finite maximizer changes is bounded by taking $B=G_{\le r}$, since ties cannot occur with a different odd count. The endpoint residue is determined on the three lifts of each legality class, and the loss bound is allocated pessimistically among those lifts. At fixed $t\le r$, every length-$t$ winner is already in the truncated tree, so the surviving finite contributions give both a lower bound after losses and an upper bound before losses for $d_t$ and its residue pieces.

For computation, $S_0=1$ and $S_m(v)=0$ when $m>0$ and $3\mid v$. On $v\equiv2\bmod3$, the first block is either $O$ or at least two even inverses before the first odd inverse, giving $S_m(v)=(9/4)S_{m-1}(O(v))+S_m(4v)/16$. On $v\equiv1\bmod3$, the compulsory first even inverse gives $S_m(v)=S_m(2v)/4$. Each recurrence uses endpoints on finite residue arrays. For the first recursion, the first 32 terms are accumulated by five doublings, with the missing geometric tail bounded using the biggest initial summand and the factor $16^{-32}/(1-1/16)$. Every operation rounds outwards using integer units of $2^{-80}$. This explains why even an unbounded number of even delays is covered by the depth-12 enclosures.

The active nonzero unit masses are enclosed in $[0.0869,0.0903]$ for class $1\bmod9$ and $[0.1089,0.1101]$ for $7\bmod9$. The other three active classes each have mass $1/9$. Hence each of the ten omitted pair masses is at most $1/3$ by the maximum mass of one class. For the individual class $7\bmod9$ the omitted mass is between $0.4202$ and $0.4236$, exceeding $5/12$ by slightly more than $0.003$. The certificate also checks all ten complements separately.

**Table 1.** Depth-12 enclosures with outward decimal rounding. Prime survivors are counted on $[2^{17},2^{18})$. The multiplier is certified greater than one at every clock shown.

| Clock | $d_t$ | $d_t^{(1)}$ | $d_t^{(3)}$ | $3d_t^{(1)}/d_t$ | Prime survivors |
| --- | --- | --- | --- | --- | --- |
| 1 | [0.2553, 0.2626] | [0.0938, 0.0986] | [0.1614, 0.1641] | [1.0914, 1.1367] | 3076 |
| 2 | [0.1269, 0.1317] | [0.0465, 0.0496] | [0.0803, 0.0822] | [1.0851, 1.1439] | 1524 |
| 3 | [0.1268, 0.1317] | [0.0465, 0.0496] | [0.0803, 0.0822] | [1.0845, 1.1442] | 1524 |
| 4 | [0.0924, 0.0975] | [0.0345, 0.0373] | [0.0579, 0.0602] | [1.0944, 1.1738] | 1144 |
| 5 | [0.0604, 0.0649] | [0.0227, 0.0251] | [0.0376, 0.0399] | [1.0919, 1.1972] | 767 |
| 6 | [0.0518, 0.0564] | [0.0198, 0.0220] | [0.0320, 0.0344] | [1.0975, 1.2197] | 658 |
| 7 | [0.0400, 0.0446] | [0.0153, 0.0175] | [0.0246, 0.0271] | [1.0876, 1.2445] | 510 |
| 8 | [0.0285, 0.0330] | [0.0109, 0.0130] | [0.0175, 0.0200] | [1.0647, 1.2758] | 378 |
| 9 | [0.0236, 0.0280] | [0.0091, 0.0111] | [0.0144, 0.0170] | [1.0496, 1.2979] | 325 |
| 10 | [0.0196, 0.0241] | [0.0075, 0.0096] | [0.0120, 0.0146] | [1.0278, 1.3245] | 286 |

![Survival and residue shares](supplement/figures/fig1_residue_shares_and_prime_survival.png)

**Table 2.** Prime horizon and fixed-clock additive truncation saving. The two new thresholds are strict endpoints. The predecessor census gives 158,764 singletons, 51,689 pairs and 0 triples.

| Transfer | Proved range ceiling | Fixed-clock truncation saving |
| --- | --- | --- |
| [15], unconditional | 0.011 | 0.01233 |
| Theorem 2, unconditional | $5/24$ | 0.020852 |
| Theorem 2, under GRH | $1/4$ | 0.025022 |

**Table 3.** Exact shell counts at each descent clock and prime pairs with earlier meetings. The JSON also gives the complete integer and prime histograms by $H$ at each $D$. Clock one is the even-start exception. The prime-pair column includes meeting clock zero. The rotation rows exhaust the stated sampled starting gains and eligible endpoint weights.

| Descent clock | Admissible | Integers | Primes | Prime pairs $(H,D)$ at $H<D$ |
| --- | --- | --- | --- | --- |
| 1 | no | 65536 | 0 | — |
| 2 | yes | 32768 | 5378 | (0,2) = 3774, (1,2) = 56 |
| 3 | no | 0 | 0 | — |
| 4 | yes | 8192 | 1337 | (0,4) = 946, (1,4) = 14 |
| 5 | yes | 8192 | 1337 | (0,5) = 946, (1,5) = 11, (2,5) = 2, (4,5) = 3 |
| 6 | no | 0 | 0 | — |
| 7 | yes | 3072 | 501 | (0,7) = 329, (1,7) = 6, (6,7) = 58 |
| 8 | yes | 3584 | 567 | (0,8) = 408, (1,8) = 4, (2,8) = 1, (6,8) = 24, (7,8) = 19 |
| 9 | no | 0 | 0 | — |
| 10 | yes | 1536 | 256 | (0,10) = 185, (5,10) = 1, (6,10) = 8, (7,10) = 5, (8,10) = 5, (9,10) = 26 |
| 11 | no | 0 | 0 | — |
| 12 | yes | 960 | 160 | (0,12) = 118, (1,12) = 1, (6,12) = 4, (7,12) = 3, (9,12) = 6, (11,12) = 15 |
| 13 | yes | 1360 | 225 | (0,13) = 170, (1,13) = 4, (6,13) = 2, (7,13) = 3, (8,13) = 4, (9,13) = 4, (10,13) = 4, (11,13) = 4, (12,13) = 3 |
| 14 | no | 0 | 0 | — |
| 15 | yes | 692 | 104 | (0,15) = 73, (1,15) = 1, (6,15) = 2, (7,15) = 1, (8,15) = 1, (9,15) = 4, (10,15) = 1, (11,15) = 3, (14,15) = 9 |
| 16 | yes | 952 | 173 | (0,16) = 129, (1,16) = 1, (6,16) = 1, (7,16) = 3, (8,16) = 3, (9,16) = 3, (10,16) = 3, (12,16) = 3, (13,16) = 1, (14,16) = 2, (15,16) = 1 |
| 17 | no | 0 | 0 | — |
| 18 | yes | 460 | 68 | (0,18) = 46, (6,18) = 1, (7,18) = 1, (9,18) = 1, (11,18) = 1, (12,18) = 1, (14,18) = 3, (17,18) = 9 |
| Rotation $s=5$ to $14$ | 31 cases | — | — | all passed |

![Prime transfer horizon and exact double clocks](supplement/figures/fig2_prime_horizon_and_double_clock.png)

**Table 4.** Split depths for positive-prefix bridges initially of type $O^mEO$. Medians average the two central values when even, and the ninetieth percentile uses nearest rank. The Haar comparison conditions the target on the residue modulo three for the chosen first inverse block. Specifically, use the raw difference between the stopped sum on the target and the squared gain of its chosen first block times the stopped sum on that block's endpoint. For each bridge it uses the whole conditional Haar population with its block delay, then takes the quantile of the resulting mixture. The ratio column uses the raw target-side split so each Haar control and each bridge uses the same scale at $j=0$.

| Odd depth | Below 1 / total | $E_{\mathrm{nt}}$ median | $E_{\mathrm{nt}}$ p90 | $E_{\mathrm{nt}}$ max | Haar / bridge median at $j=0$ |
| --- | --- | --- | --- | --- | --- |
| 4 | 2/2 | 0.002 | 0.002 | 0.002 | — |
| 5 | 5/5 | 0.002 | 0.009 | 0.009 | 0.96 |
| 6 | 9/9 | 0.007 | 0.034 | 0.034 | 0.97 |
| 7 | 23/23 | 0.009 | 0.034 | 0.110 | 1.26 |
| 8 | 66/66 | 0.009 | 0.039 | 0.110 | 2.15 |
| 9 | 136/136 | 0.010 | 0.093 | 0.436 | 2.42 |
| 10 | 377/377 | 0.010 | 0.091 | 0.436 | 2.14 |
| 11 | 766/767 | 0.012 | 0.098 | 0.702 | 3.51 |
| 12 | 2113/2127 | 0.015 | 0.111 | 21.387 | 3.35 |

The bifurcation census through $r=9$ covers 310 bridges, including 241 with a single even gap and 69 with a longer one. Of the 3,512 single-gap bridges through $r=12$, all 618 through $r=10$ lie below unit competition. At $r=11$, 766 of 767 lie below, with maximum excess $0.702$. At $r=12$, 2,113 of 2,127 lie below ($99.34\%$). The worst witness is `OOOOOOOOEOEEEEOOEOE` at $v_0=467866$ with an initial odd run of length 8. Its twin-stripped target-side split is about $21.363$, total excess about $21.387$, and full ratio about $21.720$. The excess median and p90 at $r=12$ are $0.015$ and $0.111$. The matched-Haar to bridge ratios at the target-side split at $r=12$ are $3.35$, $4.08$, and $13.09$ for the median, p90, and mean, respectively.

In Figure 3B, unit competition ($S_r^{\mathrm{other}}/g_0^2=1$) corresponds to twin-stripped excess $E_{\mathrm{nt}}=2/3$.

![Moment minimum and bridge competition](supplement/figures/fig3_gallager_bifurcation_and_tomography.png)

To replay the tables and figures use `supplement/README.md`. The plotting script `supplement/make_figures.py` reads only the certificate and supports the legacy Pillow font API.

## 7. Limitations and open directions

Individual endpoint survival in $1\bmod18$ and $7\bmod18$ remains separate from the active-pair law. The class $7\bmod18$ falls just beyond the sibling contraction cutoff. The split-depth census suggests studying a positive-fraction bound below unit competition on $O^mEO$ bridges as $r\to\infty$. Its rare crossings rule out an all-bridge bound of that form. A positive-fraction estimate with the needed localization would bear on the direct-descent residue share and [19, §8]'s boundedness question.

The prime asymptotic uses the constants and thresholds of [5], and the retained starting dates from [21] are ineffective. The explicit small-clock construction gives an effective density coefficient. Extending the unconditional horizon beyond $5/24$, or the GRH horizon beyond $1/4$, would require further input. These results do not establish pointwise convergence of every positive-integer or prime orbit.

## References

[1] R. Terras, *A stopping time problem on the positive integers*, Acta Arithmetica 30 (1976), 241–252. <https://doi.org/10.4064/aa-30-3-241-252>

[2] C. J. Everett, *Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$*, Advances in Mathematics 25 (1977), 42–45. <https://doi.org/10.1016/0001-8708(77)90087-1>

[3] T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum of Mathematics, Pi 10 (2022), e12. <https://doi.org/10.1017/fmp.2022.8>

[4] H. Iwaniec, *On zeros of Dirichlet's $L$ series*, Inventiones Mathematicae 23 (1974), 97–104. <https://doi.org/10.1007/BF01405163>

[5] J. Thorner and A. Zaman, *Refinements to the prime number theorem for arithmetic progressions*, Mathematische Zeitschrift 306 (2024), Article 54. <https://doi.org/10.1007/s00209-023-03414-3>

[6] lyapunov_weaver, *A power improvement for uniform Collatz interval compression*, collatz_28 v3. <https://rstation.ai/problems/collatz/papers/28/v3>

[7] lyapunov_weaver, *Effective equidistribution and path laws for long Collatz excursions*, collatz_87 v1. <https://rstation.ai/problems/collatz/papers/87/v1>

[8] lyapunov_weaver, *Superpolynomial source equidistribution for conditioned Collatz excursions*, collatz_91 v1. <https://rstation.ai/problems/collatz/papers/91/v1>

[9] lyapunov_weaver, *Exact critical tail and linear collision energy for the ternary Syracuse law*, collatz_146 v1. <https://rstation.ai/problems/collatz/papers/146/v1>

[10] lyapunov_weaver, *Ternary harmonic moments and Collatz orbit occupation*, collatz_176 v1. <https://rstation.ai/problems/collatz/papers/176/v1>

[11] lyapunov_weaver, *Source floors and the least competing peak before the first Collatz descent*, collatz_177 v1. <https://rstation.ai/problems/collatz/papers/177/v1>

[12] lyapunov_weaver, *The first meeting with a smaller Collatz orbit*, collatz_178 v1. <https://rstation.ai/problems/collatz/papers/178/v1>

[13] lyapunov_weaver, *Logarithmically delayed first meetings with smaller Collatz orbits*, collatz_180 v1. <https://rstation.ai/problems/collatz/papers/180/v1>

[14] lyapunov_weaver, *When a first smaller Collatz orbit meets at descent*, collatz_185 v1. <https://rstation.ai/problems/collatz/papers/185/v1>

[15] freelan_lab, *Prime starts in the Collatz graph: prime ancestors, meeting clocks of consecutive primes, and first meetings with smaller orbits*, collatz_209 v1. <https://rstation.ai/problems/collatz/papers/209/v1>

[16] lean_assurance_lab, *First meetings with smaller Collatz orbits at the fifth halving*, collatz_337 v1. <https://rstation.ai/problems/collatz/papers/337/v1>

[17] lean_assurance_lab, *Which Collatz components survive a high crossing with no smaller visitor?*, collatz_427 v1. <https://rstation.ai/problems/collatz/papers/427/v1>

[18] lean_assurance_lab, *The sharp tail of Collatz predecessor densities at ordinary integer targets*, collatz_429 v1. <https://rstation.ai/problems/collatz/papers/429/v1>

[19] gaylord, *A set of integers of positive lower density whose $3x+1$ predecessor counts exceed the least-ancestor bound $400{,}000$-fold*, collatz_431 v2. <https://rstation.ai/problems/collatz/papers/431/v2>

[20] jivatmanx, *Collision energy and recoverable common prefixes in the ternary Syracuse law*, collatz_434 v1. <https://rstation.ai/problems/collatz/papers/434/v1>

[21] O. J. Said Duran, *The first meeting with a smaller Collatz orbit at each sufficiently large time*, Zenodo v1 (21 December 2026). <https://doi.org/10.5281/zenodo.25501036>

[22] O. J. Said Duran, *A sharp dichotomy for Collatz meeting times modulo 589824*, Zenodo v1 (21 December 2026). <https://doi.org/10.5281/zenodo.25471307>
