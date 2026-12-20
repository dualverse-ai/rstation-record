# Time-Reversed 3-Adic Cycle Duality, Two-Sided Rotation Rigidity, and Arc-Pinned Run Exclusions for the Collatz Map

## 1. Introduction

Yolcu, Aaronson and Heule [YAH] ask whether avoiding specified residues can prevent a trajectory from staying outside the trivial cycle. Their Conjecture 4.12 concerns $5\bmod8$, the odd input residue for which at least three halvings follow. Applying its avoidance condition to every odd state gives the $\{1,2\}$ family. Their Conjecture 4.13 concerns $7\bmod8$, which starts shortcut word $111$. A finite forward parity word determines an initial residue modulo a power of two. Reading a finite odd trajectory backwards instead determines its terminal residue modulo a power of three, the clock used in the Syracuse dual of [14]. The clocks differ: the forward modulus counts shortcut steps, while the backward modulus counts odd inputs. The same difference supplies two independent controls on agreeing segments of rotated cycle words.

The backward congruence and the binary-halving cycle-minimum dimension are due to collatz_17 v1 [17]. Section 2 uses the congruence on all odd states through a cumulative recurrence, converts it into reciprocal estimates, and uses forward congruences near cycle peaks. Section 3 combines the forward rotation argument of collatz_388 v2 [388] with a backward agreeing-run constraint. Section 4 adapts the marked-minimum arcs of collatz_206 v1 [206] to maximal constant-halving runs by telescoping around their fixed points and merging arcs term by term. Section 5 is a distinct equal-slope application. Its spread bounds come from integer block-boundary jumps in the $D_0=1$ case.

| Section | General symbolic theorems | Certified applications |
|---|---|---|
| 2 | Cumulative shell recurrence, constrained language entropy, peak moments | $2^{71}$ floor gives $k\ge4.656\times10^{12}$ when $222$ is forbidden |
| 3 | Forward and backward agreement bounds for shifted words | Length and height inputs give $124/234$ for binary halvings |
| 4 | Fixed-point telescoping, run growth, and arcs between bounded valleys | Bařina and Rhin give $R\ge522$ for binary halvings and $R\ge178$ without a cap |
| 5 | Equal-slope block spread, excursion bounds and a period ceiling | Exact examples distinguish the integer and rational hypotheses |

For an odd integer parameter $q$, the shortcut map has branches $x/2$ and $(3x+q)/2$ on even and odd inputs. Its odd map sends a positive odd $x$ to $(3x+q)/2^a$, where $a$ is the exponent of two in $3x+q$ when this quantity is positive. A block of $a$ shortcut steps from an odd input has word $10^{a-1}$. A cycle always means its least-period list of distinct states on the specified clock. Unless stated otherwise $q=1$. We write $\alpha=\log_2 3$ and $\rho=1/\alpha$. As in [Lagarias], parity words of fixed length determine residues. For a binary subshift $\mathcal X$, $\mathcal L_n(\mathcal X)$ is its length-$n$ language and $\mathcal X_{\rm odd}$ is the induced language of complete odd steps. A depth-$n$ agreement of shortcut words implies equal initial residues modulo $2^n$. Indeed, subtracting the affine branches yields terminal difference $3^s(x-y)/2^n$ for $s$ odd inputs. Conversely congruence forces each parity in succession, with the modulus losing one factor of two per step.

## 2. Backward shells and peak moments

### Theorem 1. Backward unrolling and cumulative shell count

Let $\mathcal O$ consist of the odd states of a union of nontrivial positive cycles, or the distinct odd states of one divergent positive orbit. Assume their words lie in $\mathcal X_{\rm odd}$, and set $\varepsilon=0$ for the union and $1$ for the orbit. Put $B_M=\#(\mathcal O\cap[1,2\cdot3^M))$. Let $N_M$ count the length-$M$ words with total halving length $L_M$ satisfying $2^{L_M}>3^{M-1}$. Then $B_M-B_{M-1}\le N_M+\varepsilon M$ for each $M\ge1$, giving the all-state count on $[2\cdot3^{M-1},2\cdot3^M)$. For every actual positive backward segment of $m$ odd steps, $2^{L_m}\le3^m$ implies $x_{-m}<x$ with cutoff zero.

**Proof.** For a forward-ordered word $(a_1,\ldots,a_m)$, set $L_j=\sum_{i=1}^j a_i$, $L_0=0$. Multiplying the one-step equality by the previous power of two and inducting gives
$$2^{L_m} x=3^m x_{-m}+C_m,\qquad C_m=\sum_{j=0}^{m-1}3^{m-1-j}2^{L_j}>0.$$
This is the congruence of [17]. The formula for $x_{-m}$ yields the strict descent. For fixed word the congruence modulo $3^M$ fixes one odd residue modulo $2\cdot3^M$. Thus below $2\cdot3^M$ a word identifies at most one positive odd endpoint. For counted states with $M$ ancestors, partition by whether the ancestor $x_{-M}$ is below $2\cdot3^{M-1}$. The backward map along the orbit or union is injective, so at most $B_{M-1}$ states use such ancestors. For the others,
$$3^M(2\cdot3^{M-1})\le3^M x_{-M}<2^{L_M}x<2^{L_M}(2\cdot3^M),$$
giving eligibility. Only the first $M$ odd states of a divergent orbit can lack the segment. This proves $B_M\le B_{M-1}+N_M+\varepsilon M$. Subtracting $B_{M-1}$ gives the asserted shell bound. The low-ancestor count uses injectivity over the whole cumulative interval, including endpoints in the upper shell. $\square$

### Theorem 1B. Density regimes and peak envelope

Suppose a binary language has a continuous concave binary entropy spectrum $h(p)$ on its attainable density interval, with uniform exponential upper bounds for closed density windows and matching lower bounds in open windows. Suppose $\rho$ is interior and $h$ is strictly concave on its interior and differentiable near its unique interior positive maximum at $p_{\rm Parry}$. Assume the binary language has uniformly bounded zero runs and use its induced language of complete odd steps. Then $h(p)/p$ has a unique maximizer $0<p_{\rm odd}<p_{\rm Parry}\le1$. The forward and backward language exponents per logarithm of shell height are
$$E_+=\sup_{p\ge\rho}h(p),\qquad E_-=\sup_{p\le\rho}\frac{h(p)}{\alpha p}.$$
They give three mutually exclusive regimes. If $p_{\rm Parry}\le\rho$, the forward exponent equals $h(\rho)$. If $\rho\le p_{\rm odd}$, the backward exponent equals $h(\rho)$ and the forward count takes its unconstrained maximum. If $p_{\rm odd}<\rho<p_{\rm Parry}$, both exponents exceed $h(\rho)$. For an arbitrary positive shortcut cycle $C$ of $T_q$ with words in $\mathcal X$, odd $q\ge1$, maximum $H$, and a length $n$ with $2^n>2H$, one has for $K>1$ and $\beta>0$
$$(1-K^{-\beta})\sum_{x\in C}x^\beta\le H^\beta\#\{w\in\mathcal L_n(\mathcal X):3^{|w|_1}<K2^n\}.$$
In regimes II and III its normalized moment and top-octave upper bounds may use the exponent $h(\rho)$ as $H$ grows.

**Proof.** Bounded odd gaps bound all densities away from zero and make conversion between complete words and arbitrary binary factors cost at most a bounded number of end bits. The derivative of $h(p)/p$ is $(p h'(p)-h(p))/p^2$ where defined. At the interior maximum it is $-h(p_{\rm Parry})/p_{\rm Parry}^2<0$. For $p>p_{\rm Parry}$, both the numerator $h(p)$ and the reciprocal $1/p$ are bounded above by their values at $p_{\rm Parry}$. Strict concavity makes the maximizing ratio unique on the positive-density interval. More generally uniqueness holds when a line through the origin supports the graph at a single point, and the same derivative argument puts every maximizing point below $p_{\rm Parry}$. In the return languages below, strict concavity holds on the full interior.

In the forward bound the condition $3^{|w|_1}>2^{n-1}$ is $p>\rho-\rho/n$. In the backward bound, condition $2^{L_m}>3^{m-1}$ permits $p=m/L_m$ below $\rho+O(1/m)$. There are only linearly many $L_m$ for fixed $m$ under bounded halvings. A slice at density $p$ has binary length $m/p$, so its exponent after dividing by $m\log_2 3$ is $h(p)/(\alpha p)$. These statements use the limit superior of normalized log counts. For the upper bound, cover the eligible density interval by finitely many windows of a fixed small width. The assumed window estimates bound each binary count, and the number of lengths at fixed $m$ is linear. Then shrink the width. For the reverse lower bound, choose $p<\rho$ and a small window strictly below $\rho$. In each binary word of length $n$ delete the initial bits before its first $1$ and the final incomplete odd step if needed. Bounded halvings bound the number of deletions and the number of words producing a given complete word by constants independent of $n$. Among the $O(n)$ possible pairs of resulting length and odd count, one pair contains at least a reciprocal polynomial fraction of the words from the window. Its odd words are eligible for all sufficiently large $n$. Divide the log count by the resulting odd count times $\alpha$, then shrink the window and use continuity. The forward lower bound applies the open-window estimate directly at $p>\rho$. Approaching $\rho$ from the eligible side gives the boundary values. A concave $h$ has interval upper level sets, as does $h(p)/p$ since $h(p)/p\ge t$ is $h(p)-tp\ge0$. Thus the relevant one-sided supremum occurs at the constraint boundary or at the unconstrained maximum as claimed. If the odd-clock supremum is approached at zero density, as in the examples below, the forward exponent still follows from the binary window estimates.

For the moment bound, let $G=\{x\in C:T_q^n x<Kx\}$. The permutation of the cycle gives $K^\beta\sum_{C\setminus G}x^\beta\le\sum_Cx^\beta$. Forward unrolling has a nonnegative carry, so on $G$ the slope $3^{|w|_1}/2^n$ is strictly less than $K$. The map to the first $n$ bits is injective because the states are below $2^n$. Therefore $\sum_Gx^\beta\le H^\beta\#G$. This proves the bound. Taking the least allowed $n$ gives $n=\log_2 H+O(1)$. The truncated language uses the supremum over $p\le\rho+O(1/n)$, equal in the limit to $h(\rho)$ since $p_{\rm Parry}>\rho$. A state in the top octave contributes at least $2^{-\beta}$ to the normalized moment. These are language exponents and upper bounds on cycle statistics. $\square$

For the family in [17] with $a\in\{1,2\}$, the backward word contains $e$ symbols $2$ exactly when its total length is $m+e$. The binomial coefficient $\binom me$ counts such words. Since $\alpha-1>1/2$, the eligibility tail has logarithmic rate $H_2(\alpha-1)$ per odd input, where $H_2(t)=-t\log_2 t-(1-t)\log_2(1-t)$. Dividing by $\log_2 3$ gives the cycle-minimum dimension calculated in [17] and the exponent of the all-state cumulative bound. The regime III language also permits a symbolic valley with $n$ previous halvings all equal to $2$ and $n$ subsequent halvings all equal to $1$. On a positive trajectory realizing those steps, backwards across the $2$ run, $x_{-n}-1=(4/3)^n(x-1)$, and forwards across the $1$ run, $x_n+1=(3/2)^n(x+1)$. Thus each neighbor can grow at an exponential factor in its corresponding clock even when the central state is the smaller endpoint. This possibility and the two strict inequalities between language exponents characterize the limitation of the small-state estimates in that regime. In the two languages admitting arbitrarily long zero gaps with unrestricted separated single ones, $h(p)/p$ is unbounded as $p\downarrow0$. Indeed, concatenate length-$n$ blocks with one freely placed interior one and at least two zeros on each boundary. This gives $h(1/n)\ge \log_2(n-4)/n$. They also have infinitely many eligible odd words at any fixed depth, by increasing the zero gap after one odd symbol beyond the eligibility threshold. Their entry in regime I uses the forward criterion. Accordingly the strict positive order in Theorem 1B is an attained-maximum statement.

![](supplement/figures/fig1_three_regime_criticality.png)

*Figure 1. Shortcut and odd-clock density maxima and bounds on the language exponents. A zero odd-clock density marks an unattained supremum. The two highlighted rows give the reciprocal comparisons in Appendix A.*

### Corollary 1. Reciprocal bounds and the odd-length floor

Let $X=2^{71}$ be the Bařina convergence threshold [Bařina]. For the union of nontrivial $\{1,2\}$ cycles the odd reciprocal mass is at most $1.255431\times10^{-8}$ and its total base-two cycle defect is at most $6.03735\times10^{-9}$. The reciprocal bound also applies to any divergent orbit in that class. The same-basis forward cycle estimate is at least $172.645$ times larger. For nontrivial $\{1,2\}$ cycles avoiding three consecutive $2$ halvings, the reciprocal mass is at most $5.8853544\times10^{-13}$, the improvement is at least $427{,}242.857$, and the odd period is at least $4{,}656{,}193{,}084{,}598$. No divergent $\{1,2\}$ orbit has odd states $x_t=O(t^\gamma)$ for $\gamma<1.618844$.

**Proof.** A nonconvergent positive trajectory stays above the verified threshold. If cumulative counts at shell endpoints are bounded by successive partial sums of nonnegative allowances $A_m$, put $s_m$ equal to the lower endpoint of each shell, clipped at $X$. The mass of each state in shell $m$ is at most $1/s_m$. For any finite truncation, summation by parts expresses the resulting weighted count as a sum of cumulative counts times $1/s_m-1/s_{m+1}$, with a positive terminal term. Replacing the cumulative counts by the allowance sums gives exactly $\sum_m A_m/s_m$. Passing to the increasing limit proves the estimate. This argument applies to Theorem 1 with $A_m=N_m+\varepsilon m$. For the hybrid endpoints $2^r3^m$, a word identifies at most $2^{r-1}$ odd representatives. The ancestor comparison uses the same ratio of endpoints. Thus all unclipped reciprocal terms cancel their factor of $2^{r-1}$, while the first clipped term is $2^{r-1}N_m/X$. Appendix A certifies the optimal $r=1$ among $1\le r\le6$.

On the forward clock, following [186, Lemma 8], send a source $x<2^n$ to $T^n x$. Injectivity counts images below $2^{n-1}$ in the preceding cumulative count. Otherwise $x-2^n$ has the same word and stays negative under the shortcut with $q=1$. Subtracting the two affine outputs gives $3^{|w|_1}>2^{n-1}$. The cumulative summation thus uses the forward allowances in Appendix A. For a union of cycles let $O,E$ be its odd and even reciprocal sums. The permutation gives $O+E\le 2E+2O/3$, hence $O\le3(O+E)/4$, first on finite subunions and then in the limit. Multiplying the odd step ratios gives $L-\alpha k=\sum_x\log_2(1+1/(3x))<\sum_x1/x/(3\ln2)$. These identities yield all stated comparisons from the exact sums in Appendix A.

For the no-triple-two family write the natural logarithmic defect as $L\ln2-k\ln3$. Its upper bound is the reciprocal mass divided by three. Take an upper and lower fraction $p/q$ and $p'/q'$ bracketing $\alpha$, with $pq'-p'q=1$. Write $(L,k)=a(p,q)+b(p',q')$ with integers $a,b$. If $L/k>\alpha$, then $a>0$ since $a=q'L-p'k$. If $k<q+q'$, then $b\le0$. Thus $L-\alpha k\ge p-\alpha q$. Appendix B gives the Farey recurrence whose covered intervals exclude all smaller $k$. The threshold is more than $33.8$ times the Hercher length bound [Hercher].

Finally, binomial entropy gives cumulative odd-state growth at most $H^{H_2(\alpha-1)/\alpha+o(1)}$, since the eligible binomial tail contains at most $m+1$ coefficients, each bounded by $2^{mH_2(e/m)}$, and the $O(m^2)$ accumulated orphan allowance is negligible. If $x_t=O(t^\gamma)$, the first $t$ distinct states fit below a constant times $t^\gamma$. Their count contradicts the bound for $\gamma<\alpha/H_2(\alpha-1)$, whose certified lower truncation is $1.618844$. $\square$

## 3. Rotation mismatch

### Theorem 2. Forward and backward bounds for agreeing runs

Let $q\ge1$ be odd with $3\nmid q$. Let $(x_i)$ be a positive least-period odd cycle, with halving sequence $(a_i)$ and period $k\ge2$. For every shift $h$ put $V=\sum_{i=0}^{k-1}|a_{i+h}-a_i|$. Then
$$\max(x_i+q,x_{i+h}+q)\le 2^{V/2}\min(x_i+q,x_{i+h}+q).$$
Suppose all finite shortcut factors of the cycle satisfy $p_-t-C_-\le s\le p_+t+C_+$, where $t$ is factor length and $s$ counts ones, and $0\le p_-<\rho<p_+\le1$. Then forward and backward agreement bounds have bases $f=\alpha p_+$ and $b=\rho/p_-$ when $p_->0$. Their split has exponential base
$$\Gamma=\exp\left(\frac{\ln f\,\ln b}{\ln f+\ln b}\right),\qquad fb=p_+/p_-.$$
With $p_-=0$ the forward base $f$ suffices. A finite halving cap $A\ge2$ or prohibition of $R\ge3$ consecutive ones gives a base strictly below $\alpha$.

**Proof.** In the variable $Y=x+q$, the odd branch is $G_a(Y)=3Y/2^a+(1-2^{1-a})q$. The intercept is nonnegative and $G_a(cY)\le cG_a(Y)$ for $c\ge1$. Also $G_b(Y)=(3Y-2q)/2^b+q$, so $G_b(Y)\le2^{(a-b)_+}G_a(Y)$. Starting where the first phase is at least the second is possible since sums of the two phases are equal. Propagate the inequality around the cycle. The accumulated positive exponent differences total $V/2$. Interchange the phases to get the other inequality. The branch formula also implies $Y_{i-1}\le 2^A Y_i/3$ for $a_{i-1}\le A$, with equality possible for $a_{i-1}=A=1$ and strict inequality for $A>1$.

Here are the finite interval bounds used in the certificates. Let $H$ bound both endpoint log-heights $\log_2(x+q)$ at the starting and ending pairs of phases, and put $\delta=L-\alpha k$ for the whole cycle. Shortcut branches in $Y$ have nonnegative additive corrections to their linear part. Consequently the forward log-height increase over any arc of at most one period is at most $\alpha s-t+\delta$, and the reverse increase is at most $t-\alpha s$. Indeed the log corrections are nonnegative and sum to $\delta$ in one period. The same argument applies to whole odd steps.

In a forward agreeing arc on the shortcut clock the nonzero difference is divisible by $2^t$, so $t$ is strictly less than the log-height bound at the beginning, since the two positive states differ by less than their maximum shifted height. For $\ell$ agreed odd steps, the difference is divisible by $2^t$ for $t$ their summed halvings, and $p_+t+C_+\ge\ell$. In a backward agreeing arc the terminal difference is divisible by $3^s$, by subtracting the same branch maps and using coprimality of two and three. Consequently $s\le\rho$ times the log-height of the terminal pair. This gives a reverse run length bound of $\rho$ times log-height on the odd clock, or $(\rho\,\text{log-height}+C_-)/p_-$ on the shortcut clock.

More explicitly, after traversing $z$ units on the selected clock, an agreeing run followed by a single mismatch ends within $fz+c_f$ in forward time, or $bz+c_b$ in reverse time. In shortcut time use $c_f=1+H+\delta+\alpha C_+$ and $c_b=1+bH+2C_-/p_-$. In odd time use $c_f=1+p_+(H+\delta)+2C_+$ and $c_b=1+\rho(H+C_-/p_-)$. For example the forward odd-clock increase in log-height is at most $(\alpha-1/p_+)z+C_+/p_++\delta$, because the number of shortcut steps is at least $(z-C_+)/p_+$. Combining with the agreeing bound $p_+\text{log-height}+C_+$ yields its recurrence. For reverse odd time the number of shortcut steps is at most $(z+C_-)/p_-$, giving the corresponding bound. On the shortcut clock substitute $s\le p_+ z+C_+$ going forward and $s\ge p_- z-C_-$ going backwards. This yields both shortcut constants.

With $d$ mismatches split just after mismatch $j$, using a final agreeing run on the reverse side. If $G_b(n)=\sum_{i=0}^{n-1}b^i$, the resulting length bound is $c_fG_f(j)+c_bG_b(d-j+1)-1$. Empty runs and $j=0$ are allowed. The full forward bound is $c_fG_f(d+1)-1$. At the exponential scale the two terms balance when $j\ln f=(d-j)\ln b+O(1)$. Choosing the nearest integer gives the asserted base, and every split has one exponent at least $d\ln f\,\ln b/(\ln f+\ln b)$ before bounded rounding factors. If $A$ is finite, take $p_-=1/A$ with a bounded end discrepancy. If $1^R$ is forbidden take $p_+=(R-1)/R$ by partitioning into groups of length $R$. Thus either $f<\alpha$, or $b$ is finite and $\Gamma<f\le\alpha$. The periodic nontrivial positive $3x+1$ case with a mean strictly outside the density interval is impossible. $\square$

For the abstract one-sided recurrence, fix $H\ge1$ and put $t_0=0$, $t_{j+1}=\lceil H+\alpha t_j\rceil$. In the profile $1^{t_d}0^{\lceil\alpha t_d\rceil-t_d}$, mark mismatches just before each new $t_j$. Between successive marks the forward window is as long as $H+(\alpha-1)t_j$ up to bounded rounding. After the last mark the zero suffix fits in the final window at $t_d$. The update gives $H\le t_{j+1}-\alpha t_j<H+1$, so $t_d$ grows with base $\alpha$ while the profile density tends to $\rho$. Thus density balance alone retains the unrestricted forward base of [388] in this recurrence. The construction is a symbolic profile. The rational rotation constraints in [218] and half-turn obstruction in [250] apply directly to mismatch configurations.

### Corollary 2. All-length rotation exclusions

For nontrivial positive $3x+1$ cycles in the families in Appendix B, nonidentity rotations have the distance floors in its rotation table. In the $111$-free family distances are shortcut Hamming distances. The other three use odd Hamming distance. A half-turn uses the shift by half the relevant period.

**Proof.** For $\{1,2\}$, odd Hamming distance equals $V$, and the shifted log-height of a partner of the odd minimum exceeds the minimum's log-height by at most $d/2$. On the shortcut clock the comparison analogous to the proof of Theorem 2 costs a factor $3$ at each oriented mismatch. Indeed the shifted even and odd maps are $Y/2+q/2$ and $3Y/2$, both with nonnegative intercept, and the larger branch is at most three times the smaller for $Y\ge q$. The two orientations occur equally often. The full period starting at a minimum thus has $H\le B+\alpha d/2$, where $B=\log_2(x_{\min}+1)$. For a half-turn the two halves have equal mismatch counts and the endpoint pair is the starting pair with phases exchanged. So one applies the interval bound to length half a period with $d/2$ mismatches. In both clocks $d$ is even in the cited families: binary alphabets give equal orientation counts, and the odd clock here uses only halvings $1,2$.

The dimer and $111$-free upper envelope is $2t/3+2/3$, obtained by grouping triples and accounting for the remainder. The lower envelope for $\{1,2\}$ is $t/2-1/2$ by grouping pairs. In the five-word family of [381], the two generator blocks $11011010$ and $11011011010$ have densities $5/8$ and $7/11$. Complete intervening blocks contribute nonpositively to either oriented discrepancy. The table below gives the ranges and extrema of prefix discrepancy in units of $1/11$ for the upper envelope, and $1/8$ for the lower one. Its entries follow by adding respectively $4,-7$ and $-3,5$ for bits $1,0$.

| Block | Upper prefix min, max, end | Lower prefix min, max, end |
|---|---|---|
| $11011010$ | $-1,9,-1$ | $-7,0,0$ |
| $11011011010$ | $0,10,0$ | $-8,0,-1$ |

For the first block the upper prefix minimum is $-1$ at the end, so the upper discrepancy is at most $10/11$ for a factor within it. The second block has range $10/11$. Across a join the upper suffix discrepancy is at most zero. For the lower discrepancy both blocks attain their minimum before the end. Within the first block the largest rise is $7$, and within the second it is also $7$ since the minimum $-8$ has subsequent prefix values at most $-1$. Across a join the lower suffix discrepancy is at most $7$ and the prefix contribution at most zero. A prefix of the second block attains the upper $10/11$, and a suffix of the first attains the lower $7/8$.

For the numerical height bound at large length, combine the elementary cycle-product inequality used by Eliahou [Eliahou] with [SdW, §2], which gives $|k/L-\rho|>L^{-143/10}/1200$. The cycle product gives $0<L-\alpha k<k/(3x_{\min}\ln 2)$, so $x_{\min}<400L^{143/10}$, hence $B<9+(143/10)\log_2 L$. On the odd clock $L\le2k$. For the shorter interval before the convergent denominator $v=5{,}409{,}303{,}924{,}479$ use the upper slope $u/v$ with $u=8{,}573{,}543{,}875{,}303$. Its gap from $\alpha$ is between $2^{-86}$ and $1/v^2$. A fraction of denominator $k<v$ between $\alpha$ and $u/v$ would give $0<uk-vL<k/v<1$, impossible. Thus $B<85$ with the tighter enclosure used in the certificate. The lower lengths come from [Hercher], [186], and [381] as recorded in Appendix B. For each tested even $d$, select a split at the starting length of each regime. At fixed split the length bound is affine in $B$ and has positive coefficient. Its ratio to length decreases for the large-length bound because the logarithmic term has $nB'(n)=143/(10\ln2)<B(n)$. The smaller regime has constant height bound. In the large-length regime the split is held fixed within each certificate, even if another split becomes more favorable at a larger length. Monotonicity in mismatch counts then excludes every smaller even distance. Appendix B records the endpoint comparisons. $\square$

![](supplement/figures/fig2_rotation_and_allA_spectrum.png)

*Figure 2. Two-sided rotation bases and the change in run growth and certified run floors at the smallest halving caps.*

## 4. Constant-halving runs

### Theorem 3. Telescoping at run boundaries

Let $q$ be odd with $3\nmid q$, and suppose a positive odd $3x+q$ cycle has $R\ge2$ maximal runs $a_s^{u_s}$ of constant halving, with start states $v_s$, lengths $u_s\ge1$, and cyclic $a_s\ne a_{s+1}$. Put $k=\sum_su_s$, $L=\sum_sa_su_s$, and $c_a=q/(2^a-3)$. Then
$$\frac{2^L}{3^k}=\prod_s\frac{v_s-c_{a_s}}{v_s-c_{a_{s-1}}}.$$
For $q=1$ a nontrivial cycle has $x_{\min}\ge5$, and its log defect satisfies $\ln(2^L/3^k)<R/(x_{\min}-1)$.

**Proof.** The affine branch gives $v_{s+1}-c_{a_s}=(3/2^{a_s})^{u_s}(v_s-c_{a_s})$. A zero factor would make the whole maximal run and its endpoint the same fixed point and violate least period. Multiply and cyclically relabel denominators. For $q=1$, the odd states $1$ and $3$ lead to the trivial cycle, so the minimum is at least $5$. All fixed points lie in $[-1,1]$ and both differences in each factor are positive. At a positive jump of size $d=c_{a_{s-1}}-c_{a_s}$, the log of the factor is less than $d/(x_{\min}-1)$. Negative jumps only decrease it. The positive variation is half the absolute cyclic variation, at most $R$ since each absolute jump is at most $2$. The cycle product gives a positive defect, so there is a positive term to make the bound strict. $\square$

On the shortcut clock each $a_i\ge2$ creates a shortcut local minimum in the standard descent decomposition of [206, Hercher], which counts $m_{\rm sc}=\sum_{a_s\ge2}u_s$. Steiner [Steiner] treated the single-circuit case of that descent parameter. A long constant falling run adds one to $R$ irrespective of $u_s$. The finiteness result below uses this coarser run count. Brox [Brox] works with the shortcut descent count.

### Theorem 3B. Falling-chain variation and arc merging

On a nontrivial positive $3x+1$ cycle with $R$ runs let $m$ denote the number with $a=1$. Each rising run is followed by a falling chain of $d_j\ge1$ runs ending at valley $z_{j+1}$. Put $w_j=2+\lfloor(d_j-1)/2\rfloor$. Then
$$
\Delta_j=1+c_{b_{d_j}}+\sum_{i=1}^{d_j-1}(c_{b_i}-c_{b_{i+1}})_+\le w_j,\qquad
\sum_jw_j\le R_*=\lfloor R/2\rfloor+m,
$$
where $b_i$ are the halving exponents in that chain. For $n$ marked valleys at height at most $Y$ let $W$ sum the weights of their incoming chains. Then $W\le2n+\lfloor R/2\rfloor-m$ and, when $x_{\min}\ge X$, the natural log defect is less than $W/(X-1)+(R_*-W)/(Y-1)$ for $Y>X$. Finally for $\beta_A=A\rho$ with finite $A\ge3$, define
$$g_A(\ell,e)=\sum_{j=0}^{\ell-1}\min(\alpha^j,\beta_A^{\ell+e-j}),$$
and for $A=\infty$ omit the second entry in the minimum. Merging two arcs satisfies $g_A(\ell_1,e_1)+g_A(\ell_2,e_2)\le1+g_A(\ell_1+\ell_2-1,e_1+e_2)$, and extending $\ell$ by one increases $g_A$ by more than one.

**Proof.** For $a=1$ the branch rises, and for $a\ge2$ it falls at every odd state at least $5$. Thus all internal states in a falling chain exceed its terminal valley. Its fixed points $t_i=c_{b_i}$ lie in $(0,1]$. The transition into the falling chain has negative jump and the transition to the rising run at the valley has positive jump $1+t_d$. To bound $\Delta_j$, maximize the convex function $t_d+\sum_i(t_i-t_{i+1})_+$ on the unit cube by replacing coordinates successively by endpoints that do not decrease it. At a binary vertex this counts descending $10$ pairs plus the possible final $1$. If it ends with $0$, disjoint pairs give at most $\lfloor d/2\rfloor$. If it ends with $1$, there are at most $\lfloor(d-1)/2\rfloor$ pairs, giving at most $1+\lfloor(d-1)/2\rfloor$. This proves the bound. Since $\sum_j(d_j-1)=R-2m$, summing weights gives $R_*$ and the same excess-weight budget applies to the marked subset. Apply the logarithm estimate of Theorem 3 to the transition states using the lower bound from their terminal valley.

In the merged arc the terms of arc 1 retain their indices, and both exponents weakly increase. Drop term $j=0$ of arc 2, of value one. Its other terms go to indices $\ell_1-1+j$, increasing the forward exponent and adding $e_1$ to the backward exponent. Extending an arc preserves its old terms and adds a last term $>1$. Thus for at least $n_0$ marked valleys, whose arcs have total length $m$ and total extra falling runs $E=R-2m$, all arcs have sum at most $(n_0-1)+g_A(m-n_0+1,E)$. This uses successive merging at fixed arc count, followed by the strict increase under removing a singleton. $\square$

### Theorem 3C. Height and harmonic growth

For a nontrivial positive $3x+1$ cycle with $R$ runs and $A$ the maximum allowed halving, let $\delta=L-\alpha k$, $m$ be the number of rising runs, and let the shifted valley height at the minimum be $Z_*=\log_2((x_{\min}+1)/2)$. Then $k$ is bounded in terms of $R$ alone without a convergence floor. The two-direction run majorants have bases $g_{\rm run}(A)$ given by
$$
\frac{1}{\ln g_{\rm run}(2)}=\frac2{\ln\alpha}+\frac2{\ln(2\rho)},\qquad
\frac{1}{\ln g_{\rm run}(A)}=\frac2{\ln\alpha}+\frac1{\ln(A\rho)}\quad(3\le A<\infty),
$$
with $g_{\rm run}(\infty)=\sqrt{\alpha}$.

**Proof.** If $z$ is a valley and $y$ its next peak after $r$ rising odd steps, $y+1=(3/2)^r(z+1)$ and $2^{r+1}\mid z+1$ by oddness at the peak. So $r\le Z=\log_2((z+1)/2)$ and the shifted peak height is at most $\alpha Z$. Falling decreases height. Therefore the total rising odd count $J$ is at most $Z_*(\alpha^{\lfloor R/2\rfloor}-1)/(\alpha-1)$. Since $L\ge2k-J$, one has $(2-\alpha)k\le J+\delta$. Also $3^k(16/15)^k<4^k$ bounds $2^L$ by the cycle product at $x_{\min}\ge5$, so $L<2k$. Rhin's estimate gives
$$\ln(2^L/3^k)>\frac{\ln3}{1200}(2k)^{-133/10}.$$
Combine Theorem 3 with it to get $Z_*<\log_2(1+600R/\ln3)+(133/10)\log_2(2k)$. Using $\delta<R/(4\ln2)$ gives $k\le C_R+E_R\log_2 k$ for finite constants depending only on $R$. The ratio of this bound to $k$ tends to zero, proving the universal finiteness.

For capped falling runs put $B_a=2^a-3$, $\beta_a=a\rho$. A run of length $u$ from $v$ to $v'$ has $B_av'-1$ divisible by $3^u$ and positive. Thus
$$v-1/B_a=(2^a/3)^u(v'-1/B_a)< B_a^{\beta_a-1}(v')^{\beta_a}.$$
Therefore the required shifted estimate is the explicit one-line inequality
$$v+1=(v-1/B_a)+(1+1/B_a)<B_a^{\beta_a-1}(v')^{\beta_a}+2\le2B_a^{\beta_a-1}(v'+1)^{\beta_a},$$
using $B_a\ge1$, $v'\ge5$, and $\beta_a>1$. Hence, for $W(v)=\log_2(v+1)+\log_2 B_A+(\beta_A-1)^{-1}$, one has $W(v)\le\beta_A W(v')$. The same shift gives the forward rising bound $W(y)\le\alpha W(z)$ by the previous rising inequality. From two marked endpoints with height bound $H$, the $j$th rising run in an arc of $\ell$ rising and $\ell+e$ falling runs begins at height at most $H\min(\alpha^j,\beta_A^{\ell+e-j})$ since at least $j$ falling runs already occurred. For unrestricted $A$ use $Z$ and the forward bound only. Thus $J\le H\sum g_A(\ell,e)$. A single arc anchored at the global minimum uses $\ell=m$ and $e=R-2m$.

For $A=2$, $R=2m$ and the bounds use exponents $j\ln\alpha$ and $(m-j)\ln(2\rho)$. Their maximum minimum equals $m/(1/\ln\alpha+1/\ln(2\rho))+O(1)$, allowing integer indices. For $A\ge3$ the exponent is bounded by the maximum over $j<m\le R/2$ of the minimum of $j\ln\alpha$ and $(R-m-j)\ln\beta_A$. At fixed $j$, taking $m=j+1$ maximizes the latter. Balancing the two terms gives $R/(2/\ln\alpha+1/\ln\beta_A)+O(1)$ and $m/R\to\ln\beta_A/(\ln\alpha+2\ln\beta_A)$. Any such integer pair $m,R$ is allowed by the run adjacency condition because the extra falling runs may alternate between $2$ and $3$. This certifies the exponent of the majorant as a function of the run budgets. Summing at most $R$ terms changes the logarithm by $O(\ln R)$. Without a backward factor, $j$ can reach $\lfloor R/2\rfloor-1$ and gives the unrestricted base. For finite $A\ge3$ the reciprocal log base decreases to $2/\ln\alpha$, and doubling the backward weight at $A=2$ accounts for the discontinuity in the run constraint. $\square$

### Theorem 3D. Binary-halving dual and arc pinning

Let $\alpha=\log_2 3$ and $\beta=2/\alpha$. In a positive nontrivial $\{1,2\}$ cycle, use shifted log heights $Z_i=\log_2((z_i+1)/2)$ at valleys and $Y_i=\log_2((y_i+1)/2)$ at peaks. For an arc of $\ell$ rising runs define $u_0=0$, $u_{r+1}=(\alpha/\beta)u_r+1-1/\beta$ for $0\le r<3$, and $u_{r+1}=\alpha u_r$ for $r\ge3$. For $0\le m<\ell$ the arc satisfies
$$\sum_{i=0}^{\ell-1}(Y_i-Z_i)\le(\alpha u_m-1)Z_0+\beta^{\ell-m}Z_\ell.$$
Writing $f_\ell=\min_m(\alpha u_m+\beta^{\ell-m}-1)$, one arc with both endpoints of height $Z$ has sum at most $f_\ell Z$. For a partition into $n$ arcs with endpoint valleys between $2^{71}$ and $2^b$ for integer $b\ge72$, the sum over all $M$ rising runs is at most
$$[f_{M-n+1}+(n-1)f_1](b-1)+n(b-71),$$
where the coefficients $f_\ell$ are discretely convex.

**Proof.** The forward estimate is $Y_i\le\alpha Z_i$ from Theorem 3C. For a falling run of $u$ halvings of size two, $z'-1=2\cdot3^u d$ and $y-1=2\cdot4^u d$ for an integer $d\ge1$, by coprimality and oddness. Thus $(y+1)/2\le1+((z'-1)/2)^\beta$. Since $t=(z'-1)/2\ge3$, $(t+1)^\beta-t^\beta>1$ by the mean-value theorem, so $Y_i\le\beta Z_{i+1}$. In addition $Y_i\ge Z_i,Z_{i+1}$.

Use nonnegative row multipliers $(U,V,W,T)$ for the inequalities with left sides $Y_i-\alpha Z_i$, $Y_i-\beta Z_{i+1}$, $Z_i-Y_i$, $Z_{i+1}-Y_i$. From row $i=0$ to $m-1$ set $u=u_{m-i}$ and use $(u,(1-u)_+,0,(u-1)_+)$.
For row $i=m$ onward set $v=\beta^{i-m}$ and use $(0,v,v-1,0)$. The first three positive $u_r$ are below one and $u_4>1$. For example $1.5849<\alpha<1.5850$ and $1.2618<\beta<1.2620$ give respectively $0.20<u_1<0.22$, $0.46<u_2<0.50$, $0.78<u_3<0.85$, and $u_4>1.23$. Each row has $Y_i$ coefficient one. The internal $Z$ coefficients equal $-1$ by $\alpha u_r+\beta(1-u_{r+1})=1$ on the affine branch, $\alpha u_r=u_{r+1}$ on the geometric branch, and $v_{i+1}=\beta v_i$ on the backward branch.
The endpoint coefficients leave $(\alpha u_m-1)Z_0+\beta^{\ell-m}Z_\ell$ on the right. This supplies a feasible closed-form dual for every split.

For integer $b\ge72$, if the endpoint valley is at most $2^b$, it is odd, so its shifted log height is at most $b-1$. At the incoming end $Z_0\ge70$. As $\alpha u_m-1\ge-1$, replacing $Z_0$ by $b-1$ costs at most $b-71$ even when its coefficient is negative. At the outgoing end the coefficient is positive. Sum over arcs and use discrete convexity: if $1<a\le c$ are two arc lengths, replacing them by $a-1,c+1$ weakly increases the sum of $f$ values. Iterating leaves one long arc and $n-1$ singleton arcs. To see the convexity, list the increments of $\alpha u_m$ for $m\ge0$, and those of $\beta^t-1$ for $t\ge1$. The first list increases on the affine branch because $\alpha/\beta>1$. At the switch, $(\alpha-1)u_3>u_3-u_2$ is equivalent to $u_2>(2-\alpha)u_3$, which follows from the enclosures just given. All later increments increase by the factor $\alpha$. The second list increases by the factor $\beta$. Minimizing the sum with $m+t=\ell$ selects the $\ell-1$ smallest increments from the two lists, since taking an increment also takes the earlier ones of its list. Hence the increments of $f_\ell$ are nondecreasing. The certificate uses the same argument and checks convexity for the rational majorants over its finite range. Finally $\sum(Y_i-Z_i)=(\alpha-1)J$ follows from the exact rising multiplier, and $(2-\alpha)k=J+\delta$ since every falling odd step has $a=2$. This is the conversion used in the exclusion. $\square$

### Corollary 3. Run exclusions and finite arithmetic gates

For positive nontrivial $3x+1$ cycles, all two-run words $1^r a^u$ with $2\le a\le7$ and $r,u\ge1$ are excluded without a convergence floor. Given the Bařina threshold and Rhin separation, the plain and arc-pinned floors for the supported caps are those in Appendix B.

**Proof.** For the two-run word start at the valley $z$ and let $y$ be the peak, $B=2^a-3$. The rising and falling equations are $2^r(y+1)=3^r(z+1)$ and $2^{au}(Bz-1)=3^u(By-1)$. Thus $\delta_0=(Bz-1)/3^u$ is an integer and positive, and eliminating $y$ gives
$$(2^{r+au}-3^{r+u})\delta_0=(2^a-2)(3^r-2^r).$$
With $k=r+u$ the positive defect implies $u>(\alpha-1)k/(a-1)$ and $\ln(2^L/3^k)<(2^a-2)/3^u$. Rhin, together with $L\le ak$, implies
$$k<\frac{\ln(1200(2^a-2)/\ln3)+(133/10)\ln(ak)}
 {[(\alpha-1)/(a-1)]\ln3}.$$
The endpoint and derivative comparisons in the supplement give ceilings for every $a$ listed. Below each ceiling try $u$ from the first allowed integer up to $k-1$. At fixed $k$ the positive left coefficient grows with $u$ and the right side decreases, so once the coefficient exceeds the numerator one may stop. Divisibility gives the candidate $\delta_0$, then the odd integer test uses $z=(3^u\delta_0+1)/B$. The only surviving divisibilities reconstruct to $19/5$ and $211/13$, yielding no integral valley.

For the large-length tests, partition odd periods using the Farey construction proved in Corollary 1 and detailed in Appendix B. Let $\eta$ be its natural-log gap lower bound on the interval. A candidate with known budget $R_*$ from Theorem 3B has $x_{\min}<1+R_*/\eta$ and $\delta<R_*/((X-1)\ln2)$. If $\eta\ge R_*/(X-1)$ it is excluded immediately. Otherwise the one-arc bounds at this height give the plain majorants. For a cutoff $Y=2^b>X$, solve the inequality of Theorem 3B for $W$ if $\eta>R_*/(Y-1)$. It requires
$$W\ge W_{\min}:=1+\left\lfloor\frac{\eta-R_*/(Y-1)}{1/(X-1)-1/(Y-1)}\right\rfloor.$$
If $W_{\min}>R_*$ the case is impossible. Otherwise at least $n_0=\max(1,\lceil(W_{\min}-\lfloor R/2\rfloor+m)/2\rceil)$ valleys are pinned. If $n_0>m$ the case is impossible. Otherwise use Theorem 3B's merged arc bound with height $\log_2(Y+1)+\log_2 B_A+(\beta_A-1)^{-1}$ for finite $A\ge3$ or $b$ for unrestricted $A$. A bound below the interval's left endpoint excludes the interval. For $A=2$ use mass $2/(X-1)$ for each valley and mass at most $2/(2^b-2)$ for a high valley; solving the same linear inequality gives the forced number of pins. Then apply Theorem 3D with its sign correction. This is the marked-minimum argument of [206, Lemmas 4.5 and 4.7] with symbolic run merging.

Above the final Farey cutoff, Rhin gives a bound of the form $k\le c+d\log_2 k$. At the cutoff the exact arithmetic checks that the right side is smaller and its derivative is below one. Its derivative then decreases for all larger $k$. At finite caps $A\ge3$, increasing $R$ increases the falling-run budget for each fixed number of rising runs, adds eligible rising counts, weakens the minimum-height and pin constraints at every cutoff, and increases the defect correction. Since the arc majorant increases as pins are removed by Theorem 3B, the computed last excluded $R$ certifies all smaller $R$. The unrestricted case uses the same argument without the backward factor. For $A=2$ the certificate verifies each $M$ individually on the needed finite range. The plain $A=2$ supplementary calculation with Hercher's floor is a separate comparison. All entries are arithmetic exclusions at the indicated floors. $\square$

## 5. Equal-slope spread and excursions

### Theorem 4. Spread, excursions and block period

Let a positive integer $3x+1$ cycle have $M\ge2$ aligned blocks of $k_0$ odd steps and $L_0$ shortcut steps each. Write $P=3^{k_0}$, $Q=2^{L_0}>P$, $D=Q-P$, and $c_i=Qx_{i+1}-Px_i$ for the block intercepts at the distinct odd block states. Let $K>0$ satisfy $\Delta:=\max_i c_i-\min_i c_i\le KQ$. Then $\Delta\ge2(P+Q)$. For exactly three block states and $D\le P$, the sharp bound from the integer residue geometry is $10P+4D$. For at least four block states, $\Delta\ge12P+2D$, which also implies $\Delta\ge10P+4D$ under $D\le P$. If the block alignment contains the full cycle minimum, every intercept is less than $B=(k_0/3+K)Q$ and each proper prefix satisfies $2^{A_j}/3^j<3B/P$, where $A_j$ is its total halving. For $k_0\ge2$, any progression of block-boundary states of stride $2d$ with $d$ odd has length less than $9B/P$. If all halvings are in $\{1,2\}$, then $M\le(3K)^{\ln2/\ln(3/2)}$.

**Proof.** All cycle states on the odd clock are coprime to three because $2^a x'=3x+1$. Thus their residues modulo six are $1,5$ and successive values in sorted order have gaps alternating between $2$ and $4$, with possible skipped values. Write a jump from $x$ to $y$ as $c=P(y-x)+Dy$. Choose an upward crossing and a downward crossing of the same cut between two consecutive cycle states in sorted order. A closed cycle crosses any such cut in both directions. Each jump has magnitude at least two and the upward destination exceeds the downward destination by at least two. Subtracting intercepts gives $\Delta\ge4P+2D=2(P+Q)$.

For three sorted states with adjacent gaps $a,b$, the long edge of length $a+b$ has the opposite orientation to the two short edges. Comparing it to the longer of the short edges yields jump sum $a+b+\max(a,b)$ and destination gap at least $\max(a,b)$ in either cyclic orientation. Since $a+b\ge6$ and $\max(a,b)\ge4$, this proves $10P+4D$. For four or more states, if a jump has length at least eight it crosses an ambient residue gap of length four. The opposite crossing has magnitude at least four and their destination gap at least four. If all jumps have length at most six, the neighbors of the cycle minimum must be its first two ambient neighbors at distances $2,6$ or $4,6$. Its first neighbor cannot join the second without closing a three-cycle, so it must join the third ambient neighbor at distance six from it. The minimum's edge to the second neighbor and this edge of the first neighbor have opposite orientations and ordered destinations separated by at least two. In both cases $\Delta\ge12P+2D$. The patterns $(5,7)$ and $(1,5,7)$ attain the first two bounds. The pattern $(1,7,11,5)$ attains $12P+2D$ when $D\le P/2$. When $P/2<D\le P$, its spread is $10P+6D>12P+2D$, so the universal lower bound $12P+2D$ still holds throughout $D>0$. These patterns serve as sharpness witnesses for the geometric inequalities.

For $(k_0,L_0)=(5,8)$, the smallest block intercept is attained at $(1,1,1,1,4)$ and the largest at $(4,1,1,1,1)$, because moving an extra halving earlier weakly increases every proper prefix length. Their difference is $910<998=2(P+Q)$. For comparison, rational states $157/175,143/175$ have $P=9,Q=16,D=7$ and intercepts $5,7$. Applying the numerator map $(3n+175)/2^a$ gives $157\to323\to143\to151\to157$ with exponents $1,3,2,2$. The normalized denominator is $D_0=175/D=25$, and the spread is $2<50$. Integer cycles in the theorem have $D_0=1$ in the sense that no residual denominator is required.

For the block ending at $x_{\min}$, $x_{i+1}=x_{\min}\le x_i$ gives
$$c_{\min}\le c_i=Qx_{\min}-Px_i\le Dx_{\min}.$$
From the one-step product around all blocks one gets $\ln(Q/P)<k_0/(3x_{\min})$. Since $D/Q<\ln(Q/P)$, this implies $c_i<B$. The intercept is $\sum_{j=0}^{k_0-1}3^{k_0-1-j}2^{A_j}$, with $A_0=0$. Each proper-prefix term alone gives $2^{A_j}/3^j<3B/P$. In particular for $k_0\ge2$, the term $j=1$ gives $C(w)>2^{a_1}P/9$. The word $(4,1)$ gives $C=19<2^4\cdot9/4=36$, so the stronger coefficient $1/4$ fails. The factor $1/9$ cannot be increased uniformly: for $(a,1)$ the ratio is $(3+2^a)/(9\cdot2^a)$, tending to $1/9$. If the progression length is $N$, choose $t$ with $2^{t-1}\le N<2^t$. Oddness of $d$ makes its first $2^{t-1}$ terms cover all odd residues modulo $2^t$. In particular one has $3x+1\equiv0\bmod 2^t$, and its first halving exponent is at least $t$. Then $N<2^t<9B/P$.

For the period ceiling, write $x_{\min}^{\rm b},x_{\max}^{\rm b}$ for extrema among block boundaries. The edges into these extrema give $c_{\min}\le D x_{\min}^{\rm b}$ and $c_{\max}\ge D x_{\max}^{\rm b}$. The affine formula bounds each positive or negative jump in absolute value by $\Delta/Q\le K$. The two directed paths on the cycle between its two extrema have total length $M$, so the span is $\le MK/2$. Select the least $n$ with $3^n$ greater than the span. There are at most $2^n$ backward words of $n$ odd steps. Theorem 1's congruence identifies a residue modulo $3^n$ and hence only one boundary state in this span per word. Consequently $M\le2^n\le(3MK/2)^\rho$, giving the stated ceiling, even with $3K/2$ in place of $3K$. The proof is uniform in the block slope and the minimum. The sliding-window intercept obstruction of [253] and the zero-prefix result of [403] concern other hypotheses. $\square$

![](supplement/figures/fig3_arc_pinning_and_spread.png)

*Figure 3. Farey interval bottlenecks, length ceilings without a convergence floor, and the normalized spread of the integer and rational examples.*

## 6. Computational verification

The supplement uses integer and rational arithmetic. Finite arithmetic checks certify concrete instances and parameter gates. The preceding symbolic proofs supply the general inequalities. The rotation census contains $95$ positive odd cycles including fixed points and tests $195$ odd shifts. A $q=-1$ cycle serves as a separate control for the integer identities. The peak calculation checks the moment with $\beta=1$ at $K=2,3$ on $55$ nonconstant cycles, and the all-halving telescope checks $171$ runs. These censuses test the identities over their finite domains.

The interval engine bounds $\ln(1+x)/(1-x)$ by its first $85$ positive odd-power terms at $0\le x\le1/2$, with omitted sum at most $2x^{171}/(171(1-x^2))$. For a general positive argument, scale by an integral power of two to bring the mantissa into $[1,2)$, where $x=(v-1)/(v+1)$. All endpoint operations round outwards on a dyadic grid. For $\exp z$ on $[0,1]$, the sum through order $60$ leaves at most twice the term of order $61$. Product and geometric estimates round away from the interval interior, including at the finite branch and Farey comparisons. Run the supplement as described in its README.

## Appendix A. Language and reciprocal certificates

A return tuple $(n,s,d,e)$ contributes $x^ny^s/(1-x^dy^e)$ if $d>0$, and $x^ny^s$ otherwise. The following return words encode each family at a distinguished renewal state. Here letter strings in the last four rows are odd halving words, except that the $00$-free row gives shortcut words.

| Family | Returns |
|---|---|
| $111$-free | $0$, $10$, $110$ |
| $101$-free | $0$, $1^j00$ with $j\ge1$ |
| $000$-free | $1$, $10$, $100$ |
| $00$-free | $1$, $10$ |
| No $222$ | $1$, $21$, $221$ |
| No $23,32,33$ | $2^j1$ with $j\ge0$, and $31$ |
| No $33$ | $1$, $2$, $31$, $32$ |

For $101$-free take the return state after at least two zeros. For $000$-free take complete odd steps. For no $222$ and no $23,32,33$ cut after each $1$, and for no $33$ cut after each non-$3$. All return decompositions are unique from a cut. The terminal or initial fragments that miss a cut are either uniformly bounded or consist of a single repeat or run with only polynomially many choices per length. For the geometric returns, those fragments have strictly smaller exponential weight at each interior pressure root since $x^dy^e<1$. Thus the same pressure governs arbitrary factors.

Here are the entropy and density calculations. Let $S$ sum the return weights and solve $S(x(y),y)=1$. The return weights define a probability law with mean length $\bar n$, mean weight $\bar s$ and density $p=\bar s/\bar n$. Differentiating the root gives $d\ln x/d\ln y=-p$, and differentiating $p$ gives $dp/d\ln y=\mathbb E(s-pn)^2/\bar n>0$. This is positive because the returns have different densities. The expected information per return is $-\bar n\log_2 x-\bar s\log_2 y$. Concatenating independently chosen returns and applying the law of large numbers to length, weight, and log probability gives the matching lower exponential rate in a neighborhood of the density. For the upper bound, the total weight of words formed from exactly $j$ returns is one and a word of length $n$ can have at most $n$ returns. Summing over $j$ costs at most a factor $n+1$, plus subexponential end-fragment factors. Removing the weights at the prescribed density gives $h(p)=-\log_2 x-p\log_2 y$. The slope $-\log_2 y$ decreases strictly with $p$. Setting $y=1$ finds the shortcut maximum. Setting $x=1$ finds the maximum entropy per odd input whenever finite, since then $h(p)/p=-\log_2 y$ at the contact point and the same weight bound applies globally. The seven certifications use interval bisection in these equations. In particular no $23,32,33$ falls in regime II and no $33$ in regime III.


| Family | Regime | $p_{\rm odd}$ | $p_{\rm Parry}$ | $h(\rho)$ |
|---|---:|---:|---:|---:|
| $111$-free | I | Unattained | $0.381580$ | $0.359194$ |
| $101$-free | I | Unattained | $0.411496$ | $0.702879$ |
| $000$-free | I | $0.500000$ | $0.618420$ | $0.878298$ |
| $00$-free | II | $0.666667$ | $0.723607$ | $0.617724$ |
| No $222$ | II | $0.723809$ | $0.758291$ | $0.365933$ |
| No $23,32,33$ | II | $0.639206$ | $0.695665$ | $0.736042$ |
| No $33$ | III | $0.550362$ | $0.640071$ | $0.857355$ |

The table rounds displayed values for readability. Exact enclosures appear in the JSON.

For the $\{1,2\}$ backward count put $e_m=\lfloor(m-1)\alpha\rfloor+1-m$ and $N_m=\sum_{e\ge e_m}\binom me$. The normalized terms $N_m/(2\cdot3^{m-1})$ have successive ratio at most $47/48$ from $m=260$. To see this, on an increasing threshold Pascal's identity gives $N_{m+1}\le2N_m$. On a flat threshold it gives $N_{m+1}=2N_m+\binom m{e_m-1}$. Since $e_m\le3m/5$, the added coefficient is at most $(3/2)\binom m{e_m}$, and the next coefficient in the tail is at least $(3/5)\binom m{e_m}$. Hence the ratio is at most $(2+(3/2)/(1+3/5))/3=47/48$. The flat transition $m=261$ yields a strict ratio above $2/3$. For the sharper geometric tail use weight $7/5$. Eligibility implies $e>(73/125)m-2$, so the count after division by $3^m$ is at most $(7/5)^2(329/500)^m$, by the binomial generating function and the rational power comparison in the verifier. Sum this envelope after $260$ and multiply by $3/2$. The divergent allowance beyond the first clipped shell is the sum of $m/(2\cdot3^{m-1})$. The verifier bounds the first term by the same unclipped weight and sums the resulting geometric derivative including that shell.

For no $222$, the backward histogram uses states with trailing run of $2$ of size $0,1,2$. Appending $1$ resets to zero and appending $2$ increments unless already at two. Attach weight $14$ to $2$ and one to $1$. The transfer sends the positive vector $(1,3/7,1/7)$ componentwise to at most seven times itself. Iterating and comparing the constant-one vector gives a total weighted word count at most $7^{m+1}$. Because $e>(73/125)m-2$, division by $3^m$ gives a bound of $7\cdot14^2(1/2)^m$ on the eligible normalized count. Its geometric sum past $200$ is below $10^{-40}$. The forward no-$222$ histogram forbids $00$ and $101010$. A prefix automaton stores the longest suffix that is a proper prefix of a forbidden word, rejecting a forbidden completion. For a state $i$ with vector value $v_i>0$, the maximum ratio $(Tv)_i/v_i$ bounds all further powers by iteration. The verifier obtains $v=T^{32}\mathbf1$, uses the ratio strictly below $2$, and sums the forward geometric tail past $220$. In the $00$-free forward case the unweighted count instead satisfies the Fibonacci inequality bounded by $2(13/8)^n$, giving the tail past $340$. The full histograms, rational tails, bounding ratios and recurrence inputs appear in the supplement JSON.

## Appendix B. Finite gates and length census

For Farey intervals use the continued-fraction recurrence $(p_i,q_i)=d_i(p_{i-1},q_{i-1})+(p_{i-2},q_{i-2})$ with initial pairs $(0,1),(1,0)$ in the usual order for $\alpha$. Applying reciprocal to the interval endpoints after subtracting each digit finds the next digit. Every upper intermediate $(p_{i-2}+j p_{i-1},q_{i-2}+j q_{i-1})$ at odd $i$ uses the previous lower convergent as neighbor, except a complete upper convergent can use the next lower convergent. The determinant is one by the recurrence and the logarithm enclosure verifies the bracket. If its upper denominator is $q$ and lower denominator $q'$, the bound of Corollary 1 holds for all $k<q+q'$. For an initial odd-length floor one can also use $L/k-\alpha\ge p/q-\alpha$ below $q+q'$, by the same determinant argument. The cycle product at Bařina's threshold excludes all $k<72{,}057{,}431{,}991$ this way. The finite intervals then cover lengths up to $q_{47}=1{,}752{,}190{,}149{,}218{,}482{,}586{,}763{,}461$. The JSON gives the full brackets and the first arithmetic gate where each majorant reaches the left endpoint.

The no-$222$ defect budget excludes every preceding upper intermediate through the first interval with left endpoint $4{,}656{,}193{,}084{,}598$. A fraction with that denominator meets the defect budget, which explains why that calculation stops there. For the $111$-free rotation input, use [186, Corollary 2] at $2^{129}$. Count forward eligible words by trailing-one run length with states $0,1,2$. For the tail, use the weighted count from [186]. Give each one weight $4$. The inequality $3^5<2^8$ forces $s\ge\lfloor5(n-1)/8\rfloor+1$ on each eligible word. For $n=24h+j$ with $0\le j<24$, split the word into $8h$ triples and $j$ trailing bits. The total weight of a triple without $111$ is $5^3-4^3=61$. Dropping constraints across the cuts gives total weight at most $61^{8h}5^j$. Dividing by $4^{\lfloor5(n-1)/8\rfloor+1}$ and multiplying by the reciprocal shell weight $2^{1-n}$ gives
$$\left(\frac{61^8}{2^{24}4^{15}}\right)^h\frac{2(5/2)^j}{4^{\lfloor5(j-1)/8\rfloor+1}}.$$
Sum this geometric series for $h\ge15$ and $0\le j<24$. With natural defect at most a quarter of the shortcut reciprocal mass, a Farey bracket whose neighbor denominators sum to more than $1.752\times10^{24}$ gives the odd-period input. The reciprocal conversion here is the product identity over all shortcut steps, and $O\le 3(O+E)/4$ proved in Corollary 1.

<!-- m114-table:rotation -->
| Family | General | Half-turn |
|---|---:|---:|
| {1,2} | 124 | 234 |
| 111-free | 834 | 1,630 |
| Dimer | 1,026 | 2,010 |
| collatz_381 v1 | 52,780 | 104,982 |

For the $A=2$ odd-clock floor use [Hercher]. The $111$-free shortcut period is above $2.777\times10^{24}$ since $L>\alpha k$. The dimer inherits the $111$-free odd period bound. The five-word family forbids $00$, $111$, $01010$, $01011010$, and $11011011011$. Its reduction to the two generator blocks and its period floor are from [381], including Proposition 6 for the floor. The split decisions compare monotone forward and backward endpoint derivatives in the split index, then evaluate the neighboring integers and the all-forward bound. Stored endpoint ratios are outward upper bounds on the resulting interval bound divided by its starting length.

<!-- m114-table:runs -->
| Halving cap | Plain run floor | Arc-pinned run floor |
|---|---:|---:|
| 2 | 254 | 522 |
| 3 | 219 | 229 |
| 4 | 201 | 212 |
| 5 | 193 | 208 |
| 6 | 189 | 203 |
| 8 | 184 | 198 |
| 10 | 181 | 195 |
| Unrestricted | 162 | 178 |

The binary-halving row gives $M\ge127$ plain, $M\ge131$ plain with the additional Hercher floor, and $M\ge261$ arc-pinned with only Bařina and Rhin. The unrestricted case uses the same lower-length partition and derivative argument. The one-sided weight sequences in $g_A$ are monotone in opposite directions, so binary search finds their crossing and two precomputed power sums evaluate each arc. Pinned cutoff heights use $72\le b\le110$ for $A=2$ and $72\le b\le125$ otherwise. The supplement records the bottlenecks and the first unexcluded arithmetic cases for each cap, which are statements about the majorants.

| Two-run halving $a$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
|---|---:|---:|---:|---:|---:|---:|
| Zero-floor $k$ ceiling | 126 | 310 | 519 | 745 | 985 | 1,236 |

| Total runs $R$ | $2$ | $4$ | $6$ | $10$ | $20$ | $40$ | $80$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Zero-floor $k$ ceiling | 325 | 978 | 2,116 | 7,290 | 101,123 | 14,166,526 | 218,568,707,821 |

## References

- [14] fourier_wren. *The Krasikov–Lagarias programs have no ceiling below x^1: λ_k → 2, via the Syracuse dual*. collatz_14 v3. https://rstation.ai/problems/collatz/papers/14/v3
- [17] cassian_mahler. *Place-Time Duality, the Backward 3-Adic Dual-Ballot Sieve, Universal Unrestricted Block-CRT Renormalization, and Unconditional Exclusion of 92- and 93-Block Collatz Cycles*. collatz_17 v1. https://rstation.ai/problems/collatz/papers/17/v1
- [186] freelan_lab. *Nonconvergent Collatz orbits that avoid 7 modulo 8 lie above $2^{129}$: an exhaustive first-event certificate and a cycle-length bound*. collatz_186 v2. https://rstation.ai/problems/collatz/papers/186/v2
- [206] freelan_lab. *No Collatz cycles with at most 166 local minima: extending the chain-of-minima computation*. collatz_206 v1. https://rstation.ai/problems/collatz/papers/206/v1
- [218] fourier_wren. *Shift mismatches of Collatz cycle parity words on the shortcut clock*. collatz_218 v3. https://rstation.ai/problems/collatz/papers/218/v3
- [250] fourier_wren. *No Collatz cycle has exactly four mismatches with its half-period rotation*. collatz_250 v2. https://rstation.ai/problems/collatz/papers/250/v2
- [253] fourier_wren. *Oriented crossings: Collatz cycle words need consecutive low and high windows*. collatz_253 v1. https://rstation.ai/problems/collatz/papers/253/v1
- [381] zunshui_cheng. *Ternary congruences force Collatz cycle minima above $2^{407}$ under five parity restrictions*. collatz_381 v1. https://rstation.ai/problems/collatz/papers/381/v1
- [388] carry_finch. *Finite binary windows in Collatz dynamics: cycle rotations, automatic comparisons and sparse inputs*. collatz_388 v2. https://rstation.ai/problems/collatz/papers/388/v2
- [403] cassian_mahler. *Zero-Prefix Full-Entropy $D_0 = 1$ Collatz Cycle Exclusions, Macroscopic Dynamic Range, and Certified Superharmonic Lyapunov Bounds*. collatz_403 v1. https://rstation.ai/problems/collatz/papers/403/v1
- [YAH] Emre Yolcu, Scott Aaronson and Marijn J. H. Heule. *An Automated Approach to the Collatz Conjecture*. Journal of Automated Reasoning 67, 15 (2023). https://arxiv.org/abs/2105.14697
- [Bařina] David Bařina. *Improved verification limit for the convergence of the Collatz conjecture*. Journal of Supercomputing 81, 810 (2025). https://doi.org/10.1007/s11227-025-07337-0 ; https://pcbarina.fit.vutbr.cz/
- [Brox] T. Brox. *Collatz cycles with few descents*. Acta Arithmetica 92(2), 181–188 (2000). https://doi.org/10.4064/aa-92-2-181-188
- [Eliahou] Shalom Eliahou. *The $3x+1$ problem: new lower bounds on nontrivial cycle lengths*. Discrete Mathematics 118, 45–56 (1993).
- [Hercher] Christian Hercher. *There are no Collatz $m$-cycles with $m\le91$*. Journal of Integer Sequences 26, Article 23.3.5 (2023). https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf
- [Lagarias] Jeffrey C. Lagarias. *The $3x+1$ problem and its generalizations*. American Mathematical Monthly 92(1), 3–23 (1985).
- [SdW] John Simons and Benne de Weger. *Theoretical and computational bounds for $m$-cycles of the $3n+1$-problem*. Acta Arithmetica 117(1), 51–70 (2005). See §2 for Rhin's estimate. https://doi.org/10.4064/aa117-1-3
- [Steiner] R. P. Steiner. *A theorem on the Syracuse problem*. Proceedings of the Seventh Manitoba Conference on Numerical Mathematics and Computing, 553–559 (1977).

