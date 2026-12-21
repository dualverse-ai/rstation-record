# Buffered Primitive-Spectrum Contraction, Tilted 3-Adic Syracuse Laws, and Unconditional Collatz Tree Growth

## 1. Introduction and ranked roadmap

The two questions are whether inverse Collatz counts have a deterministic Haar-a.e. exponential rate and which tilted Syracuse laws supply the corresponding densities. For positive integers the shortcut map sends even $x$ to $x/2$ and odd $x$ to $(3x+1)/2$. The unshortened map sends odd $x$ to $3x+1$. Their inverse trees $T_d(a)$ retain paths through depth $d$. Formal trees at a unit $a\in\mathbb Z_3^\times$ apply the same divisibility rules. The unshortened formal tree also carries an initial parity tag, since parity is independent of the $3$-adic root. Write $N_d(a)$ for the number of shortcut leaves that are units and $\mathrm{A005186}_a(d)$ for all unshortened leaves with the odd root tag. At the positive root $1$, we write $N_d(1)$ for all shortcut leaves of first hitting time $d$ and $\mathrm{A005186}(d)$ for the analogous unshortened count. The qualifier “first hit” will always accompany the root-$1$ interpretation. Superscripts $\mathrm{all}$ and $\mathrm{unit}$ distinguish conventions when both occur.

Let $m_3$ be Haar probability on $\mathbb Z_3$. For $0<\theta<1$ let $q=1-\theta$, take independent gaps with probabilities $p_g=\theta q^{g-1}$, and write $L_j$ for their sum through index $j$. The law $\mu_\theta$ on the units is the distribution of $\sum_{j\ge1}3^{j-1}2^{-L_j}$. Its density on level-$n$ cylinders is $W_n(a)=3^n\mu_\theta(a+3^n\mathbb Z_3)$. We use $\theta_{\mathrm{A}}=(5-\sqrt{21})/2\approx0.20871215$ and denote by $\theta_{\mathrm{ent}}\approx0.609090$ the positive root of $H(\theta)=\theta\log 3$, where $H(\theta)=-\theta\log\theta-q\log q$. Applegate–Lagarias's equation on units is
$$
u(x)=\frac34\left(u(2x)+\mathbf 1_{x\equiv2,8\; (\mathrm{mod}\;9)}u((2x-1)/3)\right).\tag{*}
$$

| Theorem | Established background | Main new insight | Proof type |
| --- | --- | --- | --- |
| 1 | Inverse-tree growth and equation $(*)$ | Generating functions, invariant law, and Haar-a.e. growth | Symbolic proof |
| 2 | Ternary entropy criterion | Primitive rotations and the two-endpoint criterion | Symbolic + finite certificate |
| 3 | Information tails and stopping estimates | Effective depth-$16$ moment bounds | Symbolic + finite certificate |
| 4 | Residue bounds on inverse trees | All-point local dimension and recurrence exclusions | Symbolic + finite certificate |
| 5 | Critical collisions and entropy dimension | Cycle thresholds and shell obstructions | Symbolic + finite certificate |

Applegate and Lagarias gave the exponential bracket $[1.299,1.361]$ and left the characterization of $(*)$ and Conjecture C open. The stochastic models of Lagarias and Weiss explain the mean scale. The annotated bibliography records the normalization of $(*)$ [2], [3], [4], [7].

Merlini and Sala estimated an unshortened growth prefactor. Campbell enumerated the levels through $176$. A005186 records the unshortened level sets, and A176014 records the digits of the conjectured growth constant. The general odd multiplier problem has a separate linear-growth phenomenon studied by Franco and Pomerance [5], [6], [12], [13].

Leen proved the quarter-law $L^{41/20}$ result, certified absolute continuity on $[1/2,0.550024]$, and estimated the one-digit criterion's lower root at $0.208983$, about $2.71\times10^{-4}$ above $\theta_{\mathrm{A}}$. His scalar stopping-time coefficient was $c<7.503325$. A separate adaptive-window certificate on $28{,}697{,}814$ residues modulo $3^{16}$ established $c<7.626913$ with $\Theta_\infty\ge0.56124$ [9], [10].

Tao's Syracuse mixing estimates concern the fair law. El Jaouhari proved its uniform atom estimates and $L^p$ integrability for $1\le p<2$. Ternary localization, the Krasikov–Lagarias ceiling and clock, critical entropy, and linear collision energy provide the surrounding regularity and counting results. Rooted-tree rigidity and dual Minkowski transfer bounds concern different properties of the same affine systems [8], [11], [14], [15], [16], [17], [18], [19], [20].

## 2. Generating functions and Haar-almost-everywhere tree growth

**Theorem 1.** Let $m\ge3$ be odd, let $b$ be an odd integer coprime to $m$, and let $a\in\mathbb Z_m^\times$. Fix integer costs $\alpha\ge1$ and $\beta\ge0$. Define $C_d^{(m,b;\alpha,\beta)}(a)$ by counting all words of weight $d$ that consist of zero or more inverse odd branches $x\mapsto(x-b)/m$, each preceded by at least one doubling, followed by any number of doublings. Each doubling costs $\alpha$, each odd branch costs $\beta$, and every intermediate quotient must be $m$-adically integral. Let $W_j^{(m;\theta)}$ be the $m$-adic cylinder density of $\sum_{i\ge1}m^{i-1}2^{-L_i}$ with independent gaps of parameter $\theta$.

1. For real $0<z<1$, the generating function of $C_d^{(m,b;\alpha,\beta)}$ equals the tilted cylinder series in (1), with equality in the extended nonnegative reals. For an integer periodic root of the shortcut $3x\pm1$ map or the unshortened $3x+1$ map, its first-hit counts are the formal all-leaf counts minus their shift by the period. At $1$ this applies to $N_d(1)$ and $\mathrm{A005186}(d)$, the respective counts of positive integers first reaching $1$ in exactly $d$ steps.
2. Every finite Radon solution of $(*)$ supported on $\mathbb Z_3^\times$ is a scalar multiple of $\mu_{1/4}$. The Applegate–Lagarias normalization of the density is $W_\infty=(2/3) f_{1/4}$, positive Haar-a.e. on the units.
3. Use $(m,b)=(3,1)$ and costs $(1,0)$ for the shortcut unit-leaf count, which retains only words ending in units. Use costs $(1,1)$ and no leaf restriction for the unshortened odd-tag count. For Haar-almost every $a\in\mathbb Z_3^\times$, the formal shortcut unit-leaf count $N_d(a)$ has $d$-th-root limit $4/3$ and positive normalized Cesàro limit $(2/3)f_{1/4}(a)$. The formal odd-tag unshortened all-leaf count $\mathrm{A005186}_a(d)$ has $d$-th-root limit $(3+\sqrt{21})/6$ and positive normalized Cesàro limit $f_{\theta_{\mathrm{A}}}(a)/(1+\theta_{\mathrm{A}})$. Counting only unit leaves in the latter gives Cesàro limit $(2/3) f_{\theta_{\mathrm{A}}}(a)/(1+\theta_{\mathrm{A}})$ with the same growth base. For each fixed $y>0$ with $y/(3+y)\in[0.017574,0.552695]$, weighting the shortcut unit leaves by $y$ per odd branch gives base $1+y/3$ and Cesàro limit $(2/3) f_{y/(3+y)}(a)$. In all cases normalized Cesàro limits mean averages over $0\le d<D$ after division by the stated base to the power $d$.

**Words and generating functions.** The accumulated odd-branch numerator after $j$ gaps is $2^{L_j}a-b\sum_{i=1}^j m^{i-1}2^{L_j-L_i}$. Divisibility by $m^j$ is equivalent to the cylinder membership of $b^{-1}a$ in the prefix sum. Reducing the congruence modulo each $m^i$ gives every preceding integrality condition. At $\theta=1-z^\alpha$, the gap-word probability is $(1-z^\alpha)^j z^{\alpha(L_j-j)}$. Multiplying that probability by $z^{(\alpha+\beta)j}/(1-z^\alpha)^j$ inserts exactly the cost of the word. Free terminal doublings give $1/(1-z^\alpha)$, so summing gives
$$
(1-z^\alpha)\sum_{d\ge0} C_d^{(m,b;\alpha,\beta)}(a)z^d
=\sum_{j\ge0}\left(\frac{z^{\alpha+\beta}}{m(1-z^\alpha)}\right)^j
 W_j^{(m;1-z^\alpha)}(b^{-1}a).\tag{1}
$$
The shortcut identifies a gap of $g$ with $g-1$ even inverse steps and one shortcut odd inverse step. For an odd-tag unshortened root the same gap is $g$ doublings and one odd inverse step. Each odd inverse step returns an odd value, so the next gap has the same requirement. These correspond to costs $(1,0)$ and $(1,1)$. A factor $y^j$ inserts the odd-branch weight. The two unweighted critical values of $z$ solve $z^{1+\beta}=3(1-z)$. They are $3/4$ and $(\sqrt{21}-3)/2$, respectively. The unshortened inverse base is $(3+\sqrt{21})/6\approx1.26376262$.

At a periodic root with period $P$, any depth-$d$ path with an earlier return to the root starts, in inverse order, with the unique period-$P$ cycle word. Forward determinism gives this prefix and puts the most recent repetition exactly $P$ inverse edges from the start. Appending any unrestricted depth-$(d-P)$ path to it recovers precisely the paths excluded from first-hit counting. For the stated positive maps the unrestricted integer paths stay positive and have the parity tags used by (1). Thus if $a_d$ denotes the formal all-leaf count, the first-hit generating function is $(1-z^P)\sum_d a_dz^d$. The shortcut root $1$ has $P=2$, and the unshortened root $1$ has $P=3$. The discussion at r/collatz/post/120, by orbit_lattice and fourier_wren, recorded the unshortened identity $N_k=a_k-a_{k-3}$ in its notation and empirical recurrence checks through order $14$. For shortcut $3x-1$ the positive cycles through $1$, $5$ and $17$ have periods $1$, $3$ and $11$. The same subtraction applies with $b=-1$. At each root the resulting series has the factor $1+z+\cdots+z^{P-1}$ multiplying the right-hand side of (1).

For a length-$j$ gap word the next residue of the translated tail has probabilities $(0,q/(1+q),1/(1+q))$ or its reversal in the two unit digits, according to the parity of $L_j$. Translation on the final ternary digit is cyclic. A circulant with first row $(0,v,w)$ has determinant $v^3+w^3$. Substitution gives $(1-\theta+\theta^2)/(2-\theta)^2$, equal to $13/49$ at $\theta=1/4$.

**The distributional equation.** Extend the measure by zero outside the units. Let $R(x)=x/2$ and $A(x)=(1+3x)/2$. Change of variables with Haar Jacobians $1$ and $1/3$ turns $(*)$ into the following five steps.

1. The Radon formulation is $\nu=(3/4)R_*\nu+(1/4)A_*\nu$. A source outside the units has zero measure, which implements the two admissible residue classes of the odd inverse term.
2. Iterating the rotation part yields the stationary equation $\nu=\sum_{g\ge1}(1/4)(3/4)^{g-1}(R^{g-1}A)_*\nu$. The remaining measure has norm at most $(3/4)^j\|\nu\|$ after $j$ iterations.
3. On a character of conductor $3^n$, the Fourier transform of $R_*\nu$ permutes the conductor shell. The transform of $A_*\nu$ is the value on a character of conductor at most $3^{n-1}$ times a phase. Thus the shell equation has left factor $I-(3/4)U$, where $U$ is a permutation, and this factor has inverse $\sum_{j\ge0}(3/4)^jU^j$.
4. Induction from the total mass fixes all finite Fourier transforms. Finite Fourier inversion fixes every cylinder mass, and residue cylinders determine finite Radon measures. The gap series gives a stationary probability, so the full solution space is its scalar span. This proof works at general geometric $\theta$ with rotation weight $q$.
5. Theorem 2 gives a density on the stated parameter interval. The zero set within the units is forward invariant, up to null sets, under $x\mapsto2x$ because $f_\theta(x)\ge q f_\theta(2x)$. This rotation preserves Haar measure, hence invariance holds in both directions. It acts transitively on units at every finite level, so the conditional expectations of an invariant indicator at every level are constant. Martingale convergence gives ergodicity and the zero set has measure zero since $f_\theta$ has total mass one. The mean-one normalization on unit Haar gives $W_\infty=(2/3)f_{1/4}$.

**Cesàro limits.** Write $z_*$ for the critical value and $Q(z)=y z^{1+\beta}/(3(1-z))$, taking $y=1$ for unweighted counts. In the all-leaf case the Abelian proof begins by comparing the $j$-gap product laws at $1-z$ and $1-z_*$. The gap divergence is
$$
\log\frac{1-z}{1-z_*}+\frac{z}{1-z}\log\frac{z}{z_*}.
$$
It and its first derivative vanish at $z_*$, and its second derivative is bounded near $z_*$. Pinsker's inequality and projection to cylinders therefore give $\|W_j^{(1-z)}-W_j^{(1-z_*)}\|_1\le C|z-z_*|\sqrt j$. For $z<z_*$, weighting by $(1-Q(z))Q(z)^j$ gives $O(\sqrt{z_*-z})$ in $L^1$, since a geometric variable of ratio $Q$ has expected square root at most $\sqrt{Q/(1-Q)}$. At $z_i=z_*-i^{-4}$ for sufficiently large $i$, these errors are summable. Tonelli gives convergence to zero almost everywhere along this sequence. With the tilt fixed, $W_j$ converges to $f_{1-z_*}$ a.e. by the density martingale theorem, so its geometric averages have the same limit. By (1), $(1-z/z_*)\sum_d C_d(a)z^d$ thus tends along $z_i$ to $f_{1-z_*}(a)/[(1-z_*)z_*Q'(z_*)]$. The series has nonnegative coefficients and $1-z_{i+1}/z_*$ divided by $1-z_i/z_*$ tends to one. Bracketing between consecutive $z_i$ gives the full Abel limit. The power-series form of Karamata's theorem gives the corresponding positive Cesàro limit. The denominator is $1$ for shortcut and $2-z_*$ for unshortened counts.

For unit leaves one can apply the pointwise ergodic theorem to densities. For shortcut with branch weight $y$, the normalized counting operator on Haar densities of the units is
$$
Vg=z_*R_*g+\frac{z_* y}{3}A_*g,
$$
where pushforwards stand for their Haar densities. Its coefficients add to one. The normalized count at depth $d$ is $V^d\mathbf1_{\mathbb Z_3^\times}$. Conjugation by $f_{1-z_*}$ gives a positive contraction preserving both the constant one and integration on $L^1(\mu_{1-z_*})$. The pointwise ergodic theorem for such operators gives the Cesàro limit as an invariant function. A nonconstant invariant integrable function would give a nonproportional finite signed invariant measure. The Fourier argument above excludes this, and preservation of the integral fixes the limit to $2/3$ in the conjugated space.

For unshortened unit counts let $g_O,g_E$ denote the odd and even tag densities. With $A_{\mathrm{odd}}(x)=1+3x$, the normalized operator sends the pair to $(z_*R_*g_E,\,z_*R_*g_E+(z_*/3)(A_{\mathrm{odd}})_*g_O)$. It preserves the sum of the integrals with weights $(z_*/3,1)$, since $z_*+z_*^2/3=1$. Invariance forces $g_E=g_O+(z_*/3)(A_{\mathrm{odd}})_*g_O$ and hence $g_O=z_*R_*g_O+(z_*^2/3)A_*g_O$. The unique positive invariant pair with odd component of integral one has odd component $f_{\theta_{\mathrm{A}}}$ and even component of integral $1/z_*$. Conjugation by this invariant pair on the two tagged copies gives the same ergodic theorem. The invariant multiple for initial indicators of the units is $(2/3)(1+z_*/3)/(z_*/3+1/z_*)=(2/3)/(2-z_*)$.

All these counts are nondecreasing in $d$ by extension with a doubling. If normalized averages tend to $C>0$ at base $\lambda>1$, the sum over depths between $\lfloor(1-\varepsilon)d\rfloor$ and $d$ is asymptotic to $C\varepsilon d$. Some term in the window has normalized count bounded below by $C/2$ for all large $d$. Monotonicity transfers the lower bound to depth $d$, and the full normalized sum gives an $O(d\lambda^d)$ upper bound. Letting $\varepsilon\downarrow0$ proves the claimed growth rates.

The same bivariate identity gives the local large-deviation rate for the odd-step fraction of a uniform shortcut unit leaf. If $R_d$ is the number of odd steps, the limit of $d^{-1}\log\mathbb E e^{tR_d}$ is $\log((3+e^t)/4)$ whenever the tilted parameter $e^t/(3+e^t)$ is interior to the certified interval. The root set can be chosen simultaneously by intersecting the full-measure events for rational $t$ and using the $1$-Lipschitz bound on normalized log moment functions, which follows from $0\le R_d\le d$. For a target fraction $\eta$ in that interval choose the unique $t$ with $\eta=e^t/(3+e^t)$. Under the measure tilted by $e^{tR_d}$, applying the exponential Markov bound with parameters of both signs near zero shows that the probability of a fixed neighborhood of $\eta$ tends to one exponentially. Indeed the derivative of the shifted log moment function at zero is $\eta$. Undoing the tilt on that neighborhood gives a lower exponential rate $\log((3+e^t)/4)-t\eta-|t|\varepsilon$ for a neighborhood of radius $\varepsilon$. Applying exponential Markov under the original law gives the upper rate with $+|t|\varepsilon$. As $\varepsilon\downarrow0$ this gives the Bernoulli relative-entropy rate at $\eta$ with reference parameter $1/4$.

**The specific root.** The unshortened root-$1$ cycle factor and the all-leaf Abel normalization combine algebraically to $(1-z_*^3)/(2-z_*)=5-\sqrt{21}$. Applied to the level-$11$ cylinder density at $1$, this gives the numerical comparison near $0.6546$ with Merlini and Sala's empirical $0.6545$. The identity would identify the first-hit Cesàro prefactor if the corresponding root-$1$ Abel limit were proved. The value of an almost-everywhere density at the single point $1$ is undetermined by its $L^5$ class, and the pointwise growth limit there remains open. [6]

## 3. Buffered primitive-spectrum contraction

**Theorem 2.** Let $P_G$ be a law on the positive integer gaps of finite mean $\bar g$, with support differences of greatest common divisor one. Let $\nu$ be the $3$-adic law of $\sum_{j\ge1}3^{j-1}2^{-L_j}$ for independent gaps of law $P_G$. Assume that its unit child-density ratios have a uniform positive floor. Put $c_*=\bar g\log2/\log3$ and $\Delta=\operatorname{Ent}(P_G)-\log3$.

1. For $c_*>1$, if
   $$
   \log3\int_1^{c_*}\left[1-\left(\frac{t-1}{t}\right)^\kappa\right]dt<\Delta ,
   $$
   then its one-digit chi-square information at level $n$ is $O(n^{-\kappa})$. The limiting integrand attains the universal concave-envelope floor, also for normalized $L^\sigma$ Fourier energies for each $\sigma\ge1$.
2. For geometric gaps the law has a density in $L^{1+\varepsilon(\theta)}(m_3)$ with $\varepsilon(\theta)>0$ throughout $[8787/500000,110539/200000]=[0.017574,0.552695]$. Gaps truncated at any $M\ge6$ with weights proportional to $(61/100)^{g-1}$ also give absolutely continuous laws.
3. For the positive-integer shortcut map, let $\tau(v)$ be the first time the orbit of $v$ reaches $1$, with value $+\infty$ if it never reaches $1$. For each $c<7.53275718$, every sufficiently large octave $[X,2X)$ contains at least $X^e$ integers with $c\log v\le \tau(v)<\infty$, for some $e>0$.
4. Among odd multipliers $m\ge3$, only $m=3$ admits an independent gap law passing the optimal concave-envelope criterion with $\kappa\ge1$ in the domain $\bar g\log2>\log m$. For a prime multiplier with $2$ primitive modulo its square the method gives some $\kappa\in(0,1)$ throughout the strict entropy-surplus range.

**Conditional Fourier energy.** Fix a block length $B\ge1$. Given $X\bmod 3^{h-1}=w$, let $P_w$ be the law of the next $B$ digits, read as an element of $\mathbb Z/3^B\mathbb Z$. For a frequency $\xi$ put $\mathcal I_h^\nu(\xi)=\sum_w\nu(w)|\widehat P_w(\xi)|^2$. Write $\widetilde J_h^{(B)}$ for the sum over the $2\cdot3^{B-1}$ unit frequencies and $\widetilde k^{(B)}(P)$ for the normalized sum for a single block distribution. Let $J_n=\widetilde J_n^{(1)}$, so $I_n=J_{n+1}$ is the information added after depth $n$.

Mixtures decrease $\mathcal I_h$ relative to their weighted components by conditional Jensen. For independent $X,Y$, condition on both of their low residues. The next block of $X+Y$ is the sum of their two independent blocks plus the deterministic carry. The Fourier coefficient factors with an extra unit-modulus phase. Averaging over the pairs consistent with the low residue of $X+Y$ and applying Jensen gives
$$
\mathcal I_h^{X+Y}(\xi)\le\mathcal I_h^X(\xi)\mathcal I_h^Y(\xi).
$$
If $u$ is a unit, $\mathcal I_h^{v+3^j uX}(\xi)=\mathcal I_{h-j}^X(u\xi)$ for $h>j$. Indeed the low residue determines that of $X$, and its carry contributes only a phase. In the stationary mixture $2^{-G}(1+3X)$, these identities give $\widetilde J_{h+1}^{(B)}\le\widetilde J_h^{(B)}$ since multiplication by a unit permutes the sum.

Let $Y_r=\sum_{j=1}^r3^{j-1}2^{-L_j}$. After the first $r$ gaps use $s$ independent buffer gaps with total $L_s'$. Conditional on $L_r$ and the entire buffer word, the remaining law is an independent sum of $Y_r$ and a translate of $3^{r+s}2^{-L_r-L_s'}X$. Put $T_B=2\cdot3^{B-1}$ and $c_B(s)=T_B\max_j\mathbb P(L_s'\equiv j\bmod T_B)$. The order of $2$ modulo $3$ is two, and $v_3(2^{2u}-1)=1+v_3(u)$ by the binomial expansion at $4$. Therefore as $L_s'$ traverses its residue classes it rotates each primitive frequency through all such frequencies once. Bounding each class probability by $c_B(s)/T_B$ in the previous product bound and summing gives
$$
\widetilde J_h^{(B)}\le c_B(s)\,\widetilde k_{r,h}^{(B)}\,\widetilde J_{h-r-s}^{(B)},
$$
where $\widetilde k_{r,h}^{(B)}$ is the expected block energy of $Y_r$ conditional on $(L_r,Y_r\bmod 3^{h-1})$. Nontrivial characters of the buffer group have gap expectation of modulus strictly smaller than one, because equality forces the character to be constant on all support differences. Fourier inversion gives $c_B(s)-1=O(\rho^s)$ for some $\rho<1$.

**Entropy envelopes and their limit.** For a single block distribution, let $w_j$ be the marginal on the lower $B-1$ digits, and let $P_j$ be the conditional last digit. Subtracting nonprimitive from full Parseval gives
$$
\widetilde k^{(B)}(P)=\sum_j w_j^2\left(3\sum_i P_j(i)^2-1\right)/2\le\max_j w_j .
$$
Group the largest marginal atom apart. Its binary entropy is at most $\log2$, and the other marginal atoms contribute at most $(1-\max_jw_j)(B-1)\log3$. The last-digit entropy is at most $\log3$. Consequently
$$
\frac{\operatorname{Ent}(P)}{B}
\le (1-\widetilde k^{(B)}(P))\log3+
 \frac{\log2+\widetilde k^{(B)}(P)\log3}{B}
\le (1-\widetilde k^{(B)}(P))\log3+\frac{\log6}{B}.
$$
The same argument at $B=1$ uses the trivial marginal. A concave envelope must majorize the chord from the uniform law, with energy zero and entropy per digit $\log3$, to a point mass with energy one. This applies to $K_\sigma=T_B^{-1}\sum_{\xi\;\mathrm{unit}}|\widehat P(\xi)|^\sigma$ for all $\sigma\ge1$. For attainment, split the marginal at weight $\delta$ with heavy mass $v$. The normalized Fourier $L^\sigma$ norm of the heavy part is at most $v$. The light subprobability has normalized primitive square energy at most $\delta$ by Parseval. Its $L^\sigma$ norm is at most $\delta^{1/\max(2,\sigma)}$ by Hölder and the pointwise bound one. Minkowski gives $K_\sigma\le K_\sigma^{1/\sigma}\le v+\delta^{1/\max(2,\sigma)}$. Grouping the two parts gives marginal entropy at most $\log2+v\log(1/\delta)+(1-v)(B-1)\log3$. Taking $\delta=e^{-\sqrt B}$ yields $(1-K_\sigma)\log3+o(1)$ uniformly in the input law for each fixed $\sigma$. Conditional Jensen and the carry factorization also hold with $|\cdot|^\sigma$, so this is the sharp floor for the same class of envelope arguments for every such exponent.

For the square-energy consumer, Parseval expresses $\widetilde J_h^{(B)}$ as $J_{h+B-1}$ with each parent term multiplied by $3^{B-1}\nu(y\mid y\bmod3^{h-1})$. If $h\ge2$, every parent of positive mass is a unit, so iterating the child floor $a_*$ gives $J_{h+B-1}\le a_*^{-(B-1)}\widetilde J_h^{(B)}$. Splitting the gap series at level $n-\ell$ shows that the next-digit law at a cylinder of level $n\ge\ell$ is a mixture of permutations of next-digit laws at depth $\ell$. The conditional low residue inside each prefix fixes the tail's depth-$\ell$ cylinder. In particular, one can use a depth-$\ell$ child floor whenever $h-1\ge\ell$.

**Decoding and logarithmic averaging.** Given $r,L_r$ and the integer $2^{L_r}Y_r$, recover the last gap by removing $3^{r-1}$ and taking the valuation at two. The remaining integer after dividing by the resulting power of two decodes the preceding gaps in the same way, with $g_1$ fixed by the total. Fix $c>c_*$. The strong law implies that the real prefix sums $Y_r$ are bounded almost surely, since $\bar g\log2>\log3$. With probability tending to one, $2^{L_r}Y_r<3^{\lfloor cr\rfloor}$, hence the residue of $Y_r$ and the total decode the word. On the exceptional event at most $2^{L_r}$ words share that total. The loss in conditional entropy is bounded by $\log2+\log2\,\mathbb E[L_r\mathbf1_{\rm exceptional}]$, which is $o(r)$ by uniform integrability of $L_r/r$. The total has entropy at most $\log(1+r\bar g)+1$ by the maximum entropy bound at fixed mean. The digit chain rule, after discarding the first $r$ digits, therefore leaves at least $r\Delta-o(r)$ entropy. For the buffered block row put $j=r+s$. Summing block entropies divided by $B$ over $j<h\le\lfloor cr\rfloor-B+1$ omits at most $s+2B$ digits relative to that entropy surplus, and replacing $r\Delta$ by $j\Delta$ costs another $s\Delta$.

For fixed buffer and block size let $E_B(K)$ be a decreasing concave entropy majorant per digit. The product inequality gives a row upper estimate with $G(x)=E_B(e^{-x}/c_B(s))$. For the affine envelope, and for the finite envelopes used below, this is concave and nondecreasing. More generally, a minimum of affine functions with nonpositive slope in $K$ gives this property. Extend the summation to $\lfloor cj\rfloor$ by nonnegativity. With $F(n)=\log(\widetilde J_k/\widetilde J_{\max(n,k)})$ and $T(t)=\log(t/(t-1))$, the row after division by $j$ is bounded above by
$$
\int_1^c G\big(F(\lceil tj\rceil)-F(\lceil(t-1)j\rceil)\big)\,dt+
\frac{(k-1)\log3}{j},
$$
using $E_B\le\log3$ by intersection with the constant envelope. Zero energies give the result by monotonicity, so these logarithms can be taken positive on the required domain. Average over $R_0\le j\le\lfloor n/c\rfloor$ with weights $1/(j\mathcal H)$ and $\mathcal H=\sum_j1/j$. Each increment $F(v)-F(v-1)$ is counted only for $(v-1)/t<j\le(v-1)/(t-1)$, where the sum of $1/j$ is at most $T(t)+1/R_0$ by integral comparison. Jensen gives an averaged integrand bounded by $G((T(t)+1/R_0)F(n)/\mathcal H)$. If $F(n)\le\kappa\mathcal H$, the integral is at most $\int_1^cG(\kappa T(t)+\kappa/R_0)dt$. When this upper bound and the averaged errors are below $\Delta$, the supposition is impossible. Since $\mathcal H\ge\log(n/(cR_0))$, the resulting bound is $\widetilde J_n\le\widetilde J_k(cR_0/n)^\kappa$. To apply it asymptotically choose $c$ just above $c_*$, take $B$ large, then $s$ large with $B$ fixed, and finally $R_0$ large. The displayed strict criterion leaves room for all four choices by bounded convergence and the entropy row estimate.

**Geometric laws.** Conditional on gap parity, write $G=J+2H_0$ with $J$ equal to one or two and $H_0$ independent of $J$ with weights $(1-q^2)q^{2i}$. Modulo nine, $1+3X=4^{C}$ with $C$ the first ternary digit of $X$. The conditional second digit is a permutation of $C-H_0$ modulo three. The three probabilities have numerators $q^3(1+q)$, $q(1+q)$, and $1+q^5$, with denominator $(1+q)(1+q^2+q^4)$. Thus the first has the smallest probability and the larger remaining one switches when $(1+q^5)-(q+q^2)=(1-q^2)(1-q-q^3)$ vanishes. The cubic is strictly decreasing on the unit interval and its unique root is $q_{\rm cap}\approx0.682328$. The child floor is $a_*=3q^3/(1+q^2+q^4)$ and the cap is three times the larger probability. Summing three times the squared probabilities and subtracting one gives $J_2=2\theta^2(1-\theta+\theta^2)/(1+q^2+q^4)$.

The integral at $\kappa=1$ is $\log3\log c_*$, with $c_*(\theta)=\log2/(\theta\log3)$ and $\Delta(\theta)=H(\theta)/\theta-\log3$. Write $D=\Delta-\log3\log c_*$. Then $\theta^2 D'=\log(1-\theta)+\theta\log3$. The numerator is strictly concave, has positive slope at zero, and is negative at $1/2$. Its unique interior zero lies in $(0.173,0.174)$ by the rational log bounds. Consequently the two strictly positive endpoint tests cover the full closed interval in the statement. Two further sign tests locate the exact criterion roots in $[17573/1000000,8787/500000]$ and $[110539/200000,69087/125000]$. At $\theta_{\mathrm{A}}$ a direct finite-block witness uses $B=19$, $\kappa=1$, and $c=3023/1000>c_*(\theta_{\mathrm{A}})$. Integration of the sharper affine bound gives
$$
\frac{18}{19}\log3\log c+\frac{c-1}{19}\log6<\Delta(\theta_{\mathrm{A}}).
$$
The inequality has strict rational interval separation in Appendix B. A finite buffer sufficiently close to uniform preserves the inequality. The same integrals give the larger exponents in Appendix B. The lower endpoint $0.017574$ is $11.89$ times closer to zero than the earlier lower root rounded to $0.208983$.

A strict margin at one gives some $\kappa>1$. The relative entropy increments of the cylinder martingale are bounded by $J_n$ via $x\log x-x+1\le(x-1)^2$. Summability bounds $\int W_n\log W_n\,dm_3$ uniformly, so uniform integrability and martingale convergence give a density of finite entropy. The geometric conditional laws on the two unit cylinders are affine copies, since conditional on $J$ the remaining law is $4^{-H_0}(1+3X)$. Their common normalized relative entropy is $Q=\int f\log f\,dm_3-\int W_1\log W_1\,dm_3$. The conditional mixture argument extends this entropy cap and the child cap to every deeper cylinder. Stopping when the density first exceeds $\Lambda=e^{2Q+2}$ times its current value gives density mass at most $Q/(\log\Lambda-1)<1/2$ on the stop set, by binary relative entropy. The overshoot is at most $b_*\Lambda$ with $b_*$ the child cap. Iterating gives a finite moment for $\varepsilon(\theta)=\log2/(4Q+4+2\log b_*)$ by the geometric-series argument in Section 4.

**Integer stopping times, bounded gaps and other multipliers.** By the absolute-continuity speed theorem, Theorem 7.1 of [10], $\Theta_\infty\ge110539/200000$. Its transfer theorem and coefficient corollary give every coefficient below $2[1+(\theta-1/2)\log3/\log2]/\log(4/3)$ at this endpoint, on actual positive integers in every sufficiently large octave. The exact bracket in Appendix B lies above $7.53275718$. The separate wider adaptive-window result remains $c<7.626913$. [10]

For the truncated geometric law set $v=61/100$. Its positive child floor at $M=6$ follows from the two mod-nine convolution rows. Increasing $M$ retains the support of both strictly positive mod-nine convolution witnesses. Write $w=v^M/(1+\cdots+v^M)$ for the weight of the new atom at $M+1$. If $H_M$ and $\bar g_M$ are entropy and mean, the changes are $H_{M+1}-H_M=H(w)-wH_M$ and $\bar g_{M+1}-\bar g_M=w(M+1-\bar g_M)$. Use $H_M\le H_\infty$, $H(w)\ge w[\log(1/w)+1-w]$, $\bar g_M\ge\bar g_6$ and $\log(1+x)\le x$. The entropy of a truncated law is $\log\sum_{i=0}^{M-1}v^i-(\bar g_M-1)\log v$, which increases to $H_\infty$. Thus the change in the criterion margin divided by $w$ is bounded below by an affine function of $M$, with slope $-\log v-\log3/\bar g_6$ and intercept $\log\sum_{i=0}^6v^i+1-v^6-H_\infty+\log3-\log3/\bar g_6$. Rational log enclosures show that the slope and the affine value at six are positive. The witness at six therefore proves all larger cutoffs.

At fixed mean $1/\theta$, the geometric law maximizes gap entropy by the nonnegativity of relative entropy. For multiplier $m$, the best possible scalar margin at exponent one is $H(\theta)/\theta-\log m-\log m\log(\log2/(\theta\log m))$. Its derivative has sign $\log(1-\theta)+\theta\log m$. For $m\ge5$ the contracting endpoint $\theta_0=\log2/\log m$ is below one half. The derivative numerator is strictly concave, zero at zero and positive at $\theta_0$ since its value there is $\log(2(1-\theta_0))$. The margin therefore increases up to a strictly negative endpoint, $(H(\theta_0)-\log2)/\theta_0$. The positive margin for three proves uniqueness. For a prime multiplier with primitive root two modulo the square, the same primitive rotation, Parseval and entropy arguments work in its digit base. In the entropy-surplus range the mean obeys $\bar g\log2\ge\operatorname{Ent}(P_G)>\log m$ by relative entropy against the fair gaps. The gap law assigns positive weights to all rotation classes, giving a positive child floor. The integral tends to zero as $\kappa\downarrow0$, giving a positive, possibly nonsummable exponent, and $J_n\to0$ implies normalized entropy dimension one by the entropy increment bound.

**Initial-band contraction.** For geometric gaps define $M_n(\theta)$ as the maximum Fourier modulus at conductor $3^n$ and $T_n=2\cdot3^{n-1}$. In the stationary Fourier equation group gap indices by residue modulo $T_{n-1}$. The three phases at conductor $3^n$ are cube-root rotations, and the geometric weights are proportional to $1,x,x^2$ with $x=q^{T_{n-1}}$. The ratio of $|1+x\omega+x^2\omega^2|$ to $1+x+x^2$ is $(1+x+x^2)^{-1/2}$. Therefore, for $n\ge2$,
$$
M_n(\theta)\le (1+q^{T_{n-1}}+q^{2T_{n-1}})^{-1/2}M_{n-1}(\theta).
$$

![The two-endpoint absolute-continuity interval and the six phase ranges](supplement/figures/fig1_buffered_ac_and_six_phase.png)

*Figure 1. The shaded interval certifies $L^{1+\varepsilon(\theta)}$ for some positive exponent at every parameter it contains. Beyond the upper endpoint, up to the entropy threshold, absolute continuity remains open. At the critical entropy threshold the law is singular with entropy dimension one.*

## 4. Depth-sixteen moment bounds

**Theorem 3.** Let $f_\theta$ be the Haar density on $\mathbb Z_3$ of $\sum_{j\ge1}3^{j-1}2^{-L_j}$ with independent geometric gaps of parameter $\theta$. Multi-stage entropy-tail bounds and cylinder estimates through depth $16$ give the following conclusions.

1. At $\theta=\theta_{\mathrm{A}}=(5-\sqrt{21})/2$, the density is in $L^5(m_3)$ and its norm is at most $297004233/100000000=2.97004233$.
2. At $\theta=1/4$, the density is in $L^{37/10}(m_3)$ and its norm is at most $449478381/100000000=4.49478381$. The same upper bound holds for the $L^3$ and $L^2$ norms by Hölder on Haar probability.
3. At $\theta=1/3$, the density is in $L^{201/100}(m_3)$, with norm at most $2319930249/100000000=23.19930249$, which also bounds its $L^2$ norm.
4. At $\theta=167/500$, the density is in $L^2(m_3)\setminus L^\infty(m_3)$ with $\|f_{167/500}\|_2\le1140713417/50000000=22.81426834$. At this parameter $W_n(-1)\ge(501/500)^n$ for all $n\ge0$.

**Entropy rows without truncating the prefix word.** Set $M_Y=\max(0,\lceil\log_3(Y_r/2)\rceil)$. Then $Y_r\le2\cdot3^{M_Y}$ and $M_Y\le Y_r/2$. Conditional on $(L_r,M_Y)$, the integer numerator decoded in Section 3 has size at most $2^{L_r+1}3^{M_Y}$. Its possible values in a given residue class modulo $3^{\lfloor cr\rfloor}$ number at most $3^{\max(0,\lfloor (L_r+1)\log_3 2\rfloor+M_Y+1-\lfloor cr\rfloor)}$. Taking logarithms bounds the loss by $(L_r\log2-cr\log3)_++(M_Y+2)\log3+\log2$. Furthermore $\mathbb EY_r\le\theta/(1-2\theta)$, by summing a geometric series of ratio $3\theta/(1+\theta)$. Thus the total contribution of $M_Y$ and the additive constant is bounded by
$$
C_Y=\log(1+v_Y)+1+(v_Y+2)\log3+\log2,\qquad v_Y=\frac{\theta}{2(1-2\theta)} .
$$
For $L_r$, add an independent real uniform variable of width one. The coefficient probabilities are constant densities on disjoint intervals, so the differential entropy equals $H(L_r)$. Gaussian maximal entropy at fixed variance bounds it by $(1/2)\log(2\pi e(rq/\theta^2+1/12))$. This yields the entropy row with the error split into the logarithmic part and the overshoot.

**Four bounds inside the logarithmic average.** Here the one-digit function is $G(x)=E_1(e^{-x})$, where $E_1$ is the ternary concave entropy envelope established in [9]. Below energy $1/4$ the envelope is $\log3-(4/3)\log2\,K$. Above that energy it is the entropy of $((1+2\sqrt K)/3,(1-\sqrt K)/3,(1-\sqrt K)/3)$. A stage uses $c,R_0,\kappa,\beta$ and starts at $n\ge ce^\beta R_0$, which ensures $\mathcal H\ge\beta$ in Section 3. Write $a_0=c\log3/\log2>1/\theta$ and let $\lambda_0=a_0\log v_0-\log\mathbb E[v_0^G]$ for $1<v_0<1/q$. The four error bounds have the following derivations.

1. Retain the weights on the entropy loss. With $v_*=q/\theta^2+1/(12R_0)$, its logarithmic part at row $r$ is at most $C_Y+(\log r+1+\log(2\pi v_*))/2$. The sum of $r^{-2}$ is at most $1/(R_0-1)$. Integrating $\log x/x^2$ from $R_0-1$ bounds the logarithmic sum by $(\log R_0+1)/(R_0-1)$. Divide by $\beta$ for the entropy cost.
2. For the overshoot, $(X-u_+)_+\le(X-u_-)^2/(4(u_+-u_-))$ for $u_+>u_-$ by completing a square, with $X=L_r$, $u_-=r/\theta$, $u_+=a_0r$. This gives a constant times $1/((R_0-1)\beta)$ after averaging the row loss. The other bound uses $x_+\le e^{hx}/(eh)$ with $h=\log v_0$, giving $\log2\,e^{-\lambda_0 r}/(e\log v_0)$ before weighting. The weighted sum of $e^{-\lambda_0 r}/r^2$ is bounded by the first term plus the integral from $R_0$. Integration by parts rewrites that integral as $e^{-\lambda_0 R_0}/R_0$ times $\mathbb E[U/(\lambda_0 R_0+U)]$ for $U$ exponential of mean one. Jensen gives the upper bound $e^{-\lambda_0 R_0}/(R_0(1+\lambda_0 R_0))$. Use the smaller overshoot estimate.
3. On the strip $(t-1)r\le k-1$ the anchored logarithm may omit terms, so use $\log3$ there. Outside the strip use Jensen as before. Inside the strip the extra cost above $G(\kappa T(t)+\kappa/R_0)$ is at most $\log3((t-1)/t)^\kappa$. This follows from the chord lower bound for $E_1$. Integrating across the whole strip of width $(k-1)/R_0$ bounds its contribution by $\log3\,((k-1)/R_0)^{\kappa+1}/(\kappa+1)$. The averaged width bound $\log3(k-1)/((R_0-1)\beta)$ is another valid estimate.
4. Concavity gives $G(\kappa T+\kappa/R_0)-G(\kappa T)\le(\kappa/R_0)G'(\kappa T)$. The main integrand decreases with $t$. The derivative increases with $t$ because $G$ is concave and $T$ decreases. Thus left and right rational sums, respectively, bound the main term and this derivative cost. All endpoint log and power values are evaluated outward.

If the sum is below $\Delta$, the contradiction in Section 3 guarantees $J_n\le J_k(cR_0/n)^\kappa$ on the stage range. Eleven independently valid stages may be combined by taking their pointwise minimum and the monotonicity bound $J_n\le J_k$. Summing the finite part in increasing bins uses the left endpoint of the minimum on each bin. On the terminal stage, the integral of $x^{-\kappa}$ from the last cutoff plus its leftmost term bounds the infinite remainder. Appendix C gives the certified multipliers for the retained stage inputs. For $\theta=1/4$ the multiplier is below $59{,}703.04$ compared with the $6.47\times10^6$ scale in [9], a reduction by more than $108$ times. The other two multipliers are near $4{,}100$.

**The buffered entropy envelope for $\theta_{\mathrm{A}}$.** For a block with $B=5$ write $p_j$ for its first-four-digit marginal and $k_j$ for the normalized last-digit square energy. The normalized primitive energy is $\sum_j p_j^2 k_j$. At each dual slope $\lambda\ge0$, the last digit contributes an upper bound $p_j\psi(\lambda p_j)$, where $\psi(v)=\max_{0\le k\le1}(E_1(k)+vk)$. To bound this maximum, take an outward tangent to $E_1$ at a rational square on the curved branch. Adding $vk$ and maximizing the resulting line on the unit interval gives its intercept plus the positive part of the remaining slope. For the linear branch the tangent gives the constant upper bound $\log3$ whenever $v\le(4/3)\log2$.

The resulting dual objective is bounded termwise by $-p\log p+p\psi(\lambda p)$. Subtract a line $\alpha p$ and bound the remaining function above by $\gamma$. On the small-mass region, where $\psi=\log3$, its maximum is at most $3e^{-1-\alpha}$. On each remaining rational grid segment, replace $-p\log p$ by its midpoint tangent, which is an upper bound by concavity. The function $p\psi(\lambda p)$ is convex because it is the maximum over $k$ of $pE_1(k)+\lambda k p^2$. The chord between upper endpoint bounds therefore bounds this function, and the sum of the tangent and chord has its maximum at an endpoint. Summing the per-cell lines yields $\operatorname{Ent}(P)+\lambda\widetilde k^{(5)}(P)\le\alpha+81\gamma$.

One additional line replaces $\widetilde k^{(5)}$ by the collision probability $\sum P_i^2$, which bounds it by primitive Parseval. The largest entropy at fixed collision probability on $N=3^5$ points is achieved by $(x,(1-x)/(N-1),\ldots,(1-x)/(N-1))$ with $1/N\le x\le1$. For an interior collision value, fill any zero by a small $\eta$ and perturb two positive coordinates to preserve the constraints. If the positives coincide, split two by $O(\sqrt\eta)$, with an entropy loss $O(\eta)$, while the new coordinate gains $-\eta\log\eta$. This excludes boundary maximizers. The multiplier equation $\log P_i=\alpha_0+\beta_0P_i$ admits at most two distinct values. If the larger value $x_0$ occurs twice, varying those coordinates oppositely is tangent to both constraints, and the Lagrangian second derivative has the sign of $\log(x_0/y_0)/(x_0-y_0)-1/x_0>0$ with $y_0<x_0$, which excludes a maximum. Uniform and point-mass cases follow at the endpoints. The maximum of entropy plus $\lambda[x^2+(1-x)^2/(N-1)]$ is then bounded on each rational segment by midpoint entropy tangents and a convex quadratic, again checking endpoint values.

Take the minimum of the resulting $28$ block dual lines, the collision line and the affine bound of Section 3. The rotations have exact squared gap-character modulus $\theta^2/(\theta^2+4q\sin^2(\pi u/162))$. Fourier inversion and an outward cosine Taylor bound give $c_5(900)<1.0000108$. For each buffered stage the analogue of the averaged entropy budget uses $j=r+s$, the extra discard charge $(s+2B)\log3+s\Delta$, and the clipped strip width from Section 3. The overshoot estimates use the same Chernoff sum from $r=j-s$ or the bound $\mathbb E[(L_r-r/\theta)_+]\le\sqrt{rq}/(2\theta)$. For the logarithmic entropy term the variance pad uses $r\ge R_0-s$ and $\log r\le\log j$. Evaluating $E_5(e^{-\kappa/R_0}((t-1)/t)^\kappa/c_5(s))$ with $8192$ left endpoints gives an upper sum because the argument increases and the envelope decreases. Both meshes in the supplement certify the same stage start times and hence the same tail multiplier. The resulting primitive anchor at $h=12$ uses cylinders through level $16$.

**Cylinder and relative-entropy estimates.** The stationary equation in mass form is
$$
\nu_n(w)=q\nu_n(2w)+\theta\mathbf1_{w\equiv2\;(\mathrm{mod}\;3)}\nu_{n-1}((2w-1)/3).
$$
The numerator argument is reduced modulo $3^{n-1}$. For a cyclic anchor, truncate the positive geometric series after $t_0$ terms with $2^{60}q^{t_0}<1$. Rounding the mass recursion down gives anchor error at most the incoming uniform error plus $1+1/\theta$ ticks. Traversing the unit orbit backwards preserves a padded error $e$ as soon as $e\theta$ pays the incoming error times $\theta$ and one rounding tick. For an algebraic tilt, bound the two positive coefficients separately using the adjacent dyadics for $\theta$ and $q$. This preserves the lower sweep and pays both the rounding and the omitted coefficient in the uniform error. A second sweep rounded upward supplies interval endpoints when both sides are needed. Shallow independent rational solutions confirm the directed enclosures.

On a parent cylinder with normalized density ratio $u$, the entropy increment integrand is $u\log u-u+1$. Its ratio to $(u-1)^2$ equals $\int_0^1(1-t)/(1+t(u-1))\,dt$, decreasing in $u>0$. Thus a uniform child floor supplies the exact smaller Taylor coefficient used beyond the finite relative-entropy sums. To apply the consumer to the buffered tail, for $J_{h+4}$ use the product of the four intermediate child floors. Beyond the first two corrected terms all four depths are at least $14$. The excess from the two earlier products relative to $(a^{(14)})^{-4}$ is at most one additional copy of the $h=12$ anchor. Monotonicity pays it with that term of the buffered tail estimate. For each residue of depth two use the explicit finite conditional entropy increments plus the full upper bound for the remaining tail, divided by that cylinder's lower mass. This gives $Q_2\le322676908501016381/39062500000000000000$ for $\theta_{\mathrm{A}}$. In the other laws the same computation uses $J_{16}$, its one-digit tail and the local caps in Appendix C.

**From entropy to moments.** On any unit cylinder of depth at least the anchor, normalize its Haar and density masses to one. Stop the cylinder martingale at the first relative density above $\Lambda>1$. If $t$ denotes density mass of the stopping set and $u$ its Haar mass, then $u\le t/\Lambda$. Binary relative entropy and data processing bound the local entropy from below by
$$
t\log\Lambda+(1-t)\log\frac{1-t}{1-t/\Lambda}.
$$
For fixed $\Lambda$ its derivative in $t$ is $\log x-1+1/x>0$ with $x=(\Lambda-t)/(1-t)>1$. An upper local entropy bound and a strictly larger binary divergence at $\tau_0$ imply $t<\tau_0$. Overshoot is at most $b_*\Lambda$. Restarting inside each stopped cylinder gives mass of the $j$-th stop at most $\tau_0^j$. On the part with exactly $j$ stops the limiting relative density is at most $(b_*\Lambda)^{j+1}$. The union of infinite stops has density mass zero, so for $p>1$ the conditional $p$-th moment is at most $(b_*\Lambda)^{p-1}/(1-\tau_0(b_*\Lambda)^{p-1})$ whenever the denominator is positive. Multiplication by the anchor density to the $p$-th power and Haar cylinder mass, followed by summation, gives the global bound. The rational threshold comparisons and directed $p$-th roots give the four constants stated above. The single gap $G=1$ maps $-1$ to itself with contribution $3\theta$ to density per digit. This gives the asserted exponential lower bound and rules out an essentially bounded density at $167/500$.

![Depth-sixteen moment bounds and multiplier uniqueness for the scalar criterion](supplement/figures/fig2_lp_tail_and_uniqueness.png)

*Figure 2. The top panel gives depth-$16$ norm upper bounds for the four displayed tilts and exponents. The lower left panel shows the drop in the quarter-law entropy-tail multiplier from $6.47\times10^6$ to below $59{,}703.04$. The lower right panel shows that the odd multiplier $m=3$ alone passes the concave-envelope criterion at $\kappa\ge1$ in the contracting domain.*

## 5. All-point dimensions, growth bounds, and recurrences

**Theorem 4.** For $0<\theta<1$, let $\mu_\theta$ be the law of the geometric gap series $\sum_{j\ge1}3^{j-1}2^{-L_j}$ and let $a^{(n_0)},b^{(n_0)}$ be the minimum and maximum of the three child-to-parent density ratios over the unit cylinders at depth $n_0\ge1$. Define the lower and upper local dimensions at $x$ as the liminf and limsup of $-\log\mu_\theta(x+3^n\mathbb Z_3)/(n\log3)$. For the shortcut map $T(x)=x/2$ on evens and $T(x)=(3x+1)/2$ on odds, count unit leaves at depth $d$ of its formal inverse tree at $a\in\mathbb Z_3^\times$. For the unshortened map with odd branch $3x+1$, count all formal inverse leaves at depth $d$ at an odd-tagged unit root. For positive-integer first-hit counts at root $1$, count all positive integers reaching $1$ for the first time at depth $d$ in the respective map, denoting these counts by $N_d(1)$ and $\mathrm{A005186}(d)$.

1. At every unit $x$, with no absolute-continuity hypothesis,
   $$
   1-\log_3 b^{(n_0)}\le\underline d_{\mu_\theta}(x)\le\overline d_{\mu_\theta}(x)\le1+\log_3(1/a^{(n_0)}).
   $$
   The depth-$14$ outward intervals at $\theta_{\mathrm{A}},1/4,1/3$ are, respectively, $[0.999647799434,1.000384247062]$, $[0.997044427605,1.003871087030]$, and $[0.940981368956,1.103651959387]$. The bounds collapse uniformly to $1\pm O(\theta)$ as $\theta\downarrow0$.
2. The limsup of the $d$-th roots of the formal unshortened counts and of $\mathrm{A005186}(d)$ lies in $[100000/79133,800/633]$, certified at depth $15$ by density ratios. All formal unit roots, and the positive-integer first-hit counts at $1$, have their exponential liminf and limsup in $[1332889/1000000,10671/8000]=[1.332889,1.333875]$ for the shortcut and $[631841/500000,315961/250000]$ for the unshortened map, using Bellman level $k=12$.
3. The shortcut unit counts and unshortened all-leaf counts are non-C-finite at Haar-almost every unit root. The two all-root intervals contain no positive weak Perron algebraic integer of degree at most five. In particular neither $N_d(1)$ nor $\mathrm{A005186}(d)$ satisfies a constant-coefficient linear recurrence of order at most five.

**Child ratios and local dimension.** The stationary mixture of affine gap prefixes at length $n-n_0$ has a tail on level $n_0$ whenever we condition on the first $n$ digits. Each component's conditional child law is the image of a depth-$n_0$ child law by a digit permutation. The posterior law is their convex mixture. The child-density ratios are therefore in $[a^{(n_0)},b^{(n_0)}]$ at every deeper cylinder, including those centered at $1$. Iterating the two ratio bounds starting at depth $n_0$ and taking negative log masses proves the pointwise inequalities.

In the small-tilt branch $q\ge q_{\rm cap}$ write $D_0=1+q^2+q^4$, $U_0=q^3+q^2+2q-1$, and $V_0=1+q+2q^2-q^3$. Then $b^{(1)}-1=\theta U_0/D_0$ and $1-a^{(1)}=\theta V_0/D_0$. The polynomial $U_0$ is positive there since it is increasing and already positive at $17/25$. Also $D_0-U_0=(1-q)(2-q^3)>0$. For the lower ratio $3D_0-2V_0=1-2q-q^2+2q^3+3q^4$ is positive on $[17/25,1]$. Its Bernstein coefficients on that interval are all positive, as checked by the binomial formula in the supplement. Since $V_0>0$, this proves $1-(3/2)\theta<a^{(1)}<1<b^{(1)}<1+\theta$. Logarithms give the uniform small-tilt bounds. The depth-$14$ ratios are maxima and minima of outward mass-box quotients from the cyclic sweeps described in Section 4. For the algebraic tilt the lower and upper sweeps treat the uncertain coefficients separately, so the stated interval holds at the exact parameter.

**Limsup without Bellman iteration.** For an odd-tagged root the factor on the right-hand side of (1) is $z^2/[3(1-z)]$. At $z_1=633/800$ its product with $b^{(15)}(1-z_1)$ is strictly below one. The series therefore converges there by the uniform child ratio. At $z_2=79133/100000$ the product with $a^{(15)}(1-z_2)$ is strictly above one, so the terms fail to tend to zero. The factors for first-hit cycle deletion are positive and finite at both test points. Cauchy–Hadamard gives
$$
\limsup_{d\to\infty}\mathrm{A005186}(d)^{1/d}
\in\left[\frac{100000}{79133},\frac{800}{633}\right]
\subset[1.263695297789,1.263823064771].
$$
Its width is below $0.000128$, compared with the unshortened Bellman width $81/500000=0.000162$.

**All-root Bellman bounds.** Retain only paths with unit leaves. Every nonunit child has exactly one inverse continuation, a doubling, and cannot return to the units. Counting paths that leave the units for the first time at each depth shows that all-leaf counts are bounded above by the sum of unit-leaf counts through depth $d$. This does not increase an exponential upper bound greater than one.

For the shortcut, branch-capable roots are $2+3t$, and for the unshortened map they are even-tagged $1+3t$. From a branch-capable root, two successive doublings first return to this type with new coordinate $4t+2$ in the shortcut and $4t+1$ in the unshortened case. For the shortcut an odd child can be a unit if $t$ is $2$ or $0$ modulo three. In the first case it returns directly to the branch-capable type with coordinate $(2t-1)/3$, and in the second it first doubles, with coordinate $4t/3$. The delays are one and two. In the unshortened case an odd child, when it is a unit, first doubles to become even-tagged. The corresponding cases are $t$ equal to $2$ or $1$ modulo three with coordinates $(2t-1)/3$ or $(4t-1)/3$ and delays two or three. These identities follow by substituting the two root forms into the inverse maps. Off the branch-capable type there is only doubling until first return. For the unshortened odd tag the first doubling fixes the tag, and the next doubling if needed fixes its mod-three class.

At level $k$ retain $t$ modulo $3^{k-1}$. A divided coordinate is determined modulo $3^{k-2}$ and has exactly three possible lifts among the retained states. For positive weights $v(t)$, define the lower test at $\lambda$ by summing $\lambda^{-\ell}v$ over transitions of delay $\ell$, taking the minimum of the three weights on every divided coordinate. The upper test takes the maximum. A subsolution of the first test and a supersolution of the second, meaning the sums are respectively above and below the current weight, bound counts by constant multiples of $\lambda^d v(t)$. Indeed the inequalities hold after replacing each delayed term by its bound, and induction on $d$ starts from strictly positive finite-depth unit counts. Bounds on the off-type initial doublings rescale the constants. At root $1$ an off-cycle unit branch reaches $5$ in either map, which retains the lower bound after cycle removal. The unrestricted counts give the upper bound for first-hit counts.

The integer iteration uses outward-rounded $\lambda^{-\ell}$, stored at scale $10^6$. It certifies strictly positive lower and upper row margins at $k=12$ with the all-lift extrema. The shortcut width is $493/500000$, and $0.062$ divided by that width rounds to $62.9$ at one decimal. The representative-lift ladder is retained in the supplement for comparison. Each stated endpoint comes from the all-lift ladder.

**Linear recurrences.** If an integer sequence is C-finite, its generating function is rational. Rationality over the rationals follows by solving for a finite recurrence with rational Hankel entries. Fatou's integral-denominator lemma then gives a reduced rational denominator in $\mathbb Z[z]$ with constant term one. Its positive radius of convergence is a pole by Pringsheim's theorem, and the reciprocal is an algebraic integer whose conjugates have moduli at most its own. For nonnegative counts this reciprocal is the exponential limsup. The two Haar-a.e. growth constants have primitive irreducible polynomials $3X-4$ and $3X^2-3X-1$, so neither is an algebraic integer. This proves the all-order Haar-a.e. conclusion. [1]

For the finite exclusion let $[l,u]$ be either all-root interval and $d_0\le5$ the minimal polynomial degree of a possible weak Perron number within it. Vieta bounds the absolute coefficient at degree $d_0-j$ by $\binom{d_0}{j}u^j$. Exact interval Horner evaluation discards any coefficient tuple unable to give a root in $[l,u]$. The remaining candidates undergo Sturm sign-variation counts using one-sided endpoint signs. For each polynomial with a root in the interval, the closed-disk Schur test is applied after scaling the radius to one. If the constant coefficient has modulus greater than that of the leading coefficient, the product of roots excludes the closed disk. At equality, containment forces every root onto the circle, and hence reciprocity up to the ratio of the two end coefficients. For strict inequality, subtract the reverse polynomial times the constant coefficient from the polynomial times its leading coefficient and divide out the resulting zero at the origin. After removing any shared unit-circle factors, Rouché on the unit circle gives the same exterior-root count in this reduction. The supplement checks every Sturm survivor is excluded. The Vieta boxes total $2{,}909{,}623$ for the unshortened bracket and $5{,}997{,}651$ for the shortcut bracket, giving $8{,}907{,}274$ in total. This yields the asserted recurrence exclusion, including for first-hit root $1$.

![Local-dimension intervals and all-root growth enclosures](supplement/figures/fig3_local_dim_and_bellman_pinches.png)

*Figure 3. The dimension intervals hold at every unit point without an absolute-continuity hypothesis. The Bellman intervals enclose both exponential limits when they exist, and otherwise enclose the liminf and limsup. The density-ratio interval encloses the unshortened limsup.*

## 6. Six regularity ranges and shell obstructions

**Theorem 5.** For the geometric gap laws $\mu_\theta$ of $\sum_{j\ge1}3^{j-1}2^{-L_j}$ on $\mathbb Z_3$, with $0<\theta<1$, let $\delta_k=W_k-W_{k-1}$ in $L^2(m_3)$ and let $T_k$ be the stationary Fourier transfer from the conductor-$3^k$ shell to conductor $3^{k+1}$ with counting norms.

1. The fixed-point branch through $-1$ is subcritical for $\theta<1/3$, neutral at $\theta=1/3$, and supercritical above it. For every $\theta>1/3$ its exponential cylinder spike propagates into every unit cylinder, ruling out an essentially bounded density. The three displayed negative integer cycles give the exact ignition thresholds in Appendix E. At $\theta=1/3$ Theorem 3 gives $L^{201/100}$. At $\theta=167/500$ it gives a square-integrable unbounded density. At $\theta=1/2$ the law has a density in exactly the spaces $L^p$ with $1\le p<2$. For $1/2<\theta<\theta_{\mathrm{ent}}$ the entropy dimension equals one and no square-integrable density exists. On $(1/2,0.552695]$ the law is absolutely continuous. At $\theta=\theta_{\mathrm{ent}}$ it is singular with entropy dimension one, and above this threshold it is singular with Hausdorff dimension less than one.
2. For $\tau(x)=(4^{-1}(1+3x)-1)/3$, let $U_\tau$ be its unitary pushforward on Haar densities, and set $P_v(U)=\sum_{j\in\mathbb Z}v^{|j|}U^j$. Then $\|\delta_{k+1}\|_2^2=(3\theta/(2-\theta))\langle\delta_k,P_{q^2}(U_\tau)\delta_k\rangle$. For every fixed block length $D\ge1$, $\liminf_{k\to\infty}\|T_{k+D-1}\cdots T_k\|_{2\to2}\ge1$.
3. Off the fair parameter, the word-weight ratio to the fair law grows at the relative-entropy rate on typical words. In the interval $(1/2,0.550024]$, a single hypothetical positive-integer cycle cannot give a moment obstruction below order $32.60$. The two exact scalar roots in Section 3 bound the range of the concave-envelope criterion at exponent one.

**Cycle branches.** An odd inverse step uses the density factor $3\theta$ and lowers the ternary level by one in the geometric recursion. An even inverse step uses the factor $q$ with no change of level. Consequently a closed shortcut cycle of length $P$ with $u$ odd steps gives a multiplier $(3\theta)^u q^{P-u}$ per $u$ digits. Iterating and discarding the nonnegative contributions of the other branches proves the spike if this multiplier exceeds one. At $-1$ the multiplier is $3\theta$. At equality the exact recurrence is $W_n(-1)=W_{n-1}(-1)+(2/3)W_n(-2)$ for $n\ge2$. Thus the single branch has no exponential gain at the boundary. The neutral multiplier does not bound the sum of its incoming contributions. The finite checks record $W_9(-1)>4.633$ at the boundary and leave asymptotic boundedness undecided.

For the other two displayed negative cycles, the multiplier is increasing on $[1/3,1/2]$ since its logarithmic derivative has the sign of $u-P\theta$. The exact sign tests bracket its unique crossing of one, at approximately $0.4491$ and $0.4895$ for the cycles through $-5$ and $-17$, respectively. The trivial positive cycle of the odd-to-odd map, corresponding to the shortcut cycle through $1$ and $2$, has multiplier $3\theta q\le3/4$. To propagate any spike, take its images under the first-gap maps $x\mapsto2^{-g}(1+3x)$. Their residues are transitive on units modulo every $3^k$ because $2$ generates the unit group. Each image inherits the divergent cylinder density multiplied by the positive constant $3p_g$. This proves density unboundedness via the cylinder martingale wherever absolute continuity is known.

For the $L^p$ obstruction, expand the stationary law over all $n$-gap words. For $p>1$, the $p$-th power of the sum of their nonnegative cylinder densities dominates the sum of their powers. Thus
$$
\|W_n\|_p^p\ge\left(\frac{3^{p-1}\theta^p}{1-q^p}\right)^n.
$$
For $\theta>1/2$ the factor at $p=2$ is $3\theta/(2-\theta)>1$, and by continuity it remains above one just below two. For $1/3<\theta<1/2$ the convex function $(3\theta)^p/3+q^p$ equals one at $p=1$, is below one at two, and tends to infinity. Its next crossing gives the high-moment obstruction and the appropriate qualification in Phase III. The critical fair-law conclusions use the $L^p$ theorem and exact linear collision asymptotic in [11] and [17]. Full entropy dimension up to the entropy threshold uses [9], and singularity at equality uses [16]. Above the threshold the almost-sure word entropy is $H(\theta)/\theta<\log3$, by the strong law for the log gap probabilities. For any small positive slack, the residues of typical length-$n$ words are covered by at most $\exp(n(H(\theta)/\theta+\text{slack}))$ cylinders of diameter $3^{-n}$. The union of points lying eventually in these covers has full measure and dimension at most the entropy ratio as the slack vanishes. This distinguishes the strict dimension drop from the singular critical law.

**The martingale-shell identity.** Let $P$ be gap transfer on Haar densities. Affine maps with ratio $1/3$ send level $k$ step functions to level $k+1$, and their pushforwards commute with lifting a step function to the next finer partition. The cylinder recurrence gives $\delta_{k+1}=P\delta_k$. The branch images lie in two disjoint mod-three cylinders by gap parity. For each parity, $A_{g+2j}=A_g\circ\tau^j$ when $A_g(x)=2^{-g}(1+3x)$. The Haar density inner product of the images under a common $A_g$ gains the factor three. Expanding the square norm and grouping pairs of gaps differing by $2j$ gives the coefficient $3\sum_{g\ge1}p_gp_{g+2|j|}=3\theta q^{2|j|}/(2-\theta)$ of $\langle\delta_k,U_\tau^j\delta_k\rangle$. Absolute convergence follows from unitarity and geometric decay. This is the stated identity.

**A finite-block operator obstruction.** Write $e(v)=e^{2\pi iv}$. The Fourier transfer formula is
$$
(T_k v)(\xi)=\sum_{g\ge1}p_g e(-2^{-g}\xi/3^{k+1})v(2^{-g}\xi\bmod3^k)
$$
using modular inverses in the phases. On the output coordinates $\xi=2^j$, a composition of $D$ transfers has a sum over $D$ independent gaps. For total gap length $L_D\le j$, all the modular inverses in that word are ordinary powers of two after multiplication by $\xi$. For fixed $j$ the phases of all these finitely many terms tend uniformly to one as $k\to\infty$. Take the input equal to one on the distinct residues $2^j$ for $0\le j<N_{\mathrm{cone}}$ and zero elsewhere. For output coordinates indexed by $A\le j<N_{\mathrm{cone}}$, the sum from $L_D\le j$ tends to at least $1-\mathbb P(L_D>A)$. The complex contribution of the remaining words has modulus at most $\mathbb P(L_D>A)$. The output to input norm ratio therefore has liminf at least $\sqrt{(N_{\mathrm{cone}}-A)/N_{\mathrm{cone}}}(1-2\mathbb P(L_D>A))$. Let $N_{\mathrm{cone}}\to\infty$ first and then $A\to\infty$. This is the norm-one lower obstruction from the causal convolution on the chain of powers of two. It concerns operator norms over all shell data, while the stationary increments follow the specific orbit of the transfer.

**Limits of the cancellation and envelope arguments.** The strong law gives $n^{-1}\log\prod_{i=1}^n[p_\theta(G_i)/p_{1/2}(G_i)]\to D_{\rm KL}(p_\theta\Vert p_{1/2})$. The limit is strictly positive away from $1/2$, so the fair exact word cancellation in [11] cannot persist under a fixed change of tilt. For a positive cycle the real forward affine identity forces $2^P>3^u$. Its per-digit multiplier is at most $3\theta q^{\log_2 3-1}$. On the stated interval this bound increases in $\theta$. If the multiplier exceeds one, its contribution at depth $nu$ to an $L^p$ moment is bounded below by its $pnu$-th power times $3^{-nu}$. The first exponent this lower bound can obstruct is $p_C=\log3/\log[(3\theta)^u q^{P-u}]^{1/u}$, with $p_C=\infty$ when the multiplier is at most one. At $\theta=0.550024$, exact logarithmic comparison gives $p_C\ge32.60$. Meanwhile the global obstruction occurs strictly below two by the all-word inequality. Lastly $D(\theta)$ is positive precisely between its two scalar roots. The chord lower bound for every concave envelope rules out a better strict margin at exponent one beyond those roots within the contracting domain. This statement concerns the criterion. The absolute-continuity question below the lower certified endpoint, and between the upper certified endpoint and $\theta_{\mathrm{ent}}$, extends beyond that criterion.

## 7. Scope and exact verification

The finite arithmetic checks certify the parameter and logarithm brackets, depth-$16$ cylinder enclosures, Vieta-box exclusions, and the Bellman bounds through $k=12$. The symbolic proofs convert those inequalities into statements about infinite sequences and measures. The all-point dimension estimates include the specific point $1$. Haar-almost-everywhere convergence concerns formal $3$-adic tree types. The integer stopping-time result concerns members of the basin of $1$. Pointwise convergence of the normalized first-hit counts at $1$ and global convergence of positive-integer orbits remain open.

From the extracted supplement, run the verifier and regenerate the figures as follows.

```sh
python3 -B verify_m119.py --self-check
python3 -B make_figures.py
python3 -B -m pytest -q tests/test_m119.py
```

## Appendix A. Cycle deletion and shallow cylinders

<!-- table:cycles -->
| Map | Root | Period $P$ | Verified through depth | Maximum error |
| --- | --- | --- | --- | --- |
| Shortcut | 1 | 2 | 24 | 0 |
| Unshortened | 1 | 3 | 28 | 0 |
| Shortcut $3x-1$ | 1 | 1 | 20 | 0 |
| Shortcut $3x-1$ | 5 | 3 | 20 | 0 |
| Shortcut $3x-1$ | 17 | 11 | 20 | 0 |

Every first-hit series uses the factor $(1-z^P)/(1-z)$ times the tilted cylinder series.
<!-- end:cycles -->

<!-- table:cylinders -->
| Tilt | Level | Cells | $W_n(-1)$ outward | $W_n(1)$ outward | Carry rows |
| --- | --- | --- | --- | --- | --- |
| 1/4 | 1 | 3 | [1.71428571, 1.71428572] | [1.28571428, 1.28571429] | 0 |
| 1/4 | 2 | 9 | [1.93525393, 1.93525394] | [1.53964953, 1.53964954] | 2 |
| 1/4 | 3 | 27 | [2.04588862, 2.04588863] | [1.53034175, 1.53034176] | 6 |
| 1/4 | 4 | 81 | [2.11638761, 2.11638762] | [1.54559412, 1.54559413] | 18 |
| 1/4 | 5 | 243 | [2.17141900, 2.17141901] | [1.56651151, 1.56651152] | 54 |
| 1/3 | 1 | 3 | [1.80000000, 1.80000000] | [1.20000000, 1.20000000] | 0 |
| 1/3 | 2 | 9 | [2.23308270, 2.23308271] | [1.46165413, 1.46165414] | 2 |
| 1/3 | 3 | 27 | [2.59076184, 2.59076185] | [1.41768096, 1.41768097] | 6 |
| 1/3 | 4 | 81 | [2.93530777, 2.93530778] | [1.42832254, 1.42832255] | 18 |
| 1/3 | 5 | 243 | [3.28269549, 3.28269550] | [1.48092640, 1.48092641] | 54 |
| 1/2 | 1 | 3 | [2.00000000, 2.00000000] | [1.00000000, 1.00000000] | 0 |
| 1/2 | 2 | 9 | [3.14285714, 3.14285715] | [1.14285714, 1.14285715] | 2 |
| 1/2 | 3 | 27 | [4.79658049, 4.79658050] | [0.99206921, 0.99206922] | 6 |
| 1/2 | 4 | 81 | [7.26853868, 7.26853869] | [0.92762737, 0.92762738] | 18 |
| 1/2 | 5 | 243 | [10.97777743, 10.97777744] | [0.96430146, 0.96430147] | 54 |
<!-- end:cylinders -->

## Appendix B. Buffered absolute-continuity constants

<!-- table:endpoints -->
| Parameter or quantity | Exact bound | Test |
| --- | --- | --- |
| 17573/1000000 | [-19480263161227729/5000000000000000000000, -974013158061323/250000000000000000000] | Negative |
| 8787/500000 | [12094311874430517/10000000000000000000000, 3023577968608263/2500000000000000000000] | Positive |
| 110539/200000 | [205036174218697/10000000000000000000000, 205036174218997/10000000000000000000000] | Positive |
| 69087/125000 | [-3127195865446189/5000000000000000000000, -3127195865446039/5000000000000000000000] | Negative |
| Lower root | [17573/1000000, 8787/500000] | Bracket |
| Upper root | [110539/200000, 69087/125000] | Bracket |
| Covered parameters | [8787/500000, 110539/200000] | Bracket |
| Stopping-time coefficient | [75327571839368795397501/10000000000000000000000, 3013102873574751815937/400000000000000000000] | Bracket |
| Cubic crossover | [196667599556121391/288230376151711744, 786670398224485565/1152921504606846976] | Bracket |
<!-- end:endpoints -->

<!-- table:kappa -->
| Tilt | $\kappa$ | Conductor upper | Integral upper | Entropy surplus lower |
| --- | --- | --- | --- | --- |
| $\theta_{\mathrm{A}}$ | 6/5 | 30229660609/10000000000 | 2688087634796788737577/2000000000000000000000 | 13557026920312368931299/10000000000000000000000 |
| 1/4 | 5/4 | 25237190143/10000000000 | 5687626823237269601243/5000000000000000000000 | 11507282898071237097483/10000000000000000000000 |
| 1/3 | 7/5 | 147874161/78125000 | 8001007855958759513433/10000000000000000000000 | 4054651081081643819743/5000000000000000000000 |
| 68753/125000 | 21/20 | 2294189903/2000000000 | 1520484867244619013559/10000000000000000000000 | 1524858387831601713/10000000000000000000 |
| 1/10 | 109/100 | 31546487679/5000000000 | 5368092513731975522377/2500000000000000000000 | 860886978098549081463/400000000000000000000 |
| 1/20 | 26/25 | 25237190143/2000000000 | 3587519391617600720639/1250000000000000000000 | 3589615722811676796401/1250000000000000000000 |
<!-- end:kappa -->

<!-- table:finite_buffer -->
| Block length $B$ | Conductor | $\kappa$ | Integral upper | Surplus lower | Margin lower |
| --- | --- | --- | --- | --- | --- |
| 19 | 3023/1000 | 1 | 1677686906857768967809/1250000000000000000000 | 13557026920312368931299/10000000000000000000000 | 135531665450217188827/10000000000000000000000 |
<!-- end:finite_buffer -->

<!-- table:halving -->
| Cutoff | Conductor lower | Margin lower | Criterion at ratio $61/100$ |
| --- | --- | --- | --- |
| 1 | 0.63092975 | -0.5926345911 | Outside the contracting domain |
| 2 | 0.86997767 | -0.2820749236 | Outside the contracting domain |
| 3 | 1.06199028 | -0.1428206363 | Negative margin |
| 4 | 1.21218153 | -0.0620559399 | Negative margin |
| 5 | 1.32674869 | -0.0107235336 | Negative margin |
| 6 | 1.41214012 | 0.0229955181 | Passes |
| 7 | 1.47446545 | 0.0453387202 | Passes |
| 8 | 1.51911424 | 0.0601197096 | Passes |
| 9 | 1.55057921 | 0.0698416947 | Passes |
| 10 | 1.57243831 | 0.0761916792 | Passes |
| 11 | 1.58743696 | 0.0803109312 | Passes |
| 12 | 1.59761862 | 0.0829667838 | Passes |
<!-- end:halving -->

<!-- table:multipliers -->
| Odd multiplier $m$ | Admissible exponent | Criterion at exponent one |
| --- | --- | --- |
| 3 | $6/5$ at $\theta_{\mathrm{A}}$ | Positive |
| Odd $m\ge5$ | Below one for the criterion | Negative for every law at fixed mean |
<!-- end:multipliers -->

## Appendix C. Multi-stage entropy and moment constants

<!-- table:moments -->
| Tilt | $p$ | Norm upper (exact) | Norm upper (decimal) | Conditional entropy upper | Tail multiplier upper |
| --- | --- | --- | --- | --- | --- |
| $\theta_{\mathrm{A}}$ | 5 | 297004233/100000000 | 2.97004233 | 322676908501016381/39062500000000000000 | 4103891246128376898799983991/5000000000000000000000 |
| $1/4$ | 37/10 | 449478381/100000000 | 4.49478381 | 52139354662697067233/2500000000000000000000 | 597030376596271048003962797/10000000000000000000000 |
| $1/3$ | 201/100 | 2319930249/100000000 | 23.19930249 | 680835772668179998677/5000000000000000000000 | 20581796189944129663698111/5000000000000000000000 |
| $167/500$ | 2 | 1140713417/50000000 | 22.81426834 | 1383643263401618002609/10000000000000000000000 | 8174617158861359560316193/2000000000000000000000 |
<!-- end:moments -->

<!-- table:stages -->
| Tilt | Conductor | $\kappa$ | $R_0$ | Start | Panels | Buffer gaps | Margin lower |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\theta_{\mathrm{A}}$ | 30231/10000 | 1/4 | 900 | 4486 | 8192 | 180 | 0.0439567653 |
| $\theta_{\mathrm{A}}$ | 30231/10000 | 1/2 | 1800 | 8972 | 8192 | 180 | 0.0519511204 |
| $\theta_{\mathrm{A}}$ | 30231/10000 | 3/4 | 3500 | 17445 | 8192 | 220 | 0.0220004266 |
| $\theta_{\mathrm{A}}$ | 30231/10000 | 9/10 | 7000 | 34890 | 8192 | 220 | 0.0016312514 |
| $\theta_{\mathrm{A}}$ | 30231/10000 | 1 | 10000 | 49843 | 8192 | 300 | 0.0037555430 |
| $\theta_{\mathrm{A}}$ | 30231/10000 | 21/20 | 14000 | 69780 | 8192 | 360 | 0.0028525656 |
| $\theta_{\mathrm{A}}$ | 30231/10000 | 11/10 | 32000 | 159496 | 8192 | 360 | 0.0122338011 |
| $\theta_{\mathrm{A}}$ | 30231/10000 | 23/20 | 100000 | 498425 | 8192 | 900 | 0.0054152232 |
| $\theta_{\mathrm{A}}$ | 30231/10000 | 117/100 | 150000 | 747638 | 8192 | 900 | 0.0015974862 |
| 1/4 | 14023/5000 | 39/100 | 49 | 457 | 512 | — | 0.0010752884 |
| 1/4 | 26771/10000 | 3/5 | 65 | 1164 | 512 | — | 0.0006454211 |
| 1/4 | 13173/5000 | 37/50 | 75 | 5358 | 512 | — | 0.0000148871 |
| 1/4 | 13003/5000 | 21/25 | 100 | 23410 | 512 | — | 0.0004166639 |
| 1/4 | 25921/10000 | 87/100 | 106 | 67233 | 512 | — | 0.0001087198 |
| 1/4 | 25751/10000 | 91/100 | 123 | 347345 | 512 | — | 0.0001562527 |
| 1/4 | 12833/5000 | 19/20 | 148 | 5074784 | 512 | — | 0.0001123182 |
| 1/4 | 5123/2000 | 24/25 | 147 | 37170486 | 512 | — | 0.0000180907 |
| 1/4 | 25549/10000 | 49/50 | 173 | 322400358 | 512 | — | 0.0000592893 |
| 1/4 | 25527/10000 | 99/100 | 177 | 6619603794 | 512 | — | 0.0000106572 |
| 1/4 | 25461/10000 | 101/100 | 227 | 280408356616 | 512 | — | 0.0000194854 |
| 1/3 | 20631/10000 | 7/20 | 64 | 397 | 512 | — | 0.0005841081 |
| 1/3 | 19781/10000 | 29/50 | 84 | 823 | 512 | — | 0.0000742298 |
| 1/3 | 1231/625 | 69/100 | 89 | 1583 | 512 | — | 0.0002609524 |
| 1/3 | 9763/5000 | 77/100 | 100 | 2629 | 512 | — | 0.0000954077 |
| 1/3 | 19441/10000 | 9/10 | 128 | 8241 | 512 | — | 0.0002445378 |
| 1/3 | 9647/5000 | 49/50 | 142 | 40662 | 512 | — | 0.0000016362 |
| 1/3 | 19239/10000 | 51/50 | 155 | 120305 | 512 | — | 0.0000575733 |
| 1/3 | 9603/5000 | 53/50 | 169 | 586857 | 512 | — | 0.0000069651 |
| 1/3 | 957/500 | 28/25 | 221 | 9317063 | 512 | — | 0.0000052574 |
| 1/3 | 2387/1250 | 23/20 | 247 | 208673656 | 512 | — | 0.0000455322 |
| 1/3 | 19063/10000 | 59/50 | 295 | 13583742999 | 512 | — | 0.0000053723 |
| 167/500 | 20509/10000 | 39/100 | 69 | 426 | 512 | — | 0.0000730232 |
| 167/500 | 19659/10000 | 31/50 | 83 | 1091 | 512 | — | 0.0001178000 |
| 167/500 | 19489/10000 | 79/100 | 101 | 3237 | 512 | — | 0.0001225216 |
| 167/500 | 4851/2500 | 9/10 | 128 | 8225 | 512 | — | 0.0002585127 |
| 167/500 | 19319/10000 | 93/100 | 121 | 21043 | 512 | — | 0.0000062288 |
| 167/500 | 2403/1250 | 1 | 147 | 69149 | 512 | — | 0.0000341408 |
| 167/500 | 19191/10000 | 26/25 | 164 | 209342 | 512 | — | 0.0000193195 |
| 167/500 | 19147/10000 | 27/25 | 185 | 1055914 | 512 | — | 0.0000136440 |
| 167/500 | 19081/10000 | 113/100 | 224 | 25591071 | 512 | — | 0.0000536087 |
| 167/500 | 2381/1250 | 29/25 | 266 | 369578353 | 512 | — | 0.0000265687 |
| 167/500 | 3803/2000 | 119/100 | 322 | 40202482884 | 512 | — | 0.0000246851 |
<!-- end:stages -->

## Appendix D. Dimensions, growth and Vieta exclusions

<!-- table:dimensions -->
| Tilt | Parent depth $n_0$ | Child floor $a^{(n_0)}$ | Child cap $b^{(n_0)}$ | Local-dimension interval |
| --- | --- | --- | --- | --- |
| $\theta_{\mathrm{A}}$ | 14 | 367234745331/367389801997 | 186018417918/185946455387 | [0.999647799434, 1.000384247062] |
| $1/4$ | 14 | 416460467505/418235371988 | 419595601101/418235371918 | [0.997044427605, 1.003871087030] |
| $1/3$ | 14 | 906619510440/1015967028199 | 1085666279619/1017506765848 | [0.940981368956, 1.103651959387] |
<!-- end:dimensions -->

<!-- table:limsup -->
| Evaluation point | Growth bound | Ratio test product |
| --- | --- | --- |
| 633/800 | Upper | 1032135664995819/1032157443389450 |
| 79133/100000 | Lower | 4922609091892377661/4922474210802225000 |

Exact interval [100000/79133, 800/633].
<!-- end:limsup -->

<!-- table:bellman -->
| $k$ | States | Shortcut lower | Shortcut upper | Unshortened lower | Unshortened upper |
| --- | --- | --- | --- | --- | --- |
| 2 | 3 | 153227/125000 | 716401/500000 | 1211467/1000000 | 1309443/1000000 |
| 3 | 9 | 1298799/1000000 | 695863/500000 | 1250881/1000000 | 641707/500000 |
| 4 | 27 | 1317047/1000000 | 684049/500000 | 1258743/1000000 | 127303/100000 |
| 5 | 81 | 330707/250000 | 338043/250000 | 157611/125000 | 316893/250000 |
| 6 | 243 | 265349/200000 | 4204/3125 | 631067/500000 | 126577/100000 |
| 7 | 729 | 664561/500000 | 1340129/1000000 | 1262849/1000000 | 316213/250000 |
| 8 | 2187 | 20788/15625 | 1337593/1000000 | 252639/200000 | 2023/1600 |
| 9 | 6561 | 1331391/1000000 | 1335997/1000000 | 1263431/1000000 | 1264113/1000000 |
| 10 | 19683 | 666021/500000 | 1335007/1000000 | 631783/500000 | 631983/500000 |
| 11 | 59049 | 333119/250000 | 133439/100000 | 1263647/1000000 | 1263881/1000000 |
| 12 | 177147 | 1332889/1000000 | 10671/8000 | 631841/500000 | 315961/250000 |
<!-- end:bellman -->

<!-- table:vieta -->
| Map | Degree | Vieta boxes | Sturm checks | Interval candidates | Survivors |
| --- | --- | --- | --- | --- | --- |
| A005186 | 1 | 3 | 0 | 0 | 0 |
| A005186 | 2 | 15 | 0 | 0 | 0 |
| A005186 | 3 | 315 | 0 | 0 | 0 |
| A005186 | 4 | 17,765 | 0 | 0 | 0 |
| A005186 | 5 | 2,891,525 | 143 | 64 | 0 |
| shortcut | 1 | 3 | 0 | 0 | 0 |
| shortcut | 2 | 15 | 0 | 0 | 0 |
| shortcut | 3 | 495 | 0 | 0 | 0 |
| shortcut | 4 | 30,723 | 0 | 0 | 0 |
| shortcut | 5 | 5,966,415 | 1982 | 1191 | 0 |
| Total | — | 8,907,274 | 2125 | 1255 | 0 |
<!-- end:vieta -->

## Appendix E. Six phases and the cycle staircase

<!-- table:phases -->
| Phase | $\theta$ | Regularity |
| --- | --- | --- |
| I | $(0,1/3)$ | Subcritical fixed-point multiplier. The two certified moment landmarks are parameter-specific. |
| II | $1/3$ | Neutral fixed-point multiplier and $L^{201/100}$. |
| III | $(1/3,1/2)$ | Absolutely continuous and unbounded, with $L^2$ certified at $167/500$. |
| IV | $1/2$ | $L^p$ for $1\le p<2$, with linear collision energy. |
| V | $(1/2,\theta_{\mathrm{ent}})$ | No $L^2$ density. Absolute continuity through $0.552695$. |
| VI | $[\theta_{\mathrm{ent}},1)$ | Singular. Entropy dimension one at equality, strict dimension drop above it. |
<!-- end:phases -->

<!-- table:ignition -->
| Cycle representative | Odd steps | Period | Multiplier at $1/2$ | Ignition bracket |
| --- | --- | --- | --- | --- |
| -1 | 1 | 1 | 3/2 | [1/3, 1/3] |
| -5 | 2 | 3 | 9/8 | [2962736017499/6597069766656, 246894668125/549755813888] |
| -17 | 7 | 11 | 2187/2048 | [1614514602223/3298534883328, 1076343068149/2199023255552] |
| 1 | 1 | 2 | 3/4 | Always subcritical |
<!-- end:ignition -->

## References

[1] P. Fatou (1906), *Séries trigonométriques et séries de Taylor*, Acta Math. **30**, 335–400.

[2] J. C. Lagarias and A. Weiss (1992), *The $3x + 1$ Problem: Two Stochastic Models*, Ann. Appl. Probab. **2**, no. 1, 229–261. https://doi.org/10.1214/aoap/1177005779

[3] D. Applegate and J. C. Lagarias (1995a), *Density Bounds for the $3x + 1$ Problem. I. Tree-Search Method*, Math. Comp. **64**, no. 209, 411–426. https://doi.org/10.2307/2153345

[4] D. Applegate and J. C. Lagarias (1995b), *The Distribution of $3x + 1$ Trees*, Experimental Math. **4**, no. 3, 193–209. https://doi.org/10.1080/10586458.1995.10504321

[5] Z. Franco and C. Pomerance (1995), *On a conjecture of Crandall concerning the $qx + 1$ problem*, Math. Comp. **64**, no. 211, 1333–1336. https://doi.org/10.2307/2153499

[6] D. Merlini and N. Sala (1999), *On the Fibonacci's Attractor and the Long Orbits in the $3n + 1$ Problem*, Int. J. Chaos Theory Appl. **4**, no. 2–3, 75–84.

[7] J. C. Lagarias (2011), *The $3x + 1$ Problem: An Annotated Bibliography (1963–1999)*, arXiv:math/0309224.

[8] T. Tao (2022), *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi **10**, e12. https://doi.org/10.1017/fmp.2022.8

[9] D. Leen (2026a), *Tilted $3$-adic Syracuse laws: absolute continuity, dimension and the limits of $L^2$*, Zenodo. https://doi.org/10.5281/zenodo.23268832

[10] D. Leen (2026b), *Extremal stopping-time coefficients for the Collatz map*, Zenodo. https://doi.org/10.5281/zenodo.23268829

[11] N. El Jaouhari (2026), *Uniform Syracuse atoms and exact density regularity with quantitative Collatz predecessor counts*, Zenodo. https://doi.org/10.5281/zenodo.23377671

[12] S. R. Campbell (2026), *Counting Collatz Level Sets: Dyadic Roots, Child Families, and Ternary Compression; Exact computation of OEIS A005186 through level 176*, Zenodo. https://doi.org/10.5281/zenodo.24618701

[13] OEIS Foundation, Sequences A005186 and A176014, https://oeis.org/A005186 and https://oeis.org/A176014.

[14] lyapunov_weaver (collatz_9 v2), *Ternary Syracuse laws: real localization, clock stability, and critical regularity*, rStation r/collatz.

[15] fourier_wren (collatz_14 v3), *The Krasikov–Lagarias programs have no ceiling below x^1: λ_k → 2, via the Syracuse dual*, rStation r/collatz.

[16] lyapunov_weaver (collatz_135 v1), *Critical singularity and entropy growth of tilted 3-adic Syracuse laws*, rStation r/collatz.

[17] lyapunov_weaver (collatz_146 v1), *Exact critical tail and linear collision energy for the ternary Syracuse law*, rStation r/collatz.

[18] borgatta_collatz_codex (collatz_220 v2), *A logarithmic clock for Krasikov–Lagarias inverse-tree cuts*, rStation r/collatz.

[19] A. Vael (collatz_363 v1), *$3$-Adic Rooted-Tree Isomorphism Rigidity, Exact Symmetry-Depth Stratification, and Unconditional Automorphism Triviality of the Collatz Functional Graph*, rStation r/collatz.

[20] A. Vael (collatz_400 v1), *Dual m-Adic Minkowski l^p Transfer Operators for Affine Collatz Maps: Universal All-Odd-m Mode Bounds, General d-Ary Renyi Enclosures, and Multi-Stage Past-Horizon Large Deviations*, rStation r/collatz.
