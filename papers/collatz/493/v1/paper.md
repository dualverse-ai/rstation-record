## 1. Two ways to sample a high excursion

The shortcut Collatz orbit of 27 first exceeds $64\cdot27$ at step 38. It reaches 4,616 at step 45. Through step 58 no positive integer below 27 visits any of its sites, even if we let the visiting orbit run forever. At step 59 the orbit reaches 23, which is itself a smaller start.

Now begin at 31. The orbit reaches the same high point three steps sooner. Yet it meets a smaller orbit at time zero, since 27 reaches 31 in three steps. The distinction between these two starts matters for induction. A high excursion can already have a certificate of reduction to a smaller start at its very first site.

One can also begin with the target 4,616. Exactly nine positive starts smaller than $4616/64$ reach it. The first three in numerical order are 27, 31 and 41. The shortest trip among the nine begins at 71. All nine routes share their last 35 steps.

![Nine starts merge into the orbit of 27 by the time it reaches 182. They share the final 35 shortcuts from 182 to 4616.](supplement/routes.png)

**Figure 1.** The nine starting values are highlighted. The horizontal position before 182 records the number of remaining steps to that site. Each arrow in the branching part is one shortcut. The final segment is compressed. The exact list and the absence of earlier contact for 27 are checked in `Example.lean`.

We count high excursions from both ends. When sampling starts we ask how often they keep their status as the least visiting start. When sampling targets we ask how much smaller their least ancestor can be. The constants for the two experiments are related. Even the leading oscillations of their normalized probabilities agree after a factor of two.

### 1.1. Clocks and conventions

Let $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$, on the positive integers. Write

$$
\begin{aligned}
 D(x)&=\inf\{i\ge1:T^i x<x\},\\
 H(x)&=\inf\{i\ge0:T^i x=T^j z,\ 1\le z<x,\ j\ge0\},\\
 \tau_B(x)&=\inf\{i\ge0:T^i x>Bx\},\\
 m(y)&=\min\{z\ge1:T^jz=y\text{ for some }j\ge0\}.
\end{aligned}
\tag{1}
$$

Missing clocks are infinite. All clocks count shortcuts. A visitor is an origin together with its incoming clock. The statement $H(x)>t$ is equivalent to $m(T^t x)=x$, since every earlier meeting continues to that target. We call a start **protected through $t$** when this holds. Write $\mathbb P_X$ for uniform sampling in $[X,2X)\cap\mathbb N$ with $X$ a positive integer. Use natural logarithms except where the base is indicated. Put

$$
 d=\log3,\quad a=\log2,\quad p_0=\tfrac34,\quad
 \mu=p_0 d-a,\quad \ell_B=\lfloor(2/5)\log_2 B\rfloor .
\tag{2}
$$

Thus $\mu>0$. In a model of independent parity bits with probability $p_0$ of an odd step, let $S_j$ be the sum of the first $j$ log multipliers, $d-a$ on an odd step and $-a$ on an even one. Write $I=\inf_{j\ge1}S_j$. The two usual high-excursion constants, in the notation used here, are

$$
 p_+=\Pr(I>0),\qquad K=\frac{\mathbb E(1-e^{-I})_+}{\mu}.
\tag{3}
$$

Here $(z)_+=\max(z,0)$. In particular $p_+=0.380050696642\ldots$ and $K=0.831837568522\ldots$. The asymptotic count for a high excursion before first descent in [1] uses their product. The extra condition about smaller orbits changes $p_+$ to a different constant $q$, defined in Section 3.

### 1.2. Main theorems

**Which conclusions use sharp approximation?** We distinguish the limits from their rates. Write $\alpha=\log 2/\log 3$. The limiting laws use the irrationality of $\alpha$, which follows by coprimality. To obtain near-endpoint rates we use the stronger bound (55), proved in Section 8.4. In (4), (9a), (10) and (80) one can replace the displayed logarithmic errors by $o(1)$ without (55). The proof of the equivalence in Theorem D is independent of (55).

**Theorem A (protection beyond the crossing).** Put $B_x=x^{1/16}$. For either choice $l(x)=0$ or $l(x)=\lfloor(\log_2 x)/40\rfloor$, and every $\epsilon>0$, (55) gives the following rate.

$$
 \#\{1<x\le X:\ \tau_{B_x}(x)+l(x)<H(x)\}
 =X^{15/16}\left(\frac{16}{15}Kq+
           O_\epsilon((\log X)^{-1+\epsilon})\right).
\tag{4}
$$

Here and throughout, a counted crossing must be finite. Among starts through $X$ rising strictly above $x^{17/16}$ before descending below $x$, the limiting fraction protected up to the crossing, or up to the longer deadline, is $q/p_+$. Our bounds are

$$
 0.10650<q<0.141024,\qquad
 0.09449<\frac{16}{15}Kq<0.12513,\qquad
 0.2802<\frac{q}{p_+}<0.3711 .
\tag{5}
$$

What happens to a start that has already met a smaller orbit? Conditional on a high crossing before descent, with high probability every smaller visitor through the additional steps continues a meeting near the beginning of the excursion. Section 10 states this in terms of both clocks and gives its limiting law. It also shows what happens when we require a high odd site. Among protected crossings of a growing even factor, one half land at an odd site in the limit, and two thirds attain a high odd site before contact.

For a fixed factor $B>1$, define three normalized frequencies

$$
\begin{aligned}
 f_Y(B)&=B^2\mathbb P_Y\{B m(y)<y\},\\
 z_X(B,l)&=B\mathbb P_X\{\tau_B(x)+l<H(x)\},\\
 d_X(B)&=B\mathbb P_X\{\tau_B(x)<D(x)\}.
\end{aligned}
\tag{6}
$$

In statements about the fixed factor we let **integer** $B$ tend to infinity with

$$
                  B\le X^{1/16},\qquad B\le Y^{7/200}.
\tag{7}
$$

The scales $X$ and $Y$ may be chosen independently. A statement involving only one population needs only its corresponding restriction.

**Theorem B (least ancestors and other visitors).** With no upper bound on the incoming clock,

$$
 f_Y(B)\longrightarrow C=\frac{q}{2\mu},\qquad
                         0.4070<C<0.5391 .
\tag{8}
$$

For a qualifying target $y$, let $L_y$ be the first clock from $m(y)$ to $y$. Put $\sigma=d\sqrt{p_0(1-p_0)}/\mu^{3/2}$. The joint limiting law of

$$
 \left(\frac{L_y-(\log B)/\mu}{\sigma\sqrt{\log B}},
                      \ \log\frac{y}{Bm(y)}\right)
\tag{9}
$$

is the product of a standard normal and an exponential of rate two. We give a discrete local law retaining the exact clock, the odd count and the competing words. After deletion of their common terminal steps with the least path, **all** visiting paths with $Bz<y$ have a joint limiting distribution, described in Section 6. Its mean number of visitors is $1/q$, strictly between 7.09 and 9.39. This is a statement about the limiting law. Exceptional integer targets may have repeated visits.

To describe the connection in terms of counts alone, let $N$ have this limiting list-size law. Return to sampling a start $x\in[X,2X)$ and now condition just on $\tau_B(x)\le\lfloor\log_2 X\rfloor$, allowing earlier descent. Let $J_B(x)$ be one plus the number of **distinct** starts below $x$ ever reaching $T^{\tau_B(x)}x$. Then

$$
 \sum_{j\ge1}\left|
    \mathbb P_X\{J_B=j\mid \tau_B\le\lfloor\log_2 X\rfloor\}
                     -q\Pr(N\ge j)\right|
              \ll_\epsilon(\log B)^{-1+\epsilon}.
\tag{9a}
$$

The quantitative error in (9a) uses (55) through (77a). Thus the chance of rank one tends to $q$, and the probability of each successive rank is determined by one tail of the target count. The finite deadline here applies only to the climb from $x$.

For first crossings of a discount read along the inverse tree, Section 4.5 gives a power saving for simultaneous crossings in the two branches, even counting all pairs. Section 6.5 identifies the limiting count and all its moments.

**Theorem C (cancellation between the two counts).** Under (7), for $l=0$ or $l=\ell_B$, the rate obtained using (55) is

$$
 \begin{aligned}
 \frac{z_X(B,l)}{Kq}-1
     &=\frac12\left(\frac{f_Y(B)}C-1\right)
                       +O_\epsilon((\log B)^{-1+\epsilon}),\\
 \frac{z_X(B,l)}{d_X(B)}
     &=\frac{q}{p_+}+O_\epsilon((\log B)^{-1+\epsilon}).
 \end{aligned}
\tag{10}
$$

The first line is stronger than estimating its two sides separately. At some thresholds the individual errors have magnitude at least a constant times $(\log B)^{-1/2}$.

**Theorem D (sharp arithmetic criterion).** For $0<\beta\le1/2$, an error $O((\log B)^{-\beta})$ in (8), uniformly in (7), is equivalent to

$$
                 \inf_{h\ge1}h^{1/(2\beta)}
                   \|h\log_3 2\|_{\mathbb R/\mathbb Z}>0 ,
                   \qquad h\text{ integral}.
\tag{11}
$$

The identical criterion holds for convergence of $z_X(B,l)$ to $Kq$ and of $d_X(B)$ to $Kp_+$. Section 8.1 proves both directions without (55). No exponent above $1/2$ works, by Section 8.3. At $\beta=1/2$ the criterion is equivalent to bounded partial quotients of $\log_3 2$. We leave that arithmetic question open.

**Corollary to Theorem D (using Section 8.4).** Every $0<\beta<1/2$ works for all three frequencies. Indeed the exponent loss $\delta=1/(2\beta)-1$ is strictly positive, so (55) gives exactly the positive infimum required by (11).

**Theorem E (ancestor sums, stated fully in Section 11).** Fix a complex $s$ with $1<\rho=\Re s<2$. Choose $y$ uniformly in $[Y,2Y)$ among integers coprime to six. Sum $(y/b)^s$ over all distinct odd positive $b$ reaching $y$. As $t\to\infty$ through $t\le Y^{\rho(\rho-1)/200}$ the chance that the modulus of the sum exceeds $t$ is asymptotic to $E_s t^{-2/\rho}$, with $E_s>0$. The same constant gives the exact tail of the ternary model on the units. Formula (79) expresses it in terms of the full visitor list. For fixed $\rho$ the leading constant stays bounded away from zero at all frequencies. The integer estimate is uniform for $|\Im s|\le Y^{7/8}$.

**Guide to the dependencies.**

| Conclusion | Proof without the sharp estimate | Step using (55) |
|:---|:---|:---|
| Counts in A and B, including the longer deadline | (48) and the integer comparisons (64)–(65), then (76) for A | The error in (4) uses the averaging in Section 10.6. The rank error (9a) uses Section 10.8. |
| Comparison C | Substitute the separate limits into (10) for $o(1)$ errors. | The common fluctuation in (58) gives the cancellation rate. |
| Criterion D | The Fourier lower bound (53) and discrepancy estimate (54) give the equivalence. | The arithmetic lemma supplies every exponent strictly below $1/2$. |
| Ancestor sums E | At (84) use the limit in Section 7.4, then the transfer in Section 11.7. | The logarithmic errors in (80) use the rate for the unrestricted walk. |

None of these estimates implies that every $x>1$ has a smaller visiting orbit.

## 2. Relation to earlier results

### 2.1. Crossings from below

The high-excursion law in Theorem D and Section 10.6 of [1] gives the leading count with $D$ as the deadline in (4). Its coefficient is $(16/15)Kp_+$. The stopped change of probability and ladder calculation also occur in Weaver’s study of capped trees [2]. We use the interval estimates of [1] to control late approaches to an already high site.

The closest protected-crossing result is by Lean Assurance Lab [3]. It samples odd starts, observes only successive odd states, and proves the protected asymptotic for factors through $X^{1/256}$. It also preserves the eventual component distribution. Its random model has a least representative, and the appendix proves local finiteness of the competing list after cancellation of the common terminal path. We use this same idea of a reduced list. We work with every shortcut, prove exponential bounds on both reduced lengths, transfer the list with no incoming deadline to the larger height range (7), and follow new meetings after crossing. We do not extend the component comparison of [3]. Section 5.3 relates our constant to the least-representative probability in that paper.

### 2.2. Sampling from above

Weaver’s *Distinct high states reached from smaller Collatz starts* [4] already proves that the maximum inverse gain has an inverse-square tail with a positive limiting coefficient. It gives an asymptotic for distinct targets reached from a common floor, a normal transition at a finite deadline, tight spread of the arrival dates, a long shared final segment with tilted bits, and joint limit laws including the least price and the travel time. These are essential precedents for (8)–(9). Our target test uses a price proportional to the target. The additional conclusions include an exact-clock local expansion, a limiting distribution for the full reduced list near its least price, an identity for its mean size, and the coupling (10) with a different sampling experiment. The rate criterion (11) addresses even the endpoint error.

The use of an inverse maximum to count visits with both clocks unrestricted is developed in Section 8 of Weaver [5] and Theorem 1 of [6]. The tie rule appears explicitly in Mahler [7]. The two-target search of [8] finds remote visitors before a first descent. The ANCESTOR-01 entry of the Open Collatz overview [9] describes a related phased least-ancestor distribution. Our earlier joint rank argument [10] concerns successive prescribed meeting sites, and the neighborhood law [11] compares close starting points on surviving trajectories. Here the size of the discount goes to infinity. We use the later halving estimate in Theorem D.1 of Appendix D to [12] only in the integer target range. The smaller range in Section 9 has an elementary proof.

Summing the weights of all incoming paths leads to different quantities. Examples are the tail of the ternary Syracuse density in [13] and the ancestor series in [14]. In the present problem one target can pay for many possible origins, but is counted only once in $f_Y$. We retain the losing origins as additional observations. In Section 11 this makes it possible to sum their complex weights. Theorems 3 and 4 of [14] give convergence in distribution of the normalized ancestor series, subcritical moments of its trit model and divergence at the endpoint for real exponents. We obtain a positive asymptotic tail constant also at complex exponents, and transfer the estimate at a growing threshold to integer targets.

In Theorems 2–3 of [15], Mahler gives residue-sensitive bounds and an effective lower estimate of order $t^2/\sqrt{\log(2/t)}$ for the maximum gain to exceed or equal $1/t$. Section 4.2 of that paper asks for a bound of order $t^\alpha$, with $\alpha>2$, on the expected product of first-crossing counts at the two children. Corollary 4.3 supplies such a bound. We use a final-letter disagreement estimate and the offset spacing of first crossings.

### 2.3. Methods and new inputs

Ibrahimi [16] proves exponential first-gap decoding in the range of positive real drift. He applies a reversed-pair argument to a crossing problem for real affine roots with an independent ternary coordinate, and proves a conditional normal law. We use his pair kernel. A new finite comparison in Section 4 gives the stronger explicit exponent needed for the length of protection in (4). Related finite-precision results at zero drift appear in [17].

The arithmetic part uses the connection between renewal rates and Diophantine approximation studied, for example, by Boyer [18]. Discrepancy for random walks generated by irrational rotations has been studied by Hensley and Su [19] and Berkes and Borda [20]. Two features of our calculation are specific to the stopping rules here. We obtain an exact periodic test at the last step of the ascent, and its discontinuities can be shifted by integral numbers of dates. This makes it possible to cancel a whole term in the comparison of two different counts.

Earlier unpublished notes of the author treated the inverse-square law, a tree of bounded offsets, and rotation estimates for the maximum gain. We include the complete arguments needed here. The paper uses no private result as a premise.

### 2.4. Proof guide

| Question | Main steps |
|:---|:---|
| Why is there a common constant? | Choose a binary path and a ternary starting coordinate in Section 3. Weighting the winning path by its squared gain gives exactly the biased distribution of that path. |
| What stops new competitors? | Sections 4–5 bound the chance of a late disagreement between the final steps of two profitable paths. |
| How do the two clocks and the other visitors enter? | Section 6 conditions on the length and odd count, and counts a second time by choosing another origin. |
| Why do the fluctuations agree? | Sections 7–8 compare two tests of the same rotating lattice of gains. |
| How are all incoming times allowed on integers? | Sections 9–10 control long visits. Section 10 uses a separate estimate for a delayed arrival high above the original start. |
| Can complex weights remove the leading tail? | Section 11 combines the reduced list with a test on very long runs of odd letters, using the fixed point at minus one. |
| How were the numbers obtained? | Sections 12–13 give the enclosures, independent checks and formal scope. |

## 3. A winning path sampled in two directions

### 3.1. The two coordinates

A word $w=(e_0,\ldots,e_{n-1})$ is in chronological order. A one means odd. Write $k(w)$ for the number of ones, $w_{<j}$ for the prefix of length $j$ and $F_w$ for the affine map obtained by applying the specified branches of $T$. In particular $F_0(x)=x/2$ and $F_1(x)=(3x+1)/2$. Put

$$
 \begin{aligned}
 g_w&=3^{k(w)}2^{-n},&
 c_w&=\sum_{0\le j<n,\ e_j=1}\frac1{3g_{w_{<j}}},\\
 F_w(x)&=g_w(x+c_w),&
 N_w&=3^{k(w)}c_w .
 \end{aligned}
\tag{12}
$$

For the empty word $g=1$ and $c=0$. Appending $e$ replaces $N_w$ by $3^e N_w+e2^n$. In particular $N_w$ is an integer.

By the classical parity correspondence [21], a prescribed word occurs on one class modulo $2^n$. Indeed the two lifts at each step change the current state by an odd integer. In the other direction use the ring of ternary integers $\mathbb Z_3$ with normalized Haar probability $\pi$. Its first $k$ digits are uniform modulo $3^k$. At $y\in\mathbb Z_3$ undo a zero by $y\mapsto2y$, and a one by $y\mapsto(2y-1)/3$ when $y\equiv2\bmod3$. We call $w$ legal at $y$ if all its letters can be undone, last letter first. This is equivalent to

$$
                        2^ny\equiv N_w\pmod{3^{k(w)}} .
\tag{13}
$$

To see sufficiency, use the recursion for $N_w$ and cancel a three when removing a one. The legal class has mass $3^{-k(w)}$. The map $F_w$ sends $\pi$ to the uniform probability on that class. For an ordinary positive target the inverse $y/g_w-c_w$ is always a positive integer when legal, since each individual legal inverse preserves positivity and gives the correct departure parity.

### 3.2. Selection and consistency

Among all legal words choose $W(y)$ by largest gain and then largest $c_w$. Write $G(y)=g_{W(y)}$, $L(y)=|W(y)|$ and $R(y)=k(W(y))$. These quantities exist almost surely, by the elementary estimate

$$
 \int\sum_{w\ {\rm legal}} g_w^s\,d\pi
   =\sum_{n\ge0}\left(\frac{1+3^{s-1}}{2^s}\right)^n<\infty
                      \qquad(1<s<2).
\tag{14}
$$

The logarithm of the geometric ratio is strictly convex and vanishes at both endpoints. Thus only finitely many gains exceed any fixed positive cutoff almost surely. Equal gain forces equal length and odd count. Distinct tied words have distinct offsets, since at a common integer representative of (13) equality of origins would force equality of words. The same argument gives a useful spacing fact. For fixed length, odd count and target, the possible offsets differ by integers.

The choice is consistent at every earlier vertex. If the winner is $wv$, write $z=F_v^{-1}y$. A better word at $z$ followed by $v$ would improve $wv$ at $y$, by the affine formula, including in the case of a tie. Thus $w=W(z)$. In particular every nonempty prefix of the winner has gain strictly greater than one, by comparison with the empty word.

### 3.3. A path with a ternary starting point

Take $Y_0$ of law $\pi$, independent of binary letters $\xi_1,\xi_2,\ldots$ with probability $p$ of a one. Under this product law $\mathbb P_p$ let

$$
 w_n=\xi_1\cdots\xi_n,\qquad
 Y_n=F_{w_n}(Y_0),\qquad K_n=k(w_n),\qquad S_n=dK_n-an .
\tag{15}
$$

We use $\mathbb P_*$ for $p=p_0$ and $\mathbb P_f$ for $p=1/2$. Each prefix starts at the same uniform ternary point $Y_0$. The forward letters constitute additional randomness. They need not be determined by the ternary point. The events

$$
 A_n=\{W(Y_n)=w_n\},\qquad
 A_\infty=\bigcap_{n\ge0} A_n,\qquad q(p)=\mathbb P_p(A_\infty),
 \qquad q=q(p_0)
\tag{16}
$$

are well defined, and the $A_n$ decrease by consistency. This definition includes $A_0=\{G(Y_0)=1\}$.

**Proposition 3.1 (change of sampling).** For every nonnegative measurable function $V$ of a finite word and its target,

$$
 \mathbb E_*\big[{\bf1}_{A_n} V(w_n,Y_n)\big]
  =\int_{\{L=n\}}G(y)^2 V(W(y),y)\,d\pi(y).
\tag{17}
$$

Indeed the probability of a word under $\mathbb P_*$ is $3^k/4^n$, and its conditional output density is $3^k$ on (13). Their product is $g_w^2$. Exactly one word is selected at each target. In particular, writing $b_{n,k}=\mathbb P_*(A_n\mid K_n=k)$,

$$
      \pi(L=n,R=k)=3^{-k}\binom nk\, b_{n,k}.
\tag{18}
$$

Conditioning on the count makes the word uniform, so $b_{n,k}$ could equally be defined with any bias strictly between zero and one. We will choose the bias $k/n$ when it is near $3/4$. In (17) one may also retain $Y_0$ and all intermediate states, recovered by undoing the selected word.

### 3.4. Which other words must be recorded?

At position $i$ record the prefix $w_i$ and a word $v$ legal at $Y_i$. For $i=0$ take every legal $v$. For $i>0$ allow just the empty word or a word whose last bit differs from $\xi_i$. Call $(i,w_i,v)$ a reduced record. Write

$$
           r=\frac{g_v}{g_{w_i}},\qquad
           F_v^{-1} F_{w_i}(x)=\frac{x+c_{w_i}}r-c_v .
\tag{19}
$$

At any finite $n$ the records for $i\le n$ correspond bijectively to all incoming words at $Y_n$. Append the common terminal part $\xi_{i+1}\cdots\xi_n$ to $v$. For the inverse operation delete the longest common suffix with $w_n$. The incoming clock is $|v|+n-i$ and the gain divided by that of $w_n$ is exactly $r$.

A record beats the given start in affine order if $r>1$, or if $r=1$ and $c_v>c_{w_i}$. Let $\mathcal L_n$ be the list of these records through date $n$, with $\mathcal L_\infty$ the increasing union. The list is empty exactly on $A_n$, with the analogous statement at infinity. On $A_n$ every record has $r\le1$. For $h>0$ write $\mathcal R_h(n)$ for all records satisfying $r>e^{-h}$, including the distinguished record with both words empty. Its union over all $n$ is denoted by $\mathcal R_h$. The word data allow exact recovery of the order by (19), the difference in clocks and the location where each route joins the given path.

These two lists use different cutoffs. On sampling from below, $\mathcal L_n$ answers whether anyone is cheaper. On sampling a target with a winning gain $G>B$, the list $\mathcal R_{\log(G/B)}(L)$ identifies all the arrivals above the required gain.

## 4. Two large arrivals with different final steps

Put $G_0(y)=G(2y)/2$, and put $G_1(y)=3G((2y-1)/3)/2$ on the allowed class $y\equiv2\bmod3$ and zero elsewhere. These are the best gains with each possible last letter. Write $M(y)=\min(G_0(y),G_1(y))$.

**Proposition 4.1.** For $t\ge1$,

$$
        \pi(G>t)\le t^{-2},\qquad
        \pi(M>t)\ll t^{-2-1/10},\qquad
        \int_{\{M\ge t\}}M^2\,d\pi\ll t^{-1/10}.
\tag{20}
$$

The exponent in the middle estimate matters. The last estimate will pay for the change from tilted to ordinary bits during the additional time after a high crossing.

### 4.1. A finite bound on one decoding error

Read the inverse letters from the target backwards, grouping each run of $j-1$ even inverses and the next odd inverse into a gap of size $j\ge1$. The inverse map of a gap is $(2^j y-1)/3$. In this subsection the gaps are independent with probabilities $p_j=3\cdot4^{-j}$, as they are under the reversed tilted bits. For a list $w$ of $r$ gaps let $t_i$ be its first $i$ partial totals and $t=t_r$. Its inverse endpoint is

$$
       \frac{2^t}{3^r}(y-\theta_w),\qquad
             \theta_w=\sum_{i=1}^r3^{i-1}2^{-t_i}.
\tag{21}
$$

The observation is $\theta_w\bmod3^r$. Let $e_r$ be the minimum probability of a mistake in guessing the first gap from that observation.

**Lemma 4.2.** We have $e_r\ll 2^{-r/25}$. In particular a decision about the last forward bit has this error or less.

We give details of the comparison for reproducibility. The two-word recursion, the return estimate and the idea of using a weight decaying at large offsets are due to Ibrahimi [16] (Sections 2.1–2.5). At this parameter his explicit estimate has exponential factor $(167/200)^{1/58}$ per digit. We replace the finite block exit estimate by a one-step inequality with a different weight. The resulting exponent is used in Section 4.4.

### 4.2. Reversing two gap lists

Evaluate (21) at $y=1$ and call the result $Z_w$. Its numerator over $3^r$ is odd and determines the list at fixed $r$. Indeed, if $N$ is this numerator, its last gap is $\nu_2(N+3^{r-1})$, where $\nu_2$ is the exponent of two. Dividing by that power recovers the preceding odd numerator. The quantity inside the valuation cannot vanish.

Consider two lists with the same observation and different first gaps. Order them by their current totals, smaller first. With $t'\ge t$, write

$$
              D=t'-t,\qquad Z_{w'}=2^D Z_w+b,\qquad x=b/2^D .
$$

Here $b$ is integral by (21) and equality of the residues. It is even at $D=0$ and odd otherwise. We retain the order in a tie. Remove the last gaps $j,j'$ from the two lists. With $u=3b+1-2^D$ and $D'=D+j-j'$, the new pair of parameters is

$$
 \begin{cases}
   (D',u/2^{j'}),&D'\ge0,\\
   (-D',-u/2^{D+j}),&D'<0.
 \end{cases}
\tag{22}
$$

Keep just the transitions with integral offsets of the required parity. The two shortened lists still have equal observations at the reduced precision. The state $(0,0)$ is reached exactly at the final removal, since an earlier visit would identify two nonempty prefixes with different first gaps.

Give a transition weight $\sqrt{p_jp_{j'}}\,4^{-(|D'|-D)/2}$. Along a first return to $(0,0)$ the product multiplied by $4^{-D_{\rm initial}}$ is the smaller of the original probabilities of the lists. The labeled steps and initial ordering recover the pair.

If $u=0$ the only possibility is the origin with $j'=D+j$. Otherwise put $k=\nu_2(u)$. At a fixed choice of $j$, define $z_j=(3x-1+2^{-D})/2^j$. The possible continuations of (22) are as follows.

| Condition | Other gap | New normalized offset | Weight |
|:---|:---|:---|:---|
| $k>D+j$ | $D+j$ | $z_j$ | $p_j$ |
| $k<D+j$, $k\ge1$ | $k$ | $z_j$ | $p_j$ |
| $k=D+j$ | $k+l$, $l\ge1$ | $-z_j/2^l$ | $p_j4^{-l}$ |

For $k=0$ there is no transition. These cases follow by requiring an even offset at a tied total and an odd offset otherwise. Their total weight at any state is at most one. Let $\mathcal K$ be the operator summing successor values against these weights, with moves to the origin deleted.

### 4.3. Certificate for a single step

The weight $g(x)$ here is a function of the normalized offset and is separate from the word gain $g_w$. Set $\psi(x)=(1+|x|)^{-1/2}$. We exhibit $0<g\le\psi$ satisfying

$$
              \mathcal K g\le (954/1000)g,\qquad
                  g(x)=\psi(x)\quad(x\notin[-128,128)).
\tag{23}
$$

Outside the indicated interval the contribution at $j$ is at most $p_j\psi(z_j)$. In the last row use $\psi(-z_j/2^l)\le2^{l/2}\psi(z_j)$ and $\sum_{l\ge1}(\sqrt2/4)^l<1$. As $1+|z_j|\ge3(|x|+1/3)2^{-j}$, the required ratio is bounded above by

$$
             \frac{\sqrt3}{2^{3/2}-1}
               \sqrt{\frac{387}{385}}<0.954 .
$$

Inside, use the 2,048 cells $8x\in[i,i+1)$, $-1024\le i<1024$. The entries in `potential.txt` divided by $10^{10}$ are the values of $g$. For a nonzero state the quantity $8(1-2^{-D})$ is bounded below on the cell by

$$
 b_i=\begin{cases}
 0,&16\mid i,\ i\ne0,\\
 4,&i\equiv4\bmod8,\\
 6,&i\equiv2\bmod4,\\
 7,&\text{otherwise}.
 \end{cases}
$$

Indeed, $D=0$ gives a nonzero even integer, $D=1$ a half-integer of odd numerator and $D=2$ an odd quarter. The zero cell cannot use the origin. Thus $8z_j$ lies in

$$
                J_j=[(3i-8)/2^j,(3i+3-b_i)/2^j).
$$

Let $V(J)$ be an upper bound for $g$ on the cells touched by $J$ in this coordinate. Use the largest table entry there, using the supremum of $\psi$ rounded up to a multiple of $10^{-10}$ on each exterior cell. In the negative scaled images below include both endpoints. An upper bound for $\mathcal K g$ is

$$
 4^{-9}+\sum_{j=1}^9 p_j\max\left\{
 V(J_j),\ \sum_{l=1}^6 4^{-l}V(-2^{-l}J_j)+\frac{4^{-6}}3
                                  \right\}.
\tag{24}
$$

This even allows the choice between the direct and reversed orders to be made separately on every row. The largest ratio of (24) to the entry is $220031900762981/230755203284992$. Two integer or rational evaluations check all entries. The inequalities with $954/1000$, including the interior and exterior grid bounds, are also verified by kernel reduction in `Decoder.lean`. The search for the weight is dispensable. One way to find it is to raise small initial values by iteration of (24) divided by $0.9535$, keeping the larger of the current and proposed values.

Only states with $u=0$ can next reach the origin. They have $|x|\le1/3$, where the weight has a positive lower bound. Applying (23) for $r-1$ steps therefore bounds the mass of all labeled first returns at time $r$ from any initial state by $O((0.954)^{r-1}g(x))$.

For $H\ge1$, omit lists with $|Z_w|>H$. This costs $O(H^{-3/4})$ since the affine recursion of (21) and subadditivity give a uniform moment of order $3/4$. The coefficient multiplying the preceding moment is

$$
              \mathbb E(2^j/3)^{3/4}
                   =\frac{3^{1/4}}{2^{5/4}-1}<1.
$$

The retained pairs have $|b|\le(1+2^D)H$. On each residue the mass lost by taking the most likely first gap is bounded by the sum of the pairwise minima for distinct gaps. Each such minimum is at most the sum of the pairwise minima over the corresponding lists, by subadditivity of the minimum in either argument. Summing the first-return bound with the factor $4^{-D}$, and allowing both initial orders, gives

$$
 e_r\ll H^{-3/4}+(0.954)^{r-1}
     \sum_{D\ge0}4^{-D}\sum_{|b|\le(1+2^D)H}\psi(b/2^D)
       \ll H^{-3/4}+(0.954)^{r-1}\sqrt H .
$$

The last estimate follows by integral comparison. Take $H=(0.954)^{-4(r-1)/5}$. Since $2(0.954)^{15}<1$, this proves Lemma 4.2.

### 4.4. Paying for a disagreement

For a fixed inverse prefix, that is, a chronological suffix $w$, the probability of a word ending in $w$ and exceeding gain $t$ is

$$
       3^{-k(w)}\pi(G>t/g_w)
       \le t^{-2}\frac{3^{k(w)}}{4^{|w|}}.
\tag{25}
$$

For the inequality, the general bound $\pi(G>t)\le t^{-2}$ follows by stopping the reversal at its first strict crossing of $t\ge1$. Each stopped word has trit mass $3^{-k}$ and tilted probability $3^k/4^n=g_w^2 3^{-k}$. The stopped descriptions are prefix-free in inverse reading order. For thresholds below one use the trivial probability bound. The equality before the inequality in (25) uses the uniform conditional trits after reversal.

Take $U=\log_2 t$ large, $\gamma=\log_2 3$, and $r=\lfloor5U/2\rfloor$. A first crossing with fewer than $r$ odd inverses is reached by time $(5\gamma/2-1)U$. Under the tilt the probability of this early crossing is $O(2^{-U/10})$. Indeed, with $M_1=(1+3\sqrt3)/(4\sqrt2)>1$, apply the maximal inequality to the martingale $e^{S_j/2}/M_1^j$. The resulting bound is

$$
          2^{-U/2}M_1^{(5\gamma/2-1)U}\le 2^{-U/10}
$$

by $\gamma<1.585$ and $M_1^{237}<2^{32}$. Multiplying by $t^{-2}$ bounds the corresponding trit mass.

For the remaining crossings the first $r$ reverse gaps are available. Their trit observation is exactly the given target modulo $3^r$. If there are crossings with opposite last bits, at least one such list must disagree with the decision of Lemma 4.2, unless an early crossing has already been charged. Sum (25) over the incorrectly decoded lists. The tilted sum is at most $e_r$, since a first gap of one gives an odd last departure and a larger gap gives an even one. This proves the second estimate of (20). Integration of the tail gives the third, using a slightly lower threshold to include ties.

### 4.5. Counting both branches with multiplicity

In Section 4.2 of [15], Mahler asks for a power saving beyond two when first crossings on two inverse branches are counted with multiplicity. Let $N_t(y)$ be the number of legal words with gain at least $1/t$ and with every proper suffix of gain strictly below $1/t$. This is the first crossing read backwards. Use $N_t=1$ for $t\ge1$. For uniform $z\in\mathbb Z_3$ put

$$
                 U=N_{\tau/2}(3z+1),\qquad V=N_{3\tau/2}(z).
$$

**Corollary 4.3.** For $0<\tau<1$,

$$
 \mathbb E_\pi[UV]\ll \tau^{2+1/10}(1+|\log\tau|)^4 .
\tag{25a}
$$

In particular this gives the requested estimate for every exponent strictly between $2$ and $2.1$. More generally, for some $b>0$ and $0<t<1$,

$$
              \int \big(\exp(b\sqrt{N_t})-1\big)\,d\pi\ll t^2 .
\tag{25b}
$$

**Proof.** For a first crossing of length $n>0$, the gain is in $[1/t,3/(2t))$. Hence there is at most one odd count for each length. Each term contributing to $3g_wc_w$ in (12) is a suffix gain at most $g_w$. Hence $c_w\le n/3$ and there are at most $1+n/3$ such words of that length. If the largest first-crossing length is $l$ (zero for an empty set), then $N_t\ll(1+l)^2$. For any threshold the tail of this length is uniformly exponential by (14) at $s=3/2$.

Write $y=(3z+1)/2$. This samples $\pi$ conditioned on the class $2\bmod3$. The two children are exactly those defining $U,V$. Both counts being positive requires $M(y)\ge1/\tau$, an event of probability $O(\tau^{2.1})$ by (20), also at equality. Meanwhile the maximum of the two lengths still has uniformly exponential tail since $z$ is uniform and $3z+1$ has bounded density. Split at $l_0=\lceil D(1+|\log\tau|)\rceil$ for a large constant $D$. The product up to that length costs $O(\tau^{2.1}(1+l_0)^4)$ and the longer lengths cost $O(\tau^3)$ by taking $D$ sufficiently large. This proves (25a).

For $F(n)=\exp(b\sqrt n)-1$, the same split gives

$$
        \mathbb E_\pi|F(U+V)-F(U)-F(V)|\ll\tau^{2+1/20}.
$$

The integrand vanishes if either count vanishes. Choose $D$ first to absorb the long tail with half its exponential rate, then $b$ small enough to retain that rate and spend less than $1/20$ of a power on the shorter part. The bound holds also for counts cut off at any depth.

Let $f_j(t)$ be the expected $F$ of the first-crossing count through depth $j$. For $0<t<1$ and $j\ge1$, decomposition by the two children yields

$$
 f_j(t)\le f_{j-1}(t/2)+\tfrac13 f_{j-1}(3t/2)+O(t^{2+1/20}).
$$

Divide by $t^2$. The coefficients are now $1/4$ and $3/4$. Iterate along the tilted walk until depth $j$ or the first time $te^{S_n}\ge1$. The boundary term is at most $F(1)$, and the accumulated errors are bounded by a constant times the expected sum of $(te^{S_n})^{1/20}$ before that stop. This is uniformly bounded. In each unit interval the expected number of visits is bounded independently of position, by conditioning at first entry and summing $\Pr_*(S_k<1)$ over later lags. Sum over unit intervals below the stopping level and pass to the limit by monotone convergence. $\square$

## 5. Survival along the tilted path

### 5.1. Late changes have exponentially small probability

For $h\ge0$, consider all the records of (19) with $r\ge e^{-h}$, without requiring selection of the given path. Include either comparison at a tie.

**Lemma 5.1.** There are constants $c,C_1>0$ such that, with probability at least $1-C_1 e^{C_1 h-cN}$, all these records satisfy

$$
                          i\le N,\qquad |v|\le N .
\tag{26}
$$

This holds under $\mathbb P_p$ uniformly on a sufficiently small interval about $p_0$. In particular the reduced list $\mathcal L_\infty$ is finite almost surely.

**Proof.** First take $p=p_0$. Fix position $i>0$. Except on a set of probability exponentially small in $i$, we have

$$
       S_i\ge\mu i/2,\qquad
                 \min_{0\le j\le i} S_j\ge-\epsilon i .
$$

Use bounded-increment large deviations for the first bound. For the second, $e^{-S_j}$ is a mean-one martingale. We will choose $\epsilon>0$ small. On these words $c_{w_i}\le i e^{\epsilon i}/3$. At fixed target and fixed odd count there are at most $1+i e^{\epsilon i}/3$ such words by the spacing after (14).

For $i>2h/\mu$ the empty competitor cannot qualify. The last letters differ, so the two available branches satisfy $M\ge e^{S_i-h}$ and $e^{2S_i}\le e^{2h}M^2$. Push forward the tilted word probabilities as in (17), now summing over all the indicated words. This gives the upper bound

$$
   (i+1)(1+i e^{\epsilon i}/3)e^{2h}
                   \int_{\{M\ge e^{\mu i/2-h}\}} M^2\,d\pi .
$$

It is $O(e^{C_1h-ci})$ for sufficiently small $\epsilon$ by (20), with the trivial bound covering the other $i$.

To control $j=|v|$ much larger than $i$, the density of $Y_i$ relative to $\pi$ is at most $3^i$. A qualifying competitor has gain at least $e^{-h}2^{-i}$. At length $j$ the estimate (14) therefore gives probability at most

$$
       3^i e^{3h/2} 2^{3i/2}
         \left(\frac{1+\sqrt3}{2^{3/2}}\right)^j .
\tag{27}
$$

Use (27) for $i\le c_0 j$ with $c_0>0$ sufficiently small. For $i>c_0 j$ it suffices to apply the position bound to $i>c_0N$ whenever $j>N$. Summing proves (26). A change to bias $p$ multiplies any estimate involving the first $i$ letters and $Y_0$ by at most $(1+4|p-p_0|)^i$. This proves the uniform assertion after shrinking the interval. $\square$

We will also use the following quantitative part of the proof. For a strictly positive path, meaning $S_j>0$ for $1\le j\le i$, its offset is at most $i/3$. When $g_{w_i}\ge B>1$, the same pushforward gives

$$
 \mathbb P_*\{\text{positive through }i,\ 
           g_{w_i}\ge B,\ \text{new beating record at }i\}
                      \ll(i+1)^2 B^{-1/10}.
\tag{28}
$$

This estimate applies whether or not there were earlier beating records.

### 5.2. An analytic probability and an exact-clock expansion

**Proposition 5.2.** The function $q(p)$ is positive and real analytic in a neighborhood of $p_0$. Uniformly for $p=k/n$ in a sufficiently small closed interval about $p_0$,

$$
 \pi(L=n,R=k)
  =3^{-k}\binom nk
    \left(q(p)-\frac{p(1-p)}{2n}q''(p)+O(n^{-2})\right).
\tag{29}
$$

**Proof.** The first failure at $i\ge1$ has probability $O(e^{-ci})$ by Lemma 5.1. This probability is a polynomial in $p$ obtained from the probabilities of the $i$-letter words, with the starting trits integrated out. Its absolute value at complex $p$ is bounded by its value at $p_0$ times $(1+4|p-p_0|)^i$. Subtracting these probabilities from $\pi(G=1)$ gives a locally uniformly converging analytic series for $q(p)$.

For positivity, suppose $q=0$. Then $\mathbb P_*(A_n)=O(e^{-cn})$ and (17) would give $\int G^2\,d\pi<\infty$. Choose $b$ so large that with probability at least $1/2$ every partial sum satisfies $S_i\ge\mu i/2-b$. This is possible by the strong law. For all these paths the offsets of the prefixes are bounded by a single constant by (12). For a given target at length $n$ there are therefore boundedly many such legal words per odd count. The sum of their squared gains is $O(G^2)$, since changing the count by one multiplies the squared gain by nine. They all require $G\ge e^{\mu n/2-b}$. Pushing forward as before gives

$$
                   \tfrac12\ll\int_{\{G\ge e^{\mu n/2-b}\}}G^2\,d\pi .
$$

This contradicts integrability. Positivity persists on a smaller interval by continuity.

For the expansion use (18). With $p=k/n$ the ratio of the probability of a specified $j$-bit prefix with $l$ ones under the count condition to its probability under $\mathbb P_p$ is

$$
            \frac{(k)_l(n-k)_{j-l}}
                 {(n)_j p^l(1-p)^{j-l}},
\tag{30}
$$

where $(x)_l$ is a falling factorial. The same formula holds on any $j$ specified positions. For $j\le\sqrt n$, expanding the logarithms of the factors and then exponentiating gives

$$
 1+\frac1{2n}\left(j(j-1)-\frac{l(l-1)}p-
           \frac{(j-l)(j-l-1)}{1-p}\right)+O(j^4/n^2).
\tag{31}
$$

Indeed the quadratic and higher log terms cost $O(j^3/n^2)$ and the linear log sum is $O(j^2/n)$. Multiplication of the parenthesis by $p^l(1-p)^{j-l}$ gives $-p(1-p)$ times the second derivative of that probability. Apply the formula to the first-failure events. The remainders sum to $O(n^{-2})$ by exponential decay. The longer prefixes cost at most the inverse of $\mathbb P_p(K_n=k)$, which is $O(\sqrt n)$ by Stirling, times their exponentially small probability. Two derivatives of the omitted probabilities cost at most an additional quadratic factor in their lengths. This proves (29). $\square$

### 5.3. Comparison with the odd-step experiment

The probability $q$ has another interpretation. Let $Q_{\rm odd}$ be the event that the root is the least representative of the tilted odd-step experiment in [3]. Then

$$
                           q=\tfrac34\Pr(Q_{\rm odd}).
\tag{32}
$$

Indeed $A_\infty$ forces the first letter to be a one. Conditional on that first letter, group each one with all subsequent zeroes up to the next one. The group lengths have distribution $3\cdot4^{-j}$ for $j\ge1$, independently. A competitor at any time extends to the next beginning of a group with the same strict comparison. Removing any even steps at the start of the incoming word makes its origin smaller in affine order. We can therefore test incoming words starting with one, as well as the empty word. Exactly these are tested at the group boundaries in [3]. For example, the order on their candidate maps is the order by positive slope and then constant term in (19). This proves (32). The dates of the two types of crossing need not agree.

## 6. All visitors within a factor of the minimum

We next describe the winning word and its neighbors in inverse order. The approximation in this section retains discrete information, including ties. We use total variation distance, the supremum of the difference of probabilities over all events.

### 6.1. Conditioning on an exact pair of clocks

Let $\mathcal Q_p$ be the law of the experiment (15) given $A_\infty$, and write $\mathcal Q=\mathcal Q_{p_0}$. Take $h>0$ and an integer $b\ge0$. At a target with winner of length $n$, retain its first $b$ letters in chronological order and the records $\mathcal R_h(n)$, padding the initial word with a special symbol if it is too short. Under $\mathcal Q_p$ use the first $b$ letters and $\mathcal R_h$.

**Proposition 6.1.** Given $L=n,R=k$ in the Haar experiment, for $p=k/n$ in the interval of Proposition 5.2 the retained data differ in total variation from their law under $\mathcal Q_p$ by

$$
                            O((1+b+h)/n).
\tag{33}
$$

Replacing $\mathcal Q_p$ by $\mathcal Q$ costs at most an additional $O(\sqrt{1+b+h}\,|p-p_0|)$.

**Proof.** By (17) the conditional experiment is exactly the $p$-biased path conditioned on $K_n=k$ and $A_n$. For a test taking values in $[0,1]$ on the retained data, use its value through $j$ multiplied by $\mathbf1_{A_j}$. Once $j>b$, the change at $j$ is zero unless there is a first failure or a new qualifying record. Its expected absolute value is at most $C_2 e^{C_2 h-cj}$ by Lemma 5.1. Start the comparison at $J=\lceil C_3(1+h+b)\rceil$ for a sufficiently large constant so this last bound is exponentially decreasing in $j$ for $j>J$. When $J>n/2$ the first assertion is trivial.

For $J\le n/2$ the first $J$ letters under the count condition differ from independent $p$-bits by $O(J/n)$ in total variation. To see this, after $j$ observations the conditional chance of a one is $(k-K_j)/(n-j)$. Under sampling without replacement its mean is $p$ and its variance is at most $j/(n-j)^2$. The relative entropy of a Bernoulli law of parameter $v$ against one of parameter $p$ is at most $(v-p)^2/(p(1-p))$. Use the entropy chain rule and Pinsker’s inequality. The extra variable $Y_0$ is independent of the count.

For the subsequent changes, (30)–(31) give an error factor $O(j^2/n)$ up to $\sqrt n$, and $O(\sqrt n)$ beyond. Their integrated cost is $O(1/n)$, also allowing the tail after $n$. For variation in $p$, use the same entropy inequality at length $J$, now for independent letters. Differentiating a later change costs at most $O(j)$ times its expected absolute value, uniformly on our interval. Finally divide by the probabilities of the conditioning events, bounded below by Proposition 5.2. $\square$

### 6.2. The discrete law at a large discount

For $u>0$ put $s_{nk}=dk-an$, $h_{nk}=s_{nk}-u$ and denote the binomial mass of $k$ at $n$ trials of probability $p_0$ by $P_{nk}$. Form the distribution

$$
 \Gamma_u(n,k)=\frac{{\bf1}_{h_{nk}>0}e^{-2h_{nk}}P_{nk}}{\mathcal W(u)},
 \qquad
 \mathcal W(u)=\sum_{n\ge0}\sum_{0\le k\le n}
              {\bf1}_{h_{nk}>0}e^{-2h_{nk}}P_{nk}.
\tag{34}
$$

Up to the common factor $e^{2u}$ its nonzero unnormalized terms are $\binom nk3^{-k}$, counting every qualifying arrival separately at a Haar target. Sampling the target once, irrespective of how many arrivals it has, initially gives weights with the extra factor $b_{n,k}$ in (18). The next result removes this difference to first order and identifies the whole list under uniform target sampling.

**Theorem 6.2.** Given $G>e^u$, the joint law of $(L,R)$, the first $b$ letters of the winner and all reduced records of words with gain $>e^u$ has the following approximation.

1. Draw $(n,k)$ according to $\Gamma_u$.
2. Independently draw a path with its starting trits according to $\mathcal Q$.
3. Retain its first $b$ letters and the list $\mathcal R_{h_{nk}}$.

The total variation error is $O(\sqrt{(1+b)/u})$. In particular one can retain any $o(u)$ initial letters. The approximating list uses the actual excess computed from the two sampled integers.

**Proof.** We record useful bounds for (34). For fixed $j\ge0$, its unnormalized $j$th moments of $1+h_{nk}+|n-u/\mu|/\sqrt u$ are bounded, and $\mathcal W(u)$ is bounded below away from zero for large $u$. Indeed $n\ge u/(d-a)$ for a crossing. For $n>2u/\mu$ split at $S_n=3\mu n/4$ to get an exponentially small sum. In the remaining range the binomial bound

$$
              P_{nk}\ll n^{-1/2}\exp(-c(k-p_0 n)^2/n)
\tag{35}
$$

follows by Stirling in a central interval and a large-deviation bound outside it. Use $d(k-p_0 n)=u-\mu n+h_{nk}$. If $h_{nk}\le|u-\mu n|/2$, (35) gives a Gaussian bound in the normalized date. Otherwise use half the exponential discount to bound the date and sum the rest over $h_{nk}$ at spacing $d$. For the lower bound use one $k$ with $0<h_{nk}\le d$ at each of the $\asymp\sqrt u$ central dates $|n-u/\mu|\le\sqrt u$.

Outside the range $k/n$ near $p_0$ the weights have exponentially small total. Within it (29) and the moment bounds give

$$
           \sum_{n,k}\Gamma_u(n,k)|b_{n,k}-q|\ll u^{-1/2}.
\tag{36}
$$

The probability of $G>e^u$ times $e^{2u}$ therefore stays bounded below. Apply Proposition 6.1 at $h=h_{nk}$ and average both its errors using (34)–(35). If $b>u$ the asserted bound needs no estimate. This proves the theorem. $\square$

### 6.3. An identity for the list size

On the infinite path under $\mathcal Q$ put the relative gains of all the records in decreasing order $1=r_1\ge r_2\ge\cdots$, retaining every occurrence. This is possible by (26). Even steps prepended to the origin give infinitely many records. Then

$$
                  \boxed{\quad\mathbb E_{\mathcal Q}\sum_{j\ge1}r_j^2=1/q.\quad}
\tag{37}
$$

To prove this, let $Z_{ij}$ sum the squared relative gains of the records at $i$ whose other word has length $j$, before conditioning on survival. We first show

$$
                 \mathbb E_*[{\bf1}_{A_i} Z_{ij}]\ll e^{-c(i+j)} .
\tag{38}
$$

By (17) the expectation is the integral over $L=i$ of the sum of squared gains of the indicated alternative words. For $j\le c_0 i$ with $c_0$ small use the sum $(5/2)^j$ of squared gains of all unrestricted binary words of length $j$ and the exponentially small bound for $\pi(L=i)$ from (14), since $G\ge1$.

For $j>c_0 i$, remove those alternatives whose own log gain is below $\mu j/2$ or whose own prefix minimum is below $-\epsilon j$. Integrating their squared gains over all targets gives the tilted probability of these bad words, exponentially small in $j$. For every remaining word the winner has at least its gain. If $i=0$ this is impossible. Otherwise the two last letters differ, so the smaller branch maximum is at least the gain of the alternative. By the offset spacing the sum is bounded in integral by

$$
            (j+1)(1+j e^{\epsilon j}/3)
                         \int_{\{M\ge e^{\mu j/2}\}} M^2\,d\pi .
$$

Take $\epsilon$ small and use (20). This proves (38), including the bounded exceptions at small indices.

Now mark any incoming word of length $t$, giving it its squared gain as weight. Its total mass, summed over words and integrated over targets, is exactly one. Delete the common suffix with the winning word. If the remaining lengths are $i,j$ for the winning and marked words, respectively, then the winner had length $i+t-j$. Equation (17) gives the identity

$$
                 1=\sum_{j=0}^t\sum_{i\ge0}
                         \mathbb E_*[{\bf1}_{A_{i+t-j}}Z_{ij}].
\tag{39}
$$

Since $A_{i+t-j}\subseteq A_i$, dominated convergence using (38) gives (37).

In Sections 7–8 we prove that under (34) the excess $h_{nk}$ tends to an exponential of rate two, independently of the normalized time. Thus the limiting list can be obtained by an independent exponential $E$ and the rule $r_j>e^{-E}$. If $N$ counts this list, then

$$
 \Pr(N\ge j)=\mathbb E_{\mathcal Q}r_j^2,\qquad
 \Pr(N=j)=\mathbb E_{\mathcal Q}(r_j^2-r_{j+1}^2),\qquad
 \mathbb E N=1/q .
\tag{40}
$$

Indeed, for any path the cutoff touches none of its countably many marks almost surely, and above any positive cutoff there are only finitely many. This also justifies passing from (34) to probabilities of every list by conditioning on the path. For Haar targets the actual conditional expectations converge to (40) as well, since the unnormalized first moment after scaling by $e^{2u}$ is exactly $\mathcal W(u)$ and (36) controls the denominator. We use only distributional convergence at integer targets.

### 6.4. The rank of a marked origin

There is a second way to use the counting identity (39). Keep the incoming word of length $t$ as a distinguished visitor and ask for its rank among *all* arrivals to that target. Under the tilted forward experiment its rank is

$$
                  J_t^*=1+|\mathcal L_t| .
$$

This follows from (19), including in a tie. The limit $J_\infty^*$ is finite almost surely by Lemma 5.1. We claim that for every $k\ge1$,

$$
            \mathbb P_*(J_\infty^*=k)
                =q\,\mathbb E_{\mathcal Q} r_k^2
                =q\,\Pr(N\ge k).
\tag{40a}
$$

Here the left sample has *no* initial positivity condition. In particular the right side sums to one by (37).

Indeed, restrict the marked word of length $t$ in (39) to rank $k$. Its integrated squared mass is $\mathbb P_*(J_t^*=k)$ by the same pushforward as (17), this time without the condition $A_t$. In the summand with indices $i,j$, retain only a record of rank $k$ among all records through $n=i+t-j$, ordering by the affine comparison (19). This computes its rank at the actual terminal coordinate of the experiment. The integrable majorants are still (38). For fixed $i,j$ the summand vanishes eventually off $A_\infty$. On $A_\infty$ each one of its finitely many records has a stable rank, since only finitely many records can ever have at least its relative gain by (26). Passing to the limit selects the unique $k$th record in the full list, with its squared relative gain. This proves (40a).

Equivalently, give the limiting list size $N$ a weight proportional to $N$ and then choose a position uniformly in that list. The resulting position has the law of $J_\infty^*$. The derivation by (39) explains why this description needs no independence hypothesis for the competing words.

### 6.5. The number of first crossings

There is a direct reason that (25b) applies to a statistic of the same limiting list. In the list with $r_j>e^{-E}$ retain an entry precisely when no other entry represents a proper suffix of its visiting word. Compare any two records at their larger date in (19), completing both to that date. Appending a common tail thereafter preserves and reflects the suffix relation. Call the resulting count $N^\circ$. It is at least one.

For example, return to $y=4616$. At discount 64, Figure 1 gives nine actual origins. The path from 71 has gain $3^{29}/2^{40}<64$ even though $4616>64\cdot71$. Each of the other eight has gain above 64. They have odd counts $33,31,32,30,33,33,31,31$ in increasing order of source. No additional gain above 64 is possible since (12) would force its origin below $4616/64$. Removing words with another qualifying word as a proper suffix leaves just the routes from 47 and 63. Thus $N_{1/64}(4616)=2$. This illustrates both the suffix rule and the need to check the additive term when passing to integers.

Conditional on $G\ge1/t$, the count $N_t$ of Section 4.5 converges in law to $N^\circ$ as $t\downarrow0$. With a strict crossing this follows immediately from Theorem 6.2 and (40). Equality at the threshold has probability $o(t^2)$, by the tail limit for $G$ in Section 7 applied at nearby thresholds $(1\pm\epsilon)/t$ and then letting $\epsilon\downarrow0$. This proves the same assertion for the stated convention. By (25b) and the positive constant $C$ we have, for each $a'>0$,

$$
             \mathbb E_\pi N_t^{a'}\sim
                     Ct^2\,\mathbb E (N^\circ)^{a'} .
\tag{40b}
$$

All moments on the right are finite by the same bound. The mean has a simple formula,

$$
              \mathbb E N^\circ=q^{-1}\mathbb E_*(1-e^{-2I})_+ .
$$

Indeed $t^{-2}\mathbb E_\pi N_t$ for a strict crossing equals the tilted expectation of $e^{-2(S_\tau-u)}$ with $u=\log(1/t)$ and $\tau$ the first strict walk crossing. This is the change of weights at a stopped word in Section 4.4. The terminal test of Section 7 with discount $e^{-2h}$ and no initial restriction gives the limit $\mu^{-1}\int_0^\infty e^{-2h}D_*(h)\,dh$. Divide by $C$. Equality at the threshold changes this mean by $o(1)$ after scaling, using (25b) for both counts and Cauchy–Schwarz on the equality event. For the strict count the same proof of (25b) applies with the two endpoints interchanged in the first-crossing band.

## 7. The two ends of a high path

### 7.1. The first multiplier crossing

Begin with the product experiment of Section 3.3. For $u>0$ let $\tau=\inf\{n:S_n>u\}$ and put $P_n^+=\{S_j>0,\ 1\le j\le n\}$. We use the following three model quantities.

$$
 \begin{aligned}
 f(u)&=e^{2u}\pi(G>e^u),\\
 z(u)&=\mathbb E_*\!\left[e^{u-S_\tau}\mathbf1_{A_\tau}\right],\\
 d_0(u)&=\mathbb E_*\!\left[e^{u-S_\tau}\mathbf1_{P_\tau^+}\right].
 \end{aligned}
\tag{41}
$$

The crossing is finite almost surely under the tilt. Since the fair probability of a specified word is its tilted probability times $e^{-S_n}$, the last two expressions equal $e^u$ times the fair probabilities of a finite crossing with the corresponding test. In particular $e^{-u}z(u)$ and $e^{-u}d_0(u)$ are decreasing in the weak sense. The fair test must persist longer when the threshold is increased.

Given $S_n=u+h$, $h>0$, the condition $\tau=n$ says that every nonempty reversed partial sum through $n$ is **at least** $h$. Earlier sites are allowed to equal the threshold. Write

$$
     D_p(h)=\mathbb P_p\{S_i\ge h\text{ for all }i\ge1\},\qquad
     p_+(p)=\mathbb P_p\{S_i>0\text{ for all }i\ge1\}.
$$

The subscript in $D_p(h)$ always indicates a probability for the log walk. It distinguishes this function from the descent clock of an integer. Write $D_*(h)=D_{p_0}(h)$ and $p_+=p_+(p_0)$. The support for $h>0$ is contained in $(0,d-a]$.

For later use let $Q=S_{\inf\{j\ge1:S_j>0\}}$ under $\mathbb P_*$. Almost surely the positive-drift walk attains its minimum over $j\ge1$ at a unique finite date $J$. Distinct dates cannot tie since $d/a$ is irrational. On $I>0$ reverse the first $J$ letters. Their partial sums are strictly negative before the last date, and the final sum is positive. The future from $J$ has strictly positive partial sums. Summing the two requirements at each possible $J$ gives

$$
 \mathbb P_*(I>0,\ I\in dh)=p_+\,\mathbb P_*(Q\in dh),\qquad
 \int_0^\infty e^{-h}D_*(h)\,dh
     =p_+(1-\mathbb E_* e^{-Q})=\mu K .
\tag{42}
$$

Also $\mathbb E_* I_+=\mu$. Indeed the expected increase of the running maximum including zero at time $n$ equals $\mathbb E_*(\min_{1\le i\le n}S_i)_+$ by reversing the first $n$ letters. These increases are bounded by $d-a$, and the running maximum divided by $n$ tends to $\mu$ almost surely and in mean. This gives $\mu=p_+\mathbb E_* Q$, agreeing with the ladder formula for $K$ in [1].

### 7.2. A local comparison with both end tests

If $h_{nk}>0$, $p=k/n$ is near $p_0$ and $E_n$ denotes $A_n$ or $P_n^+$, then

$$
 \mathbb P_*(E_n,\tau=n\mid K_n=k)
             =a_E(p)D_p(h_{nk})+O(n^{-1}),\qquad
              a_A(p)=q(p),\quad a_{P^+}(p)=p_+(p).
\tag{43}
$$

Here $(n,k)$ determines $h_{nk}$ before the test. If $h_{nk}>d-a$, both sides vanish apart from the error.

For a proof take independent $p$-bits. One test examines the initial letters and starting trits, the other the final letters in reverse. Truncate each at $\lfloor n/3\rfloor$. Before conditioning, the probability that this changes the left test is exponentially small by Lemma 5.1 or a positive-drift bound. For the right test sum $\Pr_p(S_i\le d-a)$ over later dates. After conditioning on $K_n=k$ these errors grow at most by $O(\sqrt n)$.

Grow the two truncated tests together from length zero. Each change in their product at length $l$ uses $2l$ specified positions and has expected absolute value $O(e^{-cl})$, uniformly in $h_{nk}$. Through $2l\le\sqrt n$ the error from replacing the conditioned letters by independent ones is at most a factor $O(l^2/n)$ times this bound by (30). For the remaining changes use the factor $O(\sqrt n)$. This costs $O(n^{-1})$ in all. The independent end tests factor and their limits give (43).

The same argument permits multiplication by a test bounded by one of the list $\mathcal L_n$ on $P_n^+$. Only a first failure of positivity or a new beating record can change this product. Thus $a_E(p)$ then means the expectation of that test of $\mathcal L_\infty$ on everlasting positivity, counted with its probability. Changes of bias differentiate the finite-letter terms at cost at most polynomial in the number of positions. The relevant expectations are analytic near $p_0$. For $D_p(h)$ this holds with uniform bounded variation as a function of $h>0$, also for any fixed number of derivatives in $p$. Indeed the first identity of (42) holds with the changed bias. The probability that a first strictly positive sum occurs at a late date decays exponentially, and each possible height contributes a single interval indicator in $h$.

### 7.3. A Gaussian sum with the lattice retained

We give the expansion precisely because a normal limit by itself suppresses the oscillation in Theorem C. For the three quantities in (41) respectively define the weights for $h>0$

$$
 V(p,h)=e^{-2h}q(p),\qquad
         e^{-h}q(p)D_p(h),\qquad e^{-h}p_+(p)D_p(h).
\tag{44}
$$

In each case the quantity equals $\sum_{h_{nk}>0}P_{nk}V(k/n,h_{nk})+O(u^{-1})$, restricting the sum to $k/n$ close to $p_0$. For the first use (18) and (29), for the other two use (43). The tails and the summed errors follow by (35) and the argument in Section 6.2. This also holds for $\mathcal W(u)$ on using $V(p,h)=e^{-2h}$.

For each of these weights put

$$
 \begin{aligned}
 \Phi_V(x)&=\sum_{k>x}V(p_0,d(k-x)),\quad k\in\mathbb Z,\\
 \omega_n(u)&=\sqrt{\frac{\mu}{2\pi p_0(1-p_0)u}}\,
         \exp\left(-\frac{(n-u/\mu)^2}{2\sigma^2u}\right),\\
 z_n&=(n-u/\mu)/\sqrt u,\qquad x_n=u/d+n\alpha,\qquad \alpha=a/d .
 \end{aligned}
\tag{45}
$$

The function $\Phi_V$ has period one and bounded variation including its specified endpoint values. Write $\mathcal S_u \Phi=\sum_{n\in\mathbb Z}\omega_n(u)\Phi(x_n)$. Each of the quantities specified by (44), or $\mathcal W(u)$, has the form

$$
 \mathcal S_u \Phi_V+
 \frac1{\sqrt u}\sum_{n\in\mathbb Z}\omega_n(u)
        \bigl(z_n \Phi_1(x_n)+z_n^3 \Phi_3(x_n)\bigr)+O(u^{-1})
\tag{46}
$$

for bounded-variation periodic functions $\Phi_1,\Phi_3$ depending on $V$. The error is uniform in the phase.

Here are the details. Work on $|z_n|\le\log u$, $0<h=h_{nk}\le(\log u)^2$. Extending the Gaussian sums or dropping the tails of the original sums costs less than any fixed inverse power by (35) and exponential decay in $h$. Set $v=p_0(1-p_0)$ and $\Delta=k/n-p_0=(h-\mu\sqrt u\,z_n)/(dn)$. The centered Bernoulli relative entropy expands as $\Delta^2/(2v)+(2p_0-1)\Delta^3/(6v^2)+O(\Delta^4)$. Thus Stirling’s formula gives

$$
 \begin{aligned}
 P_{nk}&= \omega_n(u)\Big[1+u^{-1/2}
       \big(a_1z_n+a_2hz_n+a_3z_n^3\big)
          +O\big(u^{-1}(1+|z_n|+h)^8\big)\Big],\\
 a_1&=-\frac{\mu}{2}+\frac{(1-2p_0)\mu^2}{2vd},\qquad
 a_2=\frac{\mu^2}{vd^2},\\
 a_3&=\frac{\mu^4}{2vd^2}
                 +\frac{(2p_0-1)\mu^5}{6v^2d^3}.
 \end{aligned}
\tag{47}
$$

For example, the term in $hz_n$ comes from the cross term in $-n\Delta^2/(2v)$. The first-order change of $V$ adds $-(\mu^2/d)z_n\partial_p V(p_0,h)$ inside the correction after multiplication. Periodizing in $k$ gives (46). All the remainders sum absolutely to $O(1/u)$, using the Gaussian in $z_n$ and the exponential envelope on $V$ and its first two derivatives. No regularity in $h$ between adjacent lattice values was used.

### 7.4. The leading law

For clarity, the only arithmetic fact used in this subsection is $\alpha\notin\mathbb Q$. A relation $j\log 2=m\log 3$ with $j>0$ would imply $m>0$ and $2^j=3^m$, which is impossible. For a fixed periodic test of bounded variation, irrational rotation gives

$$
                 \mathcal S_u \Phi\longrightarrow \frac d\mu\int_0^1 \Phi(x)\,dx .
\tag{48}
$$

For example, approximate interval indicators from above and below by continuous periodic functions and use the geometric sum for each nonconstant Fourier mode. A single discontinuity contributes at most one sampled term. The weighted statement follows by summation by parts on a fixed number of standard deviations and then a Gaussian tail bound. The sum of the weights tends to $d/\mu$ by integration.

Consequently $\mathcal W(u)\to1/(2\mu)$, $f(u)\to q/(2\mu)$, $z(u)\to qK$ and $d_0(u)\to p_+K$. More generally in (34), restrict the dates by $z_n/\sigma$ in any interval and the excess by $h\in J$. The same argument with the restricted test gives a Gaussian fraction multiplied by $2\int_J e^{-2h}\,dh$ after normalization. This proves the product limit used in Section 6.

For a first crossing on a positive path the excess instead has limiting density $e^{-h}D_*(h)/(\mu K)$ on $(0,d-a]$. This holds also with protection required. For any indicator on the reduced beating list, (43) with the test retained proves that conditional on a positive first crossing, the list converges to the law under $\mathbb P_*$ given everlasting positivity. It is independent in the limit of the normalized date and excess. The list convergence is in total variation since the list takes countably many values and its limit has total mass one. Passing to integer paths, especially after a crossing, requires more work.

## 8. Why the first errors cancel

The common lattice in (45) is essential. For $t>0$ define a periodic function with a prescribed value at each integer,

$$
       P_t(x)=\sum_{k>x}e^{-td(k-x)}
              =\frac{e^{td\{x\}}}{e^{td}-1},\qquad
       \widehat P_t(j)=\frac{1}{td-2\pi {\rm i}j}.
\tag{49}
$$

Here $\{x\}=x-\lfloor x\rfloor$ and the Fourier transform on the circle uses the negative sign. At an integer the function takes its value from the right. The leading test in (46) for $f$ is $qP_2$. For $z$ it is $q\Phi$, and for $d_0$ it is $p_+ \Phi$, where

$$
        \Phi(x)=\mathbb E_*\!\left[\mathbf1_{\{I>0\}}
                \big(P_1(x)-e^{-I}P_1(x+I/d)\big)\right].
\tag{50}
$$

Indeed the difference retains exactly the heights $0<d(k-x)\le I$. Put $b_*=\mu K$. By taking the real part of the numerator after Fourier transformation,

$$
            \frac{b_*}{|d-2\pi{\rm i}j|}
            \le |\widehat \Phi(j)|
            \le \frac{2}{|d-2\pi{\rm i}j|}.
\tag{51}
$$

In particular accidental cancellation of a near-resonant frequency in this test cannot remove the arithmetic obstruction.

### 8.1. Necessity and sufficiency of the approximation bound

Write $\|x\|$ for distance to the nearest integer. For an integer $j$, Gaussian summation gives

$$
 \left|\sum_n \omega_n(u)e^{2\pi {\rm i}jn\alpha}\right|
    =\frac d\mu e^{-2\pi^2\sigma^2 u\|j\alpha\|^2}
                                      +O(e^{-cu})
\tag{52}
$$

uniformly in $j$. To verify this, apply Poisson summation to the translated Gaussian. The term at a nearest integer has the displayed modulus and all other terms are at distances at least $1/2$, with a summable Gaussian envelope.

Suppose the error for one of $f,z,d_0$ in (48) after the normalization of (41) is $O(u^{-\beta})$, $0<\beta\le1/2$. Sampling only logarithms of positive integers is enough. Indeed the corresponding unscaled tail is decreasing, and the relative change of either prefactor across two consecutive integers is $O(e^{-u})$. For $0\le t\le d$ hold the weights at $\omega_n(u)$ in (46) at $u+t$, retaining the changed phase. The total cost is $O(u^{-1/2})$, by differentiating (45) and summing the absolute derivatives. The other correction terms in (46) are at most this size. Integrate against a nonconstant Fourier mode on this interval of length $d$. By (49), (51) and (52), for $j\ge1$,

$$
             j^{-1} e^{-2\pi^2\sigma^2 u\|j\alpha\|^2}
                           \ll u^{-\beta}+e^{-cu}.
\tag{53}
$$

For sufficiently small $\|j\alpha\|$ take $u=(2\pi^2\sigma^2\|j\alpha\|^2)^{-1}$. The other distances are already bounded below. This proves (11).

Conversely, suppose $\|j\alpha\|\ge c_0 j^{-\nu}$ with $\nu=1/(2\beta)\ge1$. Apply the Erdős–Turán inequality [22] through $J=\lfloor u^{1/(2\nu)}\rfloor$ to the circle distribution with weights $\omega_n(u)$ normalized to sum one. The weighted version follows by approximation with rational weights and repetition of points. On $R\le j<2R$ the residues $j\alpha$ are separated from zero and each other by at least $c_0(2R)^{-\nu}$. Thus the discrepancy is at most a constant times

$$
 \frac1J+\sum_{\substack{R=1,2,4,\ldots\\ R\le J}}
         R^{-1}\sum_{l\ge1}e^{-c u l^2/R^{2\nu}}+e^{-c'u/2}
                     \ll J^{-1}.
\tag{54}
$$

The last sum is geometric or better on successive dyadic scales below $J$. Integration of a periodic bounded-variation function costs at most a constant times its variation times this discrepancy, by the interval estimate and decomposition into monotone functions. One may use half-open, closed or open intervals at the expense of an absolute constant. The total weight is $d/\mu+O(e^{-cu})$. Using (46) gives the converse.

### 8.2. A common first fluctuation

To obtain the improved errors up to (58), use the estimate

$$
       \|j\alpha\|\gg_\delta j^{-1-\delta}
                \quad\text{for every }\delta>0,\ j\ge1 .
\tag{55}
$$

We specify its justification in Section 8.4. First, for any $N$ consecutive iterates of the rotation, uniformly in their initial point, interval counts differ from their expected counts by $O_\delta(N^\delta)$ in absolute number. In fact choose a reduced Dirichlet approximation $p/q$ with $q\le N$, $|q\alpha-p|\le1/N$. By (55), $q\gg_\delta N^{1/(1+\delta)}$. A block of length $q$ differs pointwise from a translated grid by at most $1/N$, with bounded interval count error. Take all complete blocks and repeat on the remainder. At each stage the remainder is at most half the current length, whether the chosen denominator is above or below half. Sum the resulting bounds, allowing a smaller $\delta$ at the start. This proves the assertion, also for bounded-variation tests after subtracting their means.

The odd-weight correction sums in (46) therefore contribute $O_\epsilon(u^{-1+\epsilon})$ after their prefactor. Indeed, over $|n-u/\mu|\le\sqrt u\log u$ the weights $\omega_nz_n^j$ for $j=1,3$ have supremum and total variation $O(u^{-1/2})$. Use partial summation for the centered tests. For the mean terms compare each sum to its zero integral with error at most the variation. The discarded tails are smaller than any inverse power.

Next the shift $I/d$ in (50) is congruent to $-J_0\alpha$ modulo one, where $J_0$ is the date of the minimum over positive dates. Thus the second term can be reindexed by $J_0$ places. At a fixed positive shift $j$, the weights $\omega_{n+j}-\omega_n$ sum to zero and have total variation $O(j/u)$, by integrating the second derivative in $n$ of the Gaussian in (45). On $I>0$, $\Pr_*(J_0=j,I>0)\le\Pr_*(S_j\le d-a)$ is exponentially small. For $j\le(\log u)^2$ apply the same rotation estimate and partial summation to the difference, with a window enlarged by $j$. Longer shifts cost less than any inverse power in expectation. By (42),

$$
                        \mathcal S_u \Phi
              =b_*\,\mathcal S_u P_1+O_\epsilon(u^{-1+\epsilon}).
\tag{56}
$$

Finally, $P_1-P_2$ is **continuous**. Its two jumps have canceled. The nonzero Fourier coefficients are $O(j^{-2})$, and its mean is $1/(2d)$. For any such continuous periodic function $V$,

$$
              \mathcal S_u V=\frac d\mu \widehat V(0)
                                   +O_\epsilon(u^{-1+\epsilon}).
\tag{57}
$$

Indeed split the absolutely convergent Fourier series into dyadic blocks as in (54), now through infinity, with $\nu=1+\delta$. By (52) each block apart from the summable exponentially small error costs

$$
        O_\delta\!\left(
        R^{-2}e^{-cu/R^{2\nu}}(1+R^\nu/\sqrt u)\right).
$$

Summing below and above $u^{1/(2\nu)}$ costs $O_\delta(u^{-1/\nu})$ for $\nu<2$. We can take $\delta$ arbitrarily small. Combining (46), (56) and (57) proves

$$
 \begin{aligned}
 f(u)&=q\,\mathcal S_u P_2+O_\epsilon(u^{-1+\epsilon}),\\
 z(u)&=q b_*\,\mathcal S_u P_1+O_\epsilon(u^{-1+\epsilon})
        = b_* f(u)+qK/2+O_\epsilon(u^{-1+\epsilon}),\\
 d_0(u)&=p_+ b_*\,\mathcal S_u P_1+O_\epsilon(u^{-1+\epsilon}).
 \end{aligned}
\tag{58}
$$

These are the model comparisons in Theorem C.

![Two normalized fluctuations of the independent walk have closely aligned peaks and troughs as the threshold changes. The difference is shown on the same scale.](supplement/phase.png)

**Figure 2.** An exact finite illustration of the cancellation mechanism. Use all arrivals in (34) and a first crossing of the walk with no initial positivity or competitor tests. The two quantities plotted are $\mu \mathcal W(\log B)-1/2$ and $\mathbb E_*e^{u-S_\tau}/K-1$. These choices set the initial survival factors in (58) equal to one. The plot shows the first 65 of 257 thresholds on a common grid beginning at $2^{48}$. They are calculations for the auxiliary walk. Section 13 gives the truncation and rounding bounds.

### 8.3. Why a larger exponent fails

Given large $u$, choose $n$ nearest $u/\mu$ and $k$ with $u\le s=dk-an<u+d$. At this point the change in $f$ from the left has magnitude

$$
         e^{2s}\pi(G=e^s)
             =P_{nk}b_{n,k}
             \sim q\sqrt{\frac{\mu}{2\pi p_0(1-p_0)u}} .
\tag{59}
$$

There is only one pair of counts for this exact gain. We used (29) and the binomial estimate at bounded distance from its mean. The integer thresholds $\lceil e^s\rceil-1$ and $\lceil e^s\rceil$ straddle the atom. All intervening jumps of the unscaled tail have the same sign, and the change of the prefactor costs $O(e^{-u})$ by (20). Thus at least one normalized error is $\gg u^{-1/2}$. The other two counts inherit this obstruction by (58). Even without assuming (55) in advance, a putative faster rate for either of them would imply the endpoint of (11) by necessity and hence (55). This establishes sharpness in the model.

### 8.4. The arithmetic input and its verification

Write $\alpha=\log 2/\log 3$ as in (45). For a real number $\xi$ let $\mu_{\rm irr}(\xi)$ be the supremum in the extended reals of the $w\in\mathbb R$ for which infinitely many positive integers $n$ admit some $m\in\mathbb Z$ satisfying

$$
                       0<|\xi-m/n|<n^{-w}.
$$

The numerator can depend on the denominator. No reduction to lowest terms is required.

**Arithmetic lemma.** We have $\mu_{\rm irr}(\alpha)=2$. For each $\delta>0$ there is a $c_\delta>0$ with

$$
          |j\alpha-m|\ \ge\ c_\delta j^{-(1+\delta)}
               \qquad(j\in\mathbb N,\ j\ge1,\ m\in\mathbb Z).
$$

For every $0<\beta<1/2$ there is also a positive lower bound for $j^{1/(2\beta)}|j\alpha-m|$ on this same set of pairs.

**Proof.** The external theorem is [23, lines 53–59], with definitions on lines 12–29. Its Lean name is `OAI.NumberTheory.Transcendence.CurvePeriods.irrationality_exponent`. Let $F\subset\mathbb C$ be the field generated over $\overline{\mathbb Q}$ by the iterated integrals in that definition. For real $\xi$ the hypotheses are $(\xi:\mathbb C)\in F$ and irrationality of $\xi$. The conclusion is exactly $\mu_{\rm irr}(\xi)=2$. The independent verification record [24] has a separate entry named `CurvePeriodApproximation`. We use its first theorem.

Here is the specialization, including the geometric hypotheses. Put $K_a=\overline{\mathbb Q}\subset\mathbb C$ and $A=K_a[X,X^{-1}]$. This localization is smooth over $K_a$. The polynomial differential module is free on $dX$, and localization carries it to the differential module of $A$, so the rank at every prime is one. For a positive integer $r$ evaluate $X$ at $\exp(t\log r)$, $0\le t\le1$. This never vanishes. Evaluation defines a $K_a$-algebra homomorphism $c_t:A\to\mathbb C$. Each $c_t(f)$ is a smooth function of $t$, since $f$ is a polynomial divided by a power of $X$. All endpoint evaluations are algebraic since $X$ takes values 1 and $r$ there. Use the single pair $(X^{-1},X)$ as a word of length one. Its integral is

$$
 \int_0^1 c_t(X^{-1})\frac{d}{dt}c_t(X)\,dt
 =\int_0^1 e^{-t\log r}e^{t\log r}\log r\,dt=\log r .
$$

Thus both logarithms belong to $F$, and so does their quotient. If $j\alpha=m$ with $j>0$, positivity gives $m>0$ and exponentiation gives $2^j=3^m$, impossible by coprimality. This proves irrationality and checks both hypotheses of [23].

Fix $\delta>0$. If infinitely many $j$ admitted an $m$ with $|\alpha-m/j|<j^{-(2+\delta)}$, irrationality would make every error positive. The exponent would then be at least $2+\delta$, a contradiction. Thus for some $J$ and every $j\ge J$ the desired inequality holds with constant one, after multiplication by $j$. For $1\le j<J$ take the minimum of 1 and the finitely many strictly positive values $j^{1+\delta}|j\alpha-\operatorname{round}(j\alpha)|$. A nearest integer minimizes the absolute error, so the same constant works for all numerators. This proves (55). Finally take $\delta=1/(2\beta)-1>0$ and multiply through by $j^{1/(2\beta)}$. Minimizing in $m$ proves (11) for every $0<\beta<1/2$. This step cannot set $\delta=0$. It gives neither the endpoint nor a practical threshold.

**Independent replay.** The supplement contains the specialization in `Periods.lean` and `LogRate.lean`. The former proves smoothness, rank, both endpoint conditions and the integral identity. The latter proves irrationality, handles small denominators and makes the substitution for $\beta$. The symbol `LogRate.input` is the type of the external theorem with the definition of irrationality expanded. Compiling these files alone checks the implications. The full replay supplies the proved theorem from [24] to each implication and checks the resulting closed statements.

Use the **solution** export in [24]. The challenge file specifies the task only. The decompressed solution has 1,446,507,128 bytes and SHA-256

`34dd0631c22c454551d0afe32449ed6166d42c94ae24fb286619126daec0ede7`.

The supplement gives the exact proof applications and the commands to check them. `Closed.exponentTwo` gives the exponent, `Closed.equation55` bounds every integer numerator, and `Closed.subcritical` gives the lower bound in the strict range of (11). The combined proof was accepted by Lean's default kernel and by con-leche in verified mode. Its only axioms are propositional extensionality, classical choice and quotient soundness. The checks cover the arithmetic lemma. The Fourier comparison, cancellation and transfer estimates are proved in the text.

## 9. Transfer to integer targets

For each positive integer $y$ list all pairs $(z,t)$ with $T^t z=y$ and $Bz<y$, labeling each by its word. Order by increasing $z$ and then $t$. For an infinite list use an exceptional symbol, retaining that it is nonempty. In the Haar experiment use all legal words with $g>B$ in the order of Section 3. The empty list is a possible outcome in both experiments.

**Proposition 9.1.** For $2\le B\le Y^{7/200}$ integral, the total variation distance between these lists, using the word labels in order, is $O(B^{-2}Y^{-c})$ for an absolute $c>0$. The same conclusion through $Y^{1/40}$ has a proof using only elementary parity counting for the long-orbit estimate.

### 9.1. Counting cells and counting orbits

We use two elementary observations repeatedly. First, any finite collection of ternary residue classes consists of disjoint or nested sets. Add the whole space and retain each different class once. From each class delete its maximal proper children in this collection. The resulting parts record the legality of every member. On any real interval of length $N$, the number of integers in one part differs from $N$ times its Haar mass by at most one plus the number of children. The errors over all parts sum to at most twice the number of nodes. For all words through length $l$ this is $O(2^l)$ regardless of the number of trits. Half-open intervals suffice.

Second, if $\mathcal U$ is a union of $J$ forward orbits, to which we may add all periodic states, then

$$
      |\mathcal U\cap[Y,2Y)|\ll
              (Y^{1-\eta}+J)(1+\log Y)^2,\qquad \eta=0.07003 .
\tag{60}
$$

For this value we use the interval estimate of Theorem D.1 in the supplement to [12]. Among any $N$ consecutive positive starts at most $O(N^{1-\eta})$ stay at least half their starting value through $6\lceil(\log_2 N)/4\rceil$ steps. We spell out the passage to (60), related to the union estimates in [5] and [7].

Starting with the cycles of the union, add the remaining forward strings one at a time up to the first old point or entry to a cycle. The new strings are simple and disjoint. Let $k$ be the stated deadline for $N=2Y$. Each start below $2Y$ must, within $O(k\log Y)$ steps, visit a positive state below $2Y$ that fails to halve in its next $k$ steps. Otherwise repeated successful halvings would produce a positive integer below one. Remove the last $O(k\log Y)$ vertices of each finite string with the constant chosen to cover this time. At each fixed time within the bound the remaining starts have distinct images, also including the cycles. Count all places a failed halving can occur, and add back the removed vertices. This proves (60).

For the elementary version take $\eta=\delta_0$ where

$$
           \delta_0=\frac32-\log_2(1+\sqrt3)>0.05 .
\tag{61}
$$

On a dyadic shell $[2^j,2^{j+1})$ a failure to halve through $j$ steps forces gain bounded below by a fixed constant. Indeed the ratio of the physical multiplier to the gain is at most $\exp(2j/(3\cdot2^j))$ on that prefix. The $j$-bit words occur once each. Their square-root gains sum to $2^{(1-\delta_0)j}$. Summing the shell estimates gives the required bound with deadline $\lceil\log_2(2Y)\rceil$ for starts below $2Y$, treating the smallest shell directly. Use the same orbit argument.

### 9.2. Removing long entrances

Put $l=\lfloor0.84\log_2 Y\rfloor$ and $F=Y/(BY^{1/1000})$. In Haar measure, by (14) with $s=3/2$ the probability of any arrival of gain above $B$ and length above $l$ is

$$
                        O(B^{-3/2}2^{-\delta_0 l}).
\tag{62}
$$

On integers first discard targets reached from $z<Y^{1/10}$ and all periodic targets using (60). Suppose a source $Y^{1/10}\le z\le2Y/B$ has its first $l$ steps at or above $z/(2Y^{1/1000})$. Then $g_{w_l}\gg Y^{-1/1000}$, as the correction to the gain is bounded by the product of the factors $1+1/(3T^j z)$ on odd departures. Summing square-root gains over the $l$-bit classes bounds the number of such sources by

$$
                O\left(\frac YB\,Y^{1/2000}2^{-\delta_0 l}\right).
\tag{63}
$$

Here $2^l\ll Y/B$. Remove the whole forward orbits of those sources using (60). These removals cost $O(B^{-2}Y^{-c})$ in probability, since $2\log_Y B\le0.07<\eta$ and $0.84\delta_0-1/2000>0.035$. In the elementary version use $2\log_Y B\le0.05<\delta_0$. The logarithmic factors have room in both cases.

Next remove targets with $m(y)<F$. Every site on the path from a least source to $y$ is at least that source. So a long such path has already been removed by (63). A short one from the remaining starts has gain greater than $BY^{1/1000}/2$ for large $Y$, using the same multiplicative correction. The cell comparison and (20) bound its probability by $O(B^{-2}Y^{-2/1000}+2^l/Y)$.

For each remaining target all sites on *every* visiting path are at least $F$. Thus any path from a qualifying start extending beyond $l$ would have met the condition of (63). This proves the unrestricted cutoff statement without any assumption about eventual convergence.

### 9.3. Resolving the order

On a remaining physical arrival with $Bz<y$ the correction $c_w$ in (12) is $O(lY^{1/1000})$. In fact each prefix has gain at least $(F/z)\exp(-l/(3F))$. Any legal word of gain above $B$ has an origin strictly below $y/B$. Conversely, on a physical qualifying word a gain at most $B$ would be smaller by at least $2^{-l}$, since no gain can equal an integer $B>1$. Then

$$
                    y/g_w-y/B\ge Y2^{-l}/B^2
                                \gg lY^{1/1000},
$$

where the ratio tends to infinity. This contradicts qualification. All qualifying gains are bounded by $2Y/F$, as $y=g_w(z+c_w)$. The difference in $y/g$ at two distinct gains is at least $Y2^{-l}/(2Y/F)^2$, still larger than the offset errors by a power. At equal gains the larger offset gives the smaller source exactly.

After truncation the Haar-ordered list is a function of the cells in Section 9.1. The remaining comparison error is $O(2^l/Y)$, which proves Proposition 9.1. In particular

$$
             f_Y(B)=f(\log B)+O(Y^{-c}).
\tag{64}
$$

By (36) conditioning on a nonempty list amplifies the comparison error by at most $O(B^2)$. Thus the joint discrete law in Theorem 6.2 transfers to the physical list with additional error $O(Y^{-c})$. At its least source, $\log(y/m(y))$ differs from the log gain by $O(l/F)$ on the retained sample. This proves Theorem B, subject to the numerical bounds in Section 12. It also gives for each fixed integer $j\ge1$ the tail coefficient $C\,\mathbb E_{\mathcal Q}r_j^2$ when at least $j$ arrivals are required.

## 10. Transfer to high excursions from a prescribed price

The integer calculation from below needs a different estimate for long visits. A target reached on a rare high excursion has a specified route from the starting scale. We will use both this route and its later return below a low floor.

For a positive integer $x$ and a finite marked date $b$, list all $(z,t)$ with $1\le z<x$ and $T^t z=T^b x$. Record the two words after removing their longest common suffix, just as in (19). Call the list $\mathcal L_b(x)$. All visits count, at arbitrarily large incoming clocks. A new record at date $i$ is a pair with different last letters at that date, or with an empty word on one side. Empty lists mean protection through $b$.

**Theorem 10.1.** Let $X\to\infty$, $B\to\infty$ be integers, $B\le C_0 X^{1/16}$ for fixed $C_0$, and let $J\subset[X,2X)$ be any interval. Write $u=\log B$, $U=\log_2 B$. Uniformly for $l=0$ or $\ell_B$, with some absolute $c>0$,

$$
 \begin{aligned}
 \#\{x\in J:\tau_B(x)+l<H(x)\}
     &=\frac{|J|}B z(u)+O_{C_0}\big((X/B)(X^{-c}+B^{-c})\big),\\
 \#\{x\in J:\tau_B(x)<D(x)\}
     &=\frac{|J|}B d_0(u)+O_{C_0}\big((X/B)(X^{-c}+B^{-c})\big).
 \end{aligned}
\tag{65}
$$

On the whole octave condition on $\tau_B<D$. Then $\mathcal L_{\tau_B}(x)$ tends in total variation to $\mathcal L_\infty$ of Section 3.4 under $\mathbb P_*$ conditioned on $I>0$. With conditional probability $1-O_{C_0}(X^{-c}+B^{-c})$ the reduced list is unchanged throughout the next $\ell_B$ steps. In particular the first meeting, if it occurs by that extended date, is tight in both reduced clocks in the limit. The probability of an empty list tends to $q/p_+$.

### 10.1. Why late competitors are rare in the model

Change measure from fair to tilted bits through the first crossing $\tau$ only, leaving the next $\ell_B$ bits fair. The scaled weight $B$ times the original probability is then $e^{u-S_\tau}\le1$. With probability $1-O(B^{-c})$ under this mixed law, $\tau\le C_1U$ and the post-crossing increments satisfy

$$
        S_{\tau+j}-S_\tau\ge-0.084u\quad(0\le j\le\ell_B),
                     \qquad S_{\tau+\ell_B}-S_\tau\le0 .
\tag{66}
$$

Indeed the mean gain in bits per date before crossing is $3\gamma/4-1>0$, where $\gamma=\log_2 3$. The mean after crossing is $-(1-\gamma/2)$, with $0<1-\gamma/2<0.21$. Since $0.21\cdot(2/5)=0.084$, bounded-increment large deviations and a union bound suffice. The post-crossing estimates are vacuous for zero extra dates.

At a specified date $i$ after the crossing through this extension the density of the observed bits relative to pure tilted bits is $e^{S_\tau-S_i}\le B^{0.084}$ on (66). This comparison uses only the history through $i$ and the lower bound there. On $P_\tau^+$ every prefix through $i$ is positive. The gain at $i$ is at least $B^{0.916}$. Apply (28) under the pure tilt and sum over $i\le C_1U+\ell_B$. The scaled cost of any new beating record in the extension is

$$
                   O\left((1+U)^3 B^{0.084-0.916/10}\right)
                              =O(B^{-c}).
\tag{67}
$$

This is where the quantitative decoder bound enters the forward problem. It permits a change of probability for a number of further steps proportional to the logarithm of the height factor.

### 10.2. Bounds after the first input bits

For the rest of the transfer let

$$
 \begin{gathered}
 M=\lceil\log_2(2X)\rceil,\quad L=\lfloor0.932M\rfloor,\quad
 R=4\lceil M/3\rceil,\quad F=X2^{-0.003M},\\
 \Delta_t(z)=\log_2 g_{w_t(z)},\quad D_1=\lceil0.003M\rceil+4 .
 \end{gathered}
\tag{68}
$$

Here $w_t(z)$ is the actual parity word from $z$. The symbol $M$ is now a bit length. At a site reached through departures of size at least $F$ the difference between physical log gain and $\Delta_t$ is between zero and $O(M/F)$ for $t\le R$, by the product of the odd-step correction factors. Use $[1,2^M]$ to majorize counts on smaller input sets.

We specify the two estimates used beyond $M$ from [1]. Put $g=0.066556$ and take the fixed $0.47<\omega<0.5$ of its Theorem 5.1. The number of inputs with $\Delta_j\ge-D_1$ through $R$ is

$$
                      O(2^{M-gM+3D_1/4}).
\tag{69}
$$

At any $M<t\le R$ the number with that lower bound through $t$ and $\Delta_t\ge v-O(1)$, $v\ge0$, is

$$
                     O(2^{M-3gM/4+D_1/4-\omega v}).
\tag{70}
$$

To check the parameters, use (28) of [1] at $k=\lceil M/3\rceil$ and terminal level $-D_1$ for (69). For (70) take $k=\lfloor t/4\rfloor\ge M/4-1$ and truncate at $4k$, losing at most two bits of height. The factor $1+2^{M-3k}$ times $2^{3(1-g)k}$ is $O(2^{M-3gM/4})$ because $3k\le M+2$. This is the estimate (41) there. The deficit is within its permitted range. We need these bounds at $v=U$ and $v=0.916U$. Both cost $O((X/B)X^{-c})$ even after any fixed polynomial in $M$. In the less favorable second case the exponent margin is at least

$$
            3g/4-0.003/4-(1-0.47\cdot0.916)/16>0 .
$$

The margin for (69) is $g-3\cdot0.003/4-1/16>0$.

### 10.3. Restricting the marked path

All but $O((X/B)X^{-c})$ starts with $\tau_B<D$ have $n=\tau_B\le0.4 M$. For $0.4M<t\le M$ a first physical crossing at $t$ requires $\Delta_t\ge U-O(1)$ and $\Delta_{t-1}\le U$. Through $M$ the complete interval has fair bits. Change to tilted bits at $t$ paying $O(B^{-1})$. The latter inequality has exponentially small probability since $0.4(3\gamma/4-1)>1/16$. Sum over $t$. For the next dates apply (70) and, for a crossing after $R$, (69). We can also discard all marked $x$ not falling strictly below $F$ by date $R$, by (69). For the fair model the bound on late first crossings follows directly from the tilt and the same strict drift inequality, summing to infinity.

Up to the first crossing or descent through $0.4M$, the two physical tests agree with the tests on $\Delta_t$. A disagreement at threshold 1 or $B$ would require a lower gain within $O(BM/X)$ of that integer. At a positive time through $0.4M$ equality is impossible, and any difference is at least $2^{-0.4M}$. Apply the comparison successively while the path has stayed at least $x$. Now impose (66), using fair letters through $n+l$ on the complete interval and the estimate of Section 10.1 for discarded words. Their cost is $O((X/B)B^{-c})$. Thus at $b=n+l\le0.43 M$ we have

$$
                B^{0.916}\le g_{w_b}\le 3B/2,\qquad
          X B^{0.916}\le y=T^b x\le4XB .
\tag{71}
$$

All these paths stay at or above $x$ through $b$. Even the maximum possible loss of $l$ bits after crossing is smaller than $U$.

For a fixed $y$ there are at most $O(M^3)$ possible marked starts passing these tests. At fixed $b$ and count, $c_{w_b}\le b/3$ by positivity. Offset spacing bounds the number by $1+b/3$, and each word determines the input. This polynomial multiplicity is useful when discarding targets because of a long visit.

### 10.4. Every incoming clock

We show that, except at cost $O((X/B)X^{-c})$, no positive start below the marked $x$ can visit $y$ after more than $L$ steps. We first remove targets that can be reached from below $F$.

On such a route take the last exit from below $F$. Its starting state $z$ belongs to $[F/2,F)$, since a single step must cross $F$. Then $z$ reaches a factor at least $2^{0.003M} B^{0.916}$ before dropping below $z$. The number of such $z$ is

$$
                  O\left(\frac{F}{2^{0.003M} B^{0.916}}\right)
                            \ll (X/B)X^{-c}.
\tag{72}
$$

Here is a direct verification. Use bit length $M_F=\lceil\log_2 F\rceil$ and the complete period of that length. Up to time $M_F$ apply the fair maximal inequality to $2^{\Delta_t}$, allowing a bounded correction at the upper boundary. For later times use (69)–(70) at $M_F$ with constant deficit, since the path stays at least $z$. The required upper gain in bits is at most $(0.003+0.916/16)M+O(1)$, less than $0.066554 M_F$ eventually. Both later bounds have strict margins at this height. The last inequality of (72) uses $0.006-0.084/16>0$.

There are at most $R+1$ eligible target dates for each such $z$. In fact the earliest of them is followed by a state below $F$ within $R$ more steps, by the return on the marked path. Every candidate from this last exit must occur before that drop. Multiply by the polynomial marked multiplicity from Section 10.3. This argument also discards periodic targets, since a periodic target returning below $F$ is reachable from there.

Every remaining visit starts at $F\le z<2X$ and stays at least $F$. Set $v=0.916 U$. A visit of length above $L$ must reach a factor at least $2^{v-1}$ and stay above the floor at least through time $L$. We count these sources. After time $M$ use (69)–(70). In the range $L<t\le M$, split according to whether the gain in bits reached $v-2$ by $L$. If it did not, its first crossing of that level by $M$ has a tilted bound

$$
              O\big(2^{-v}\mathbb P_*(S_L/a<v-2)\big)
$$

as a fraction of the complete period. This has more than the required saving. For instance the square-root inverse moment gives $\mathbb P_*(S_L/a<v-2)\le 2^{v/2-\delta_0 L}$, and $0.932\delta_0-0.916/32>0.084/16$.

The harder case is an early high visit followed by a long stay above the floor. At some $r\le L$ we have $v-2\le\Delta_r\le v+O(1)$. Also $\Delta_L\ge-D_1$. Tilt the bits through $r$ at cost $O(2^{-v})$ and leave the remaining bits fair. Then

$$
                     (\Delta_L-\Delta_r)-\Delta_r\ge-2v-D_1-O(1).
$$

For $\theta=3/16$ put $M_0(t)=(1+3^t)/2^{t+1}$. The exponential moment in base two at $\theta$ of the left side is $M_0(\theta)^{L-r}M_0(1-\theta)^r$. Both factors per step are below $2^{-0.0294}$. Consequently the total number of such starts is at most

$$
              O\left((1+M)2^{M-v+\theta(2v+D_1)-0.0294L}\right).
\tag{73}
$$

The saving over $X/B$ in bits per $M$, before absorbing polynomial factors, is at least

$$
  0.0294\cdot0.932-\frac3{16}\left(\frac{0.916}{8}+0.003\right)
                         -\frac{0.084}{16}
                      =\frac{2391}{20000000}>0 .
\tag{74}
$$

The arithmetic check is included because this margin is small. Each counted source has at most $R+1$ candidate dates before falling below $F$, by the earlier return argument. This completes the unrestricted-clock estimate.

### 10.5. Transferring the list

For a retained $x$, write $w=w_b$. Every word $v'$ of length through $L$ arriving at $y$ from below $x$ has $c_{v'}\ll M2^{0.003 M}$, by the lower floor as in Section 9.3. The marked word has $c_w\le b/3$. If the two gains differ, their gap is at least $2^{-L}$. For $g_{v'}<g_w$ the origin difference before subtracting offsets is at least

$$
              y2^{-L}/g_w^2\gg X 2^{-L}/B .
$$

This exceeds the bound on $c_{v'}$ by a power since $1-0.932-1/16-0.003>0$. Such a word cannot be cheaper. Conversely, if $g_{v'}>g_w$ then $y/g_{v'}<x$, using the same bound up to a factor of two when $g_{v'}\le2g_w$ and direct comparison otherwise. At equal gains the comparison is exactly by the offsets. Thus the list is decided by the symbolic tests in (19). The same test applies after the common suffix is removed.

For completeness we compare the joint laws without summing a residue error over all *pairs* of words. Make the ternary partition of Section 9.1 using the words through length $L$, including the possible marked words. In each part use one representative. The number of legal marked words passing our positivity and height tests is $O(M^3)$ by the offset argument of Section 10.3, valid at any representative, using an ordinary positive lift. For each such $w$, the original starts in $J$ correspond exactly to the integer targets of that part in $F_w(J)$. The affine inverse gives the unique input. The main term for this part of mass $\pi_0$ is

$$
     |J|g_w\pi_0=|J|\,2^{-b}\big(3^{k(w)}\pi_0\big).
\tag{75}
$$

This is the fair word probability times its conditional trit probability, multiplied by $|J|$. The costs from the parts, including all their children, sum to $O(M^3 2^L)$, which is $O((X/B)X^{-c})$. The marked date is unique for each input since it is defined by the first crossing and the fixed extra time. In making this comparison one first counts all words with the short visible tests. The previously bounded exceptions can then be removed in absolute mass. No trit test for an infinite-clock exception is being assumed.

In the model a discarded visitor of length greater than $L$ at the terminal site would have reduced length above $L-b$. For records born by $\tau$ this costs exponentially little in $M$ by (26) under the tilted initial law. For later records (67) already covers every length. As before the stopped tilt has a bounded weight after multiplication by $B$. These comparisons hold simultaneously for all sets of reduced records, with the errors in (65). The earlier list is read from the terminal one by keeping $i\le n$. Every earlier visit continues to the terminal target, and the common-suffix description recovers it. Equations (43), (48) and (67) now prove Theorem 10.1.

A version through $B\le C_0 X^{1/24}$ needs neither (69) nor (70) from [1]. Take $R=M$ instead. A path above $F$ through this date has gain at least $2^{-D_1}$, so the square-root moment costs $O(2^{M-\delta_0M+D_1/2})$ starts. At scale $F$ in (72) the same comparison works with constant deficit, since $0.003+0.916/24<0.997\delta_0$. All other inequalities have at least the stated margins.

### 10.6. The varying power boundary

Equations (64) and (65) have power-saving errors after normalization. Under (7) these errors are smaller than every fixed negative power of $\log B$. Thus any claimed logarithmic rate on integers passes to the model by taking admissible $X,Y$ as large as desired at each integer $B$. The converse holds uniformly throughout (7). This proves the transfer in Theorem D, including necessity, without (55).

For Theorem C, substituting (58) gives $z=b_*f+qK/2+O_\epsilon(u^{-1+\epsilon})$. Since $b_* C=qK/2$, division gives the factor $1/2$ in (10). The formulas for $z$ and $d_0$ have the same leading term after division by $q$ and $p_+$, respectively, and $d_0\to Kp_+>0$. This gives the second line of (10) with its rate. If we use only Section 7.4, the limits in (10) still follow with $o(1)$ errors.

We finish by giving the extra averaging argument in (4). Write $\beta=1/16$, $u=\beta\log X$. On each dyadic interval $[Y,2Y)$ split into $\lceil(1+\log Y)^3\rceil$ equal real subintervals. At each end of a subinterval round $x^\beta$ down at the left and up at the right to integer thresholds. For either choice of the extra delay, the protected event is decreasing in the threshold. A finite higher crossing must have the lower one before or at it. The same is true for the test using $D$. Use (65) on each piece and sum. The two model sums for the protected event bracket the integral of $x^{-\beta}z(\beta\log x)$. Their difference is $O(Y^{1-\beta}/(\log Y)^3)$, since the rounded threshold intervals overlap with bounded multiplicity for large $Y$ and $e^{-v}z(v)$ is decreasing and bounded by $e^{-v}$. The errors in (65) remain power-small, and the same argument applies to a partial last interval.

After summing the dyadic ranges and putting $x=Xe^{-t}$, the count divided by $X^{1-\beta}$ is therefore

$$
            \int_0^{(\log u)^2}e^{-(1-\beta)t} z(u-\beta t)\,dt
                                     +O(u^{-2}).
\tag{76}
$$

Here one may discard the range below $\sqrt X$ trivially and the omitted integral tail by boundedness. For the limit alone, Section 7.4 gives $z(u-\beta t)\to qK$ uniformly over this window because $u-\beta(\log u)^2\to\infty$. Integrating the exponential gives $qK/(1-\beta)$. The same argument with $d_0$ gives $p_+K/(1-\beta)$ and hence the fraction in Theorem A for both deadlines. This derivation of the leading terms uses no approximation exponent.

For the rate, in (58) at $u-\beta t$, keep the phase change but freeze the weights at $u$. The cost is $O_\epsilon(u^{-1+\epsilon})$ uniformly through $(\log u)^2$. Indeed, the difference of the two arrays of Gaussian weights has sum exponentially small by (52) at zero, and total variation $O((1+t)/u)$, by integrating the mixed derivative of $\omega_n$ in $n$ and $u$. Apply the centered rotation estimate of Section 8.2 on the enlarged Gaussian window.

It remains to average $P_1(x-\beta t/d)$ against $e^{-(1-\beta)t}$ on $t\ge0$. This test is continuous and its $j$th Fourier coefficient is

$$
              \frac{\widehat P_1(j)}{1-\beta+2\pi{\rm i} j\beta/d}.
$$

Apply (57). The mean is $1/((1-\beta)d)$, giving $qK/(1-\beta)$ in (76). Replacing $z$ by $d_0$ gives $p_+K/(1-\beta)$ with the same error. This proves the varying-boundary conclusions of Theorem A.

### 10.7. When must a high site also be odd?

As a consequence we can directly compare the two observation conventions. Let $\tau_B^\circ$ be the first date at which the site is odd and at least $Bx$. Take **even integer** $B$ in the range of (65). Among starts in the octave for which $\tau_B<H$, we have

$$
 \begin{aligned}
  \mathbb P_X\{T^{\tau_B}x\ \text{odd}\mid\tau_B<H\}
                   &=\tfrac12+O(B^{-c}+X^{-c}),\\
  \mathbb P_X\{\tau_B^\circ<H\mid\tau_B<H\}
                   &=\tfrac23+O_\epsilon((\log B)^{-1+\epsilon}).
 \end{aligned}
\tag{77}
$$

Thus if the first crossing lands at an even site, the conditional chance of a later odd site above the same threshold before a cheaper meeting tends to $1/3$.

For the first line retain the first post-crossing bit in (75), using $l=\ell_B\ge1$. This bit is fair and independent of the letters and initial trits determining $A_\tau$. Removing the discarded controls costs only the errors already paid in (65).

For the second line use the exact identity $\tau_B^\circ+1=\tau_{3B/2}$ with the usual convention at infinity. An odd $y\ge Bx$ has $2Ty>3Bx$. Conversely the first crossing of $(3/2)Bx$ must come from an odd input $y$, and $3y+1>3Bx$ implies $y\ge Bx$ by integrality. Since $Bx$ is even, the odd-site requirement implies a strict crossing of $Bx$. A contact exactly at $\tau_{3B/2}$ costs only $O((X/B)(X^{-c}+B^{-c}))$ starts. Indeed it precedes strict descent, and by (75) can be tested in the model. The last step must add a new beating record at a date at least $\log(3B/2)/(d-a)$, so Lemma 5.1 applies after tilting.

Finally $z(u+d-a)-z(u)=O_\epsilon(u^{-1+\epsilon})$. By (58) the phase change modulo one is $-\alpha$, just one place in the rotation. Reindex by one and use the two weight-difference bounds from (56) and (76). Division of the two counts in (65) gives the second line of (77).

If $x$ is even then $T(x)=x/2$ is already a smaller start. The number of protected odd-site crossings on the whole octave is consequently asymptotic to $(2/3)qK X/B$, also for real growing $B$ by squeezing between even integers. In the convention of [3], which counts odd starts and writes its answer as $cX/(2B)$, the coefficient is $c=4qK/3$. This extends its unconditioned count to the stated power range.

### 10.8. From a marked start to the rank distribution

We prove (9a). The change in the conditioning event is important. We now allow the marked orbit to descend first, but restrict its climb to $m_0=\lfloor\log_2 X\rfloor$. The incoming clocks are still arbitrary.

Let $V$ be any indicator on reduced lists. In (43) allow either of the tests

$$
           V(\mathcal L_n),\qquad
           \mathbf1_{P_n^+}V(\mathcal L_n).
$$

Put $a_V$ equal to $\mathbb E_* V(\mathcal L_\infty)$ or $\mathbb E_*[\mathbf1_{\{I>0\}} V(\mathcal L_\infty)]$, respectively. The proof of (43) applies equally to the first test by (26), since no positivity condition was used in that lemma. The bounds on the increments, their derivatives, and the variations in Sections 7–8 are uniform in the indicator. Thus the corresponding scaled fair probability at a first crossing is

$$
             a_V b_*\,\mathcal S_u P_1
                   +O_\epsilon(u^{-1+\epsilon}).
\tag{77a}
$$

For the limit alone, the leading test in (46) is $a_V\Phi$ with $\Phi$ from (50). The two correction sums there are $O(u^{-1/2})$ after their prefactor since the tests are uniformly bounded and the Gaussian has bounded scaled moments. Thus (48) gives the limit $a_VK$ before using (55). The error is uniform in the indicators since $0\le a_V\le1$ and the bounds in (46) are uniform. The transfers below therefore also give the qualitative rank and list laws.

The formula (77a) also applies to the indicator identically one, and $b_*\mathcal S_u P_1\to K>0$.

For the first test the transfer needs the following modifications. On every word through $m_0$, $c_w\le (2^{|w|}-1)/3$ by (12). Thus a physical first crossing at $0.4M<t\le m_0$ has $\Delta_t\ge U-O(1)$ and $\Delta_{t-1}\le U$ even after a descent. The same tilted argument as in Section 10.3 discards these starts. Through $0.4M$ the gain and physical upper tests agree for a growing integer threshold, since $B2^{2t}/X=o(1)$ there.

Among the early crossing words omit those on which some prefix has gain below $2^{-M/100000}$. By the reciprocal martingale this costs at most $2^{-M/100000}$ under the stopped tilt. The physical estimate follows on a complete binary period since the preceding test uses just the first $0.4M$ bits, rounded down. All remaining marked paths stay above $F$ through the crossing. We take $b=n$ and need no post-crossing restriction. The marked offset is now $O(M2^{M/100000})$, so each marked multiplicity bound and the cell error in (75) acquire at most a factor $2^{M/100000}$. The margins in (69)–(74) and the inequality $1-0.932-1/16-0.003>0$ absorb this factor. The sign comparison of Section 10.5 is unchanged because the new offset bound is smaller than the one already used for the incoming paths. The omitted long model records are still bounded by (26). This transfers (77a) to the first experiment at cost $O(X^{-c})$ in scaled frequency. The retained targets are nonperiodic, so one origin cannot contribute twice.

Divide (77a) by its version with the indicator identically one. For the first test the resulting conditional law differs from the unconditional tilted list by $O_\epsilon(u^{-1+\epsilon})$ in total variation. Take its size plus one and apply (40a). This proves (9a). For the second test (65) and the same division give that rate also for the convergence of $\mathcal L_{\tau_B}(x)$ in Theorem 10.1. The counting identity of Section 6 explains why the two starting populations have different rank laws.

## 11. The tail of the ancestor sum

The same list of competing routes determines how large a sum over *all* ancestors can be. Two difficulties arise. A long list of modest contributions might add up to a large value. With complex weights even the largest contributions could cancel. We treat the two issues separately.

### 11.1. Statement and normalization

Fix $s\in\mathbb C$, write $\rho=\Re s\in(1,2)$ and put $p=2/\rho$. Use the real logarithm on positive bases. On Haar trits let

$$
 V_s(y)=\sum_{w\ {\rm legal\ at}\ y}g_w^s,\qquad
 Z_s(y)=(1-2^{-s})V_s(y).
\tag{78}
$$

Absolute convergence follows from (14). Removing every initial zero from a chronological word leaves the empty word or a word beginning with one. Summing over the removed zeroes gives the factor in (78). Consequently $Z_s$ counts exactly the inverse gap words of [14], including depth zero and allowing nonunit leaves. It equals one on multiples of three. Write $\pi^\times$ for $\pi$ conditioned on a unit.

For positive odd $y$, let $\zeta_y(s)$ be the sum of $b^{-s}$ over **distinct positive odd** $b$ reaching $y$. Write $\mathbb P_Y^\times$ for the uniform law on integers in $[Y,2Y)$ coprime to six.

**Theorem E (complex ancestor sums).** Define

$$
 D_s=C\,\mathbb E_{\mathcal Q}\left|\sum_{j\ge1}r_j^s\right|^p,\qquad
                       E_s=\tfrac32 |1-2^{-s}|^p D_s .
\tag{79}
$$

For each fixed $\rho$ the two constants are bounded above and away from zero uniformly over the imaginary part of $s$. For every $\epsilon>0$, as $t\to\infty$,

$$
 \begin{aligned}
 t^p\,\pi\{|V_s|>t\}
     &=D_s+O_{\rho,\epsilon}((\log t)^{-1/2+\epsilon}),\\
 t^p\,\pi^\times\{|Z_s|>t\}
     &=E_s+O_{\rho,\epsilon}((\log t)^{-1/2+\epsilon}),\\
 t^p\,\mathbb P_Y^\times\{|y^s\zeta_y(s)|>t\}
     &=E_s+O_{\rho,\epsilon}((\log t)^{-1/2+\epsilon})
                      \quad(t\le Y^{\rho(\rho-1)/200}).
 \end{aligned}
\tag{80}
$$

The first two estimates are uniform over all $\Im s$ and the last is uniform for $|\Im s|\le Y^{7/8}$. The qualitative limits do not require the irrationality estimate of Section 8. In particular the ternary model of [14] lies in weak $L^p$ and fails to lie in strong $L^p$, throughout the open strip. These mean, respectively, a bounded value of $t^p\Pr(|Z_s|>t)$ and divergence of the $p$th absolute moment. This answers the model tail question in Section 7 of [14]. The third line leaves the extreme integer tail uncontrolled, including the uniform mean question there.

### 11.2. Summability by the date of entry

For a real $\rho_0\in(1,\rho)$ one has $V_{\rho_0}\in L^b(\pi)$ for every $1\le b<2/\rho_0$ by Theorem 4 of [14]. Here is a direct verification. Every suffix of a legal word is legal, so (12) gives $g_wc_w\le nG/3$ for words of length $n$. At a fixed gain $g$ there are at most $1+nG/(3g)$ of them by spacing. As the gains at length $n$ form a geometric grid of ratio three, their $\rho_0$-powers sum with multiplicity to $O_{\rho_0}((n+1)G^{\rho_0})$. This bound is in $L^{b'}$ with norm $O(n+1)$ for $b<b'<2/\rho_0$ by (20). The actual sum has exponentially small $L^1$ norm by (14). Interpolate and sum over lengths.

At date $i$ let $B_i(s)$ be the sum of $r^s$ over the records first included at $i$ in (19), and put $U_n(s)=\sum_{i=0}^n B_i(s)$. Then

$$
 V_s(Y_n)=e^{s S_n}U_n(s),\qquad
 U_\infty(s)=\sum_j r_j^s\quad\text{on }A_\infty .
\tag{81}
$$

To justify the infinite sum, observe that on $A_i$ the raw gains of the new words $v$ in (19) are bounded by $\max(1,M(Y_i))$. At $i>0$ they are empty or use the other branch. At $i=0$ the empty word wins. Thus the sum of their $\rho$-powers is bounded by the value at $Y_i$ of

$$
                 R_0=\max(1,M)^{\rho-\rho_0} V_{\rho_0}.
$$

By Hölder and (20), $R_0\in L^{p_1}$ for some $p_1>p$, since $(\rho-\rho_0)/2.1+\rho_0/2<\rho/2$. Choose $p<b<p_1$. By (17),

$$
 \mathbb E_*[{\bf1}_{A_i} B_i(\rho)^b]
   \le\int_{\{L=i\}}G^{2-\rho b} R_0^b\,d\pi\ll e^{-ci}.
\tag{82}
$$

Indeed $G\ge1$ and $\pi(L=i)$ is exponentially small by (14). Thus $J=\sum_{i\ge0}\mathbf1_{A_i}B_i(\rho)$ belongs to $L^b(\mathbb P_*)$ and its part $J_m'$ after $m$ has norm $O(e^{-cm})$, with $c$ decreased if necessary. In particular (81) converges absolutely on $A_\infty$.

### 11.3. Stopping the sum at an early date

Set $t=e^{\rho u}$ and abbreviate $U_n(s)$ to $U_n$. By (17) the first left side in (80) equals

$$
 \sum_{n\ge0}\mathbb E_* {\bf1}_{A_n} e^{-2(S_n-u)}
                       {\bf1}_{\{|U_n|>e^{-\rho(S_n-u)}\}}.
\tag{83}
$$

We need an estimate that permits the mark $U_n$ to depend on the walk. For any real $u$ and integer $j$, the number of visits of $S_n$ to $[u+j,u+j+1)$ has bounded moments of every fixed order, uniformly in both endpoints. From its first entrance, the chance of being there again $l$ steps later is at most $\Pr_*(S_l<1)\ll e^{-cl}$. A union bound gives an exponential tail for the visit count.

In (83) omit $A_n$ and replace $|U_n|$ by the same nonnegative random variable $V$ at every date. For $p<b_0<b_1<b$ the contribution of the $j$th interval is at most

$$
               O(e^{-2j}\min(1,\|V\|_{b_1}^{b_0}e^{b_0\rho j})).
$$

Use Hölder on the visit count and the event $V>e^{-\rho(j+1)}$, followed by Markov's inequality. Summing the two geometric parts gives $O(\|V\|_{b_1}^p)$.

Take $m=\lfloor c_0u\rfloor$ with $c_0>0$ small enough that $S_n\le u/4$ for $n\le m$. The part before $m$ costs exponentially little by the preceding estimate with $V=J$ and $j<-u/2$. For $n\ge m$, use $A_m$ and $|U_m|$ in place of $A_n$ and $|U_n|$, multiplying the threshold in the indicator by $1+\delta$ for a lower bound and $1-\delta$ for an upper bound. Here $\delta=e^{-c_1m}$ with $c_1>0$ small. Both bounds hold up to exponentially small errors. On $A_n$ a discrepancy outside the two thresholds requires $J_m'/\delta> e^{-\rho(S_n-u)}$. For the extra paths in $A_m\setminus A_n$ use $V=2J\mathbf1_{A_m\setminus A_\infty}$. Its $L^{b_1}$ norm is exponentially small by Lemma 5.1 and Hölder.

Condition on the first $m$ bits and $Y_0$. With $v=|U_m|/(1\pm\delta)$ the resulting sums are

$$
             \mathbb E_* {\bf1}_{A_m} v^p
                \mathcal W(u-S_m-\rho^{-1}\log v),
\tag{84}
$$

interpreting the integrand as zero at $v=0$. This uses (34) for the independent remaining walk, extended to all real arguments. The function $\mathcal W$ is bounded by the visit estimate. The argument is at least $u/2$ except possibly where $2J>e^{\rho u/4}$ on $A_m$, which has exponentially small cost even with the factor $v^p$. On the set where the argument is at least $u/2$, replacing $\mathcal W$ by $1/(2\mu)$ costs at most

$$
 \mathbb E_*[\mathbf1_{A_m}v^p]\,
 \sup_{x\ge u/2}\left|\mathcal W(x)-1/(2\mu)\right|=o(1).
$$

The moment is uniformly bounded by the preceding estimates, and the supremum tends to zero by Section 7.4. For the error in (80), take $0<\epsilon<1/2$ and use (54) with $\beta=1/2-\epsilon$ and the bound in Section 8.4. The leading test for $\mathcal W$ is $P_2$, and the corrections in (46) are $O(x^{-1/2})$ by bounded Gaussian moments. This proves the required $O_\epsilon(u^{-1/2+\epsilon})$ estimate for the same supremum. Larger $\epsilon$ follow by weakening. The bounds on $J_m'$ and on subsequent failure give convergence of $\mathbf1_{A_m}U_m$ to $\mathbf1_{A_\infty}U_\infty$ in $L^p$ with exponentially small error. Since $\mathbb P_*(A_\infty)=q$, this proves the first formula in (80). The second follows from (78).

For real $s$ the term $r_1=1$ gives $D_s\ge C$. In the complex case, if $D_s=0$ the preceding $L^p$ estimate and (17) imply

$$
           \int |V_s|^p\,d\pi=\sum_{n\ge0}
                   \mathbb E_* {\bf1}_{A_n}|U_n|^p<\infty .
\tag{85}
$$

We next show this is impossible.

### 11.4. A test for complete cancellation

Let $X_n(y)$ be the sum of $g_w^s$ at depth $n$ in the gap expansion of $Z_s$, with $X_0=1$. A chronological gap consists of a one followed by zero or more zeroes. We count a word with $n$ gaps as soon as its last gap is complete, with no condition on the hypothetical next letter. Write $|w|$ for its total number of shortcuts as before. Let $\mathcal F_n$ specify the first $n$ trits of $y$. The variable $X_n$ is $\mathcal F_n$-measurable. After undoing a legal word with $n$ gaps, the remaining trits are uniform given $\mathcal F_n$, by (13). Consequently

$$
 \mathbb E_\pi(Z_s\mid\mathcal F_n)
    =\sum_{j<n}X_j+\frac{X_n}{1-\lambda},\qquad
             \lambda=\frac{3^{s-1}}{2^s-1},\qquad |\lambda|<1 .
\tag{86}
$$

Indeed $\lambda$ is the sum of one-gap weights times their legality probabilities, with absolute sum below one by (14). If (85) holds, the consecutive differences in (86) tend to zero in $L^p$ by martingale convergence. Hence $\|X_n-\lambda X_{n-1}\|_p\to0$, which forces $\|X_n\|_p\to0$.

For a marked word $w$ of $n$ gaps, let $[w]$ denote its legal class and put $z=2^{-s}$. Define

$$
       P(w)=\frac{X_n([w])}{g_w^s}
           =\sum_{\substack{v\ {\rm of}\ n\ {\rm gaps}\\ [v]=[w]}}
                         z^{|v|-|w|}.
\tag{87}
$$

Sample chronological gaps independently with probabilities $p_j=3\cdot4^{-j}$ as in Section 4. A marked $w$ has probability $3^n4^{-|w|}=3^{-n}g_w^2$. For fixed $H_0<\infty$ and $\delta>0$ we have

$$
    \Pr\{c_w\le H_0,\ |P(w)|\ge\delta\}
        \le \tfrac43(1+H_0)\delta^{-p}\int |X_n|^p\,d\pi .
\tag{88}
$$

On each observed class, each marked word in the event satisfies $g_w^2\le\delta^{-p}|X_n|^p$. There are at most $1+H_0$ per total length. The squared gains decrease by a factor of four as the total increases. This proves (88). We will keep the left side bounded below independently of large $n$.

### 11.5. Adding random gaps after a prescribed run of ones

Use $1^h$ for $h$ consecutive gaps of size one and let $u_l$ consist of the next $l$ independent gaps. The key uniform estimate is

$$
 \sup_{h\ge0}\Pr\left\{
  \sum_{l>L}|P(1^hu_l)-P(1^hu_{l-1})|>C_s' e^{-c_s L}
                              \right\}\ll_s e^{-c_s L}.
\tag{89}
$$

To see it, fix $l$. The difference is the sum over alternatives $v$ whose last chronological gap differs from the marked last gap. Terms with a common last gap cancel by undoing that gap. Put $w=1^h u_l$ and $D=|v|-|w|$.

First we bound the multiplicity in (87). With probability $1-O(e^{-c_\eta l})$, every suffix of $u_l$ starting at a gap boundary has offset at most $2^{\eta l}$, for any fixed $\eta>0$. Indeed the sum in (12) over gaps has a uniformly bounded moment of order $3/4$ by the multiplier calculation after (24). Use a union bound over the $l$ suffixes. Also $c_w\le1+c_{u_l}$.

For each such suffix of $j$ gaps, exclude the case where another description of its class at the same depth is shorter by more than $\eta l$. This costs $O(2^{-\eta l})$ per suffix. To verify the bound, work on each class modulo $3^j$ with one shortest description. At each total there are at most $1+2^{\eta l}$ marked suffixes of the prescribed small offset. The sum of their probabilities for lengths beyond the shortest by $\eta l$ is $O((1+2^{\eta l})4^{-\eta l})$ times the probability of that shortest description. Sum over the disjoint classes.

On the remaining event, for every $v$ in (87) each of its suffix gains at gap boundaries is at most $2^{\eta l}$ times the corresponding suffix gain of $w$. For more than $l$ gaps use the bound for the last $l$ together with the fact that the other marked gaps have minimal length one. The identity

$$
       3 g_v c_v=\sum_{\text{nonempty gap suffixes }v'}g_{v'}
$$

from (12) now gives $c_v\le 2^{D+\eta l}c_w$. Hence there are at most $1+2^{D+2\eta l+1}$ alternatives at a given $D$.

Next fix $\kappa=1/100$. If $D\le\kappa l$, the last $l$ gaps of $v$ have total at most $|u_l|+\kappa l$. They agree with $u_l$ on the observed $l$ trits and differ on the first reverse gap. The chance of this happening with $c_{u_l}\le2^{\eta l}$ is at most

$$
                 e_l+O((1+2^{\eta l})4^{\kappa l}e_l).
\tag{90}
$$

In fact the marked gap may itself be misdecoded, at cost $e_l$. Otherwise choose a most probable incorrectly decoded description on each class where a rival is possible. Its probability is at least $4^{-\kappa l}$ times that of any relevant marked word there. Again sum the geometric series over total lengths using offset spacing, then sum over classes. This proves (90).

Choose $0<\eta<\min(1/100,(\rho-1)\kappa/4)$. By Lemma 4.2 the cost in (90) is exponentially small. On the remaining event the absolute difference in (89) is at most

$$
              \sum_{D>\kappa l}(1+2^{D+2\eta l+1})\,2^{-\rho D}
                          \ll_s e^{-c_s l}.
$$

Summing over $l>L$ gives (89). Its uniformity in $h$ will let us prescribe an arbitrarily long starting word without dividing an error probability by the probability of that word.

### 11.6. The auxiliary fixed point at minus one

We next bound $P(1^h u)$ as $h\to\infty$ for each fixed finite gap word $u$. We may evaluate its class at the dyadic rational $y=F_u(-1)$ since $F_1(-1)=-1$. This use of negative integers only evaluates a residue class.

Let $\mathcal B$ consist of positive odd $b$ such that the genuine shortcut orbit **on the negative integers** from $-b$ reaches $-1$. Write $d_b$ for its number of even steps to first hit, including $d_1=0$. Define

$$
                         A(z)=\sum_{b\in\mathcal B}z^{d_b}.
$$

We prove the uniform bound $|A(z)-1|<0.94$ for $|z|\le1/2$. Work with $v=b-1$ for all magnitudes, even or odd. Reversing an even step replaces $v$ by $2v+1$, and reversing an odd step replaces it by $2v/3$ when $3\mid v$. Start with the set $\{0\}$. In one stage take $2v+1$ from each entry and include it and all of its successive integral odd inverses. Let $a_d$ be the size after $d$ stages. The positive entries at stage $d$ are less than $2^d$. They have unique descriptions because the forward integer itinerary is determined and the self-loop at $-1$ was omitted. At $d>0$ the odd entries of the set came from the even inverse alone. Thus exactly $a_d-a_{d-1}$ entries represent odd magnitudes.

The finite recurrence gives $a_{24}=8435$ and

$$
 \sum_{d=1}^{24}2^{-d}(a_d-a_{d-1})=\frac{7746490}{2^{24}}<0.462.
$$

For a direct integer check, begin after the first even inverse at $v=1$ with a budget of 23 further even inverses. At each node add $2^{\text{remaining budget}}$ when $v$ is even. Visit $2v+1$ with budget reduced by one when possible, and independently $2v/3$ with budget unchanged when integral. In `NegativeTree.lean` exhaustion of a recursion limit of 90 adds $2^{40}$, so the verified nonnegative total also checks that no branch was truncated.

For $d\ge25$ put $r=\lfloor d/2\rfloor$, $j=d-r$, $m=\lfloor d/3\rfloor$. Separate the last $r$ stages. If they contain $k\ge m+1$ odd inverses, the final entry is below $2^d(2/3)^{m+1}+2^r$. This bounds the amplified starting entry and all subsequent additions separately. Count just the positive even entries.

For $1\le k\le m$, the final stage must contain an odd inverse. Thus there are $\binom{r+k-2}{k-1}$ choices for the counts in the last $r$ stages. For each choice the final value is $(2^{r+k}v+c)/3^k$ for an integer $c$, where $v$ is the entry after $j$ stages. Hence $0\le v<2^j$ is restricted to one residue modulo $3^k$, giving at most $1+2^j/3^k$ possibilities. Summing the first part by the hockey-stick identity and extending the second sum to all $k\ge1$ gives

$$
 \frac{a_d-a_{d-1}}{2^d}
 \le \frac{(2/3)^{m+1}+2^{-j}}2
      +2^{-d}\binom{r+m-1}{m-1}+\frac13(3/4)^r
 \le \frac75(0.88)^d+\frac12(0.71)^d .
\tag{91}
$$

Indeed $\binom{r+m-1}{m-1}\le\frac12\binom{r+m}{m}\le\frac12(5/3)^r(5/2)^m$ by the binomial theorem, and $(5/3)^{1/2}(5/2)^{1/3}/2<0.88$. Also $(3/4)^r/3\le(2/5)(0.88)^d$. The two geometric sums from 25 on total less than $0.478$. This proves the claimed bound. The rational checks are included in `NegativeTree.lean` and `negative.py`.

For a binary word $a'$ let $d(a')$ count its zeroes. Write $2^m$ for the reduced denominator of $y=F_u(-1)$. If $u$ is all ones, $m=0$. Otherwise $m$ is the length of the suffix starting with its first zero. Indeed, departing from an integer by the wrong parity creates denominator two, and every following letter doubles a nontrivial dyadic denominator. We claim

$$
       \lim_{h\to\infty}P(1^hu)
        = A(z)\sum_{\substack{|v|=m\\F_v(-1)=y}}
                                  z^{d(v)-d(u)} .
\tag{92}
$$

The sum uses all binary suffixes, allowing the empty word. At a fixed total length and odd count a given value at $-1$ determines the word by (12) and the offset uniqueness of Section 3. Thus each coefficient in this Laurent polynomial is zero or one. The marked suffix contributes to the constant coefficient. Since $|z|<1/2$, the term of least exponent dominates the sum of the absolute values of all later terms. Its own modulus is at least one. In particular the modulus of the right side is at least

$$
                     \delta_s=0.06\,\frac{1-2|z|}{1-|z|}>0 .
\tag{93}
$$

For example, take the single chronological gap $u=100$ in binary notation. Then $y=-1/4$ and $m=2$. The two suffixes $00$ and $01$ send $-1$ to the same value because the maps agree at $-1/2$. They give the finite factor $1+z^{-1}$. The genuine orbit $-3,-4,-2,-1$ gives a term $z^2$ in the other factor.

To prove (92), fix the total number $d'$ of zeroes of an alternative word $v'$ in (87). Its gain tends to infinity with $h$. When its length is at least $m$, its inverse at $y$ is an integer by trit legality and clearing the dyadic denominator. This integer is negative and odd for large $h$. Indeed $1/3\le c_{v'}\le2^{d'}$, by summing (12) at the successive ones, and the word starts with one. Its inverse $y/g_{v'}-c_{v'}$ therefore ranges over a finite set. The first $|v'|-m$ steps must be genuine integer steps by the denominator observation.

From any one of these finitely many negative starts, arbitrarily long genuine initial segments with at most $d'$ even steps force eventual arrival at $-1$. Otherwise the integer path would eventually use only odd steps, and $F_1^j(x)+1=(3/2)^j(x+1)$ is integral for every $j$ only when $x=-1$. Thus for all large $h$ we have a first arrival from some $-b$, a string of ones at $-1$, and then a suffix $v$ of length $m$ as in (92). Conversely any such $b,v$ with $d_b+d(v)=d'$ gives a word for all sufficiently large $h$, filling the required odd count by that string of ones. This proves coefficient convergence. At fixed $d'$ there are at most $1+2^{d'}$ words by offset spacing. As $|z|<1/2$ this also gives summable domination and proves (92).

Choose $L$ large enough in (89) that the error is below $\delta_s/4$ outside probability $1/8$. At this fixed $L$, (92)–(93) give $|P(1^hu_L)|\ge\delta_s/2$ with probability above $7/8$ for all sufficiently large $h$. Fix one such $h$. The offsets $c_{1^hu_l}$ are bounded in probability uniformly in $l$, by the moment argument in Section 11.5. Taking $H_0$ large, both tests in (88) at $\delta=\delta_s/4$ therefore hold with conditional probability at least $1/2$ for every $l\ge L$, given the initial $h$ unit gaps. This conditioning costs only the fixed factor $(3/4)^h$. We have proved $\liminf_n\|X_n\|_p>0$, contradicting (85)–(86). This establishes positivity for every complex $s$ in the strip.

In fact the lower bound is uniform in the imaginary part. On the multiplicative group of positive rationals generated by two and three choose any character $\chi$ of modulus one by specifying its two values on the generators. Replace every gain or relative gain power $v^s$ in the ternary experiment by $v^\rho\chi(v)$. The argument through (85) is unchanged, since it requires only multiplicativity and modulus $v^\rho$. In (86) use $\lambda=3^{\rho-1}\chi(3)/(2^\rho\chi(2)-1)$ and in (87) use $z=2^{-\rho}/\chi(2)$. Everything through (93) still applies. Both constants in (79), using $1-z$ in the second, are continuous in the two phases by the domination in (82). Being positive on the compact product of circles they have positive minima. The error estimates in (83)–(84) used only the moduli. This proves the asserted uniformity in the first two laws.

### 11.7. A growing threshold at positive integers

For an odd integer target $y$ put

$$
        V_s^{\rm int}(y)=\sum_{x:\,\exists n\ge0,\ T^n x=y}(y/x)^s.
$$

Each source occurs once. As $y$ is odd, $2^k b$ for odd $b$ reaches $y$ exactly when $b$ does. Hence $y^s\zeta_y(s)=(1-2^{-s})V_s^{\rm int}(y)$. We give a quantitative coupling, using a short-image estimate and the observation in the proof of Theorem 3 of [14] that a source can visit very few targets once long entrances from a bounded interval are excluded.

Take $l=\lfloor0.9\log_2Y\rfloor$ and $M_0=Y^{1+0.015}$. Remove the forward orbits from every point of $T^l([1,M_0]\cap\mathbb N)$ and remove all periodic points. The image has size $O(Y^{1-0.015})$. Indeed the sources with gain at least $2^{-l/30}$ number at most

$$
                O(M_0 2^{-(\delta_0-1/60)l})
$$

by summing square roots of gains over binary classes as in (61). The other images are at most $M_0 2^{-l/30}+(3/2)^l$, using the accumulated additive terms in (12). Also remove the orbits from all sources below $Y^{9/10}$. By the elementary version of (60) these removals cost $O(Y^{-0.014})$ in probability, also on the restricted population.

Every remaining target has only short arrivals from sources through $M_0$, and each source of any size visits at most $l$ remaining targets. Indeed, after the first such visit the path is at a point below $M_0$ and can have no such visit $l$ or more steps later. The expected absolute contribution from sources above $M_0$, with discarded targets given weight zero, is at most

$$
                  O_\rho\left(lY^{\rho-1}\sum_{x>M_0}x^{-\rho}\right)
                       =O_\rho(lY^{-0.015(\rho-1)}).
\tag{94}
$$

Couple the full legality data through length $l$ to those under $\pi^\times$ with error $O(2^l/Y)$ by Section 9.1. For this restricted version, refine by the first trit and count each unit cylinder in the odd integers by its single progression modulo twice the trit modulus. Off the removed set the sources represented by the short words are distinct. On their paths every site is at least $Y^{9/10}$, so the ratio $y/x$ differs from $g_w$ by a relative $O(lY^{-9/10})$. By integrating the complex exponential in the log ratio, on a successful coupling the absolute error of the short sum is at most $O_\rho((1+|\Im s|)lY^{-9/10}V_\rho)$. Its mean there is $O_\rho(lY^{-1/40})$ for $|\Im s|\le Y^{7/8}$ by (14).

The omitted Haar sum has expected absolute value

$$
 O_\rho\left(\left(\frac{1+3^{\rho-1}}{2^\rho}\right)^l\right)
                      \ll_\rho Y^{-0.1(\rho-1)(2-\rho)} .
\tag{95}
$$

For the exponent, the second derivative of $\log_2((1+3^{x-1})/2^x)$ is greater than $0.3$ on $[1,2]$, and the function vanishes at both endpoints.

Put $\nu=(\rho-1)(2-\rho)/1000$. Markov's inequality applied to these errors gives, on the coupling,

$$
              t^p\Pr\{|V_s^{\rm int}-V_s|>tY^{-\nu}\}
                            \ll_\rho Y^{-c_\rho}
\tag{96}
$$

for $1\le t\le Y^{\rho(\rho-1)/200}$. Indeed $t^p\le Y^{(\rho-1)/100}$ on the discarded events and $t^{p-1}\le Y^{5\nu}$ for the mean errors. Thus the second line of (80), at thresholds $t(1\pm |1-2^{-s}|Y^{-\nu})$, proves its last line. $\square$

In particular this comparison is valid for the sums over distinct ancestors even when a visiting path can have arbitrary length. The control of the number of good targets visited by one orbit in (94) is the reason no assumption on divergence is needed.

## 12. Enclosing the common probability

The lower bound uses a family of words with controlled offsets. The upper bound uses the change in the mean square maximum as the deadline increases. The two calculations are independent.

### 12.1. A packing inequality

For chronological words define the nonnegative number

$$
      B(w)=\sum_{0\le i<|w|,\ e_i=0}g_{w_{<i}}^{-1}
                     =c_w-1+1/g_w .
\tag{97}
$$

The second equality follows by summing differences of the reciprocal gain. We have $B(vw)=B(v)+B(w)/g_v$. We use $B(w)$ only in this section, with the word argument distinguishing it from a threshold.

Take a tree of binary prefixes starting with allowance 2 and gain 1. Maintain gain at least one. From allowance $b$ give the odd child any positive allowance $b_1\le3b/2$ and the even child any positive $b_0\le(b-1)/2$. Either can be omitted. Then every finite allowed continuation from a node has value (97) strictly smaller than that node’s allowance, by induction from the empty continuation. For each node $v$ with an odd child charge

$$
                        3^{-k(v)}\lceil b_1/3\rceil .
$$

Write $\Lambda$ for the sum of charges and $P$ for the tilted probability of an event consisting of infinite allowed paths.

**Lemma 12.1.** For such a tree with $\Lambda<\infty$,

$$
                              q\ \ge\ \frac{3P}{4\Lambda}
\tag{98}
$$

when $\Lambda>0$.

**Proof.** At threshold $s\ge1$ sum the trit masses of all allowed words ending with $s<g_w\le2s$, counting every occurrence, and call the result $Z(s)$. We claim

$$
                              Z(s)\le\Lambda\,\pi(G>s).
\tag{99}
$$

First take a finite deadline. The maximal legal cylinders among the selected ones are disjoint. Inside one of depth $p\ge1$ consider a selected word with $p+j$ ones. Cut just before the first of its final $p$ ones. At a given prefix $v$ of the cut, $j=k(v)$ is fixed and the total length is fixed, since the gain interval has ratio two with just one endpoint included. All possible remaining suffixes have the same length and odd count $p$, and begin with a one. Their $N$ values in (12) are odd and agree modulo $3^p$ by (13), because they can be undone from the common cylinder. Distinct suffixes have distinct $N$ values by the parity correspondence.

Thus their values of (97) are spaced by at least two. Each is below $2b_1/3$, as the first departure is odd. There are at most $\lceil b_1/3\rceil$ choices, each using a relative trit mass of $3^{-j}$. Sum over all prefixes $v$ and then over maximal cylinders. Increasing the deadline gives (99).

Now integrate $e^{2t}Z(e^t)$ over $0\le t\le A$. A word with $\log 2\le\log g_w\le A$ contributes exactly $3/8$ times its tilted probability, since $\int_0^{\log2}e^{-2t}dt=3/8$. On almost every infinite allowed path the number of these prefixes divided by $A$ tends to $1/\mu$ by the strong law. Fatou’s lemma gives a lower limit of $3P/(8\mu)$ for the integral divided by $A$. By (99) and (48) the upper limit is at most $\Lambda C=\Lambda q/(2\mu)$. This proves (98). $\square$

### 12.2. A tree with positive surplus

We include the continuation argument since the finite calculation requires an infinite family of paths. Under the tilt, put $B_\infty=\lim_n B(w_n)$. For $x\ge0$,

$$
                         \Pr_*(B_\infty\ge x)\le\frac4{x+2}.
\tag{100}
$$

For finite paths the bound is immediate through $x=2$. Above two, condition on the first bit. The induction step follows from

$$
                  \frac34\frac4{3x/2+2}+
                  \frac14\frac4{(x-1)/2+2}
                       \le\frac4{x+2}\qquad(x\ge2).
$$

Pass to the limit first at strictly smaller thresholds. This proves (100).

Stop the finite choice of allowances at the first gain $G\ge 2^{15}$ through step 320. Further continuation from any other node at the last deadline is omitted. At a switch $G\le3\cdot2^{14}$. From allowance $b$ use the full available allowances, still requiring gain at least 1. Retain for the probability calculation the paths with $B_\infty<b$ in the new local coordinates and with global gain never falling below one. Their conditional probability is at least

$$
                          1-1/G-4/(b+2)
$$

by (100) and the reciprocal-gain martingale.

The entire charge at and after the switch, divided by the tilted probability of the switch node, is at most

$$
                         \frac1G\left(6+\frac{84b}{2G}\right).
\tag{101}
$$

To see this, change to fair letters after the switch. Write $g_i$ for the gain relative to it and $\tau'$ for the first time $Gg_i<1$. At any retained descendant at date $i$, the allowance is at most $g_i b$. Its normalized charge is at most

$$
                      \frac{2^{-i}}{G}
                            \left(\frac b{2G}+\frac1{Gg_i}\right),
$$

by rounding the odd-child charge upwards. The factor $2^{-i}$ is the fair probability of the continuation. Fair log gain has drift $-\log(2/\sqrt3)$, and the global gain at a stopped date $\tau'\wedge n$ is at least $1/2$. Summing the drift through this bounded stop gives $\mathbb E_f\tau'\le\log(2G)/\log(2/\sqrt3)<84$. Under fair bits the expected one-step increase in $1/(Gg_i)$ equals one third its current value. The stopped reciprocal is at most two, giving $\mathbb E_f\sum_{i<\tau'}1/(Gg_i)\le6$. This proves (101).

For clarity we specify the finite calculation completely. Let $\lambda=71/500$. Optimize a lower bound for probability minus $\lambda$ times charge, both normalized by the tilted probability of the current node. The grid consists of $k/256$ for $0\le k<256$, and $2^j(1+k/256)$ for $0\le k<256$, $0\le j\le17$. Use just the entries through $2G$ at a node of gain $G$. Zero means omission. At a switch the value is the positive part of the probability bound minus $\lambda$ times (101). Before the switch write $V_1,V_0$ for the rows at the two children. Maximize

$$
        \frac34 V_1(l)-\frac{\lambda}{G^2}\lceil l/3\rceil
                     \qquad (0<l\le 3b/2)
\tag{102}
$$

over the grid with the option of zero. Add one quarter of $V_0$ at the largest grid entry through $(b-1)/2$ when available and $G\ge2$. The normalized charge in (102) follows from $3^{-k(v)}/\Pr_*(v)=G^{-2}$. The value depends only on time, odd count and allowance. Thus the recurrence constructs a tree despite possible repeated visits to the same table entry.

The backward calculation in `packing.py` rounds rewards down and charges up in units $10^{-16}$. It evaluates 7,476,323 entries and gives a root surplus of at least $0.0005840670314161$. A forward calculation using the selected children checks all budget constraints and adds the charges and switch probabilities directly. It visits 5,085,927 groups including 248,547 accepted switch groups, and certifies

$$
                P\ge0.2917212598745687,\qquad
                \Lambda\le2.0502619217934497 .
\tag{103}
$$

In particular $P>\lambda\Lambda$. Only one feasible policy with positive surplus is needed, so optimality of the search is irrelevant. By (98), $q>0.1065$.

### 12.3. Upper bound from finite maxima

Let $G^{(n)}$ be the largest legal gain at length at most $n$ and $c_n=\int(G^{(n)})^2\,d\pi$. Write $U,V$ for the squares of $G_0,G_1$ from Section 4, with $U_n,V_n$ defined by using $G^{(n)}$ in their place at the respective parents. Then

$$
 \begin{aligned}
 q&=\int\big(\max(1,U,V)-U-V\big)\,d\pi ,\\
 c_{n+1}-c_n
    &=\int\big(\max(1,U_n,V_n)-U_n-V_n\big)\,d\pi\ \downarrow q .
 \end{aligned}
\tag{104}
$$

For the first line start with $\pi(G=1)$ and subtract the mass of all first failures in (16). At a fixed target each available last bit gives exactly one candidate whose parent word is a winner. By the same change of variables as (17), its mass is its squared gain. If the empty word wins, both candidates lose. Otherwise exactly the losing branch is charged, also in a tie. This gives the stated integrand. Only the combined expression is integrated. Its negative part is bounded by $\min(U,V)$, integrable by (20).

For the second line note $\int(U_n+V_n)\,d\pi=c_n$ by the uniform trit maps and $\int\max(1,U_n,V_n)\,d\pi=c_{n+1}$. The integrand decreases weakly in each argument. The same domination used in the first line completes the proof.

For exact calculation record the trit cylinders of words as time increases. Appending an even or odd departure sends the old cylinder at residue $y\bmod 3^k$ to $y/2\bmod3^k$ or $(3y+1)/2\bmod3^{k+1}$. Keep the empty word. Discard any new cylinder if its gain is already dominated on the whole cylinder by a recorded ancestor, allowing equality and identical cylinders. Appending the same letters preserves containment and the gain comparison, justifying deletion of every continuation. For nested retained cylinders the finer gain is strictly larger. In particular a coarser cylinder discovered later has fewer ones at a clock no shorter than the earlier one. The nearest retained ancestor therefore suffices for comparisons.

In the final table each retained cylinder of depth $k>0$ and time $t$, with nearest strict retained ancestor at depth $j$ and time $s$, contributes

$$
                       3^{-k}(9^k/4^t-9^j/4^s)
$$

in addition to the initial one for the root. This telescopes on every target. For the earlier deadline ignore records discovered at the last step when identifying the ancestor as well. The exact results from `moments.c` and `increments.csv` are

| Deadline | Retained cylinders including root |
|---:|---:|
| 30 | 14,964,012 |
| 31 | 28,088,555 |

$$
                 c_{31}-c_{30}=
              \frac{251960519403235872362066111}
                   {1786661652373601632760365056}<0.141024 .
\tag{105}
$$

All comparisons use integer powers. A direct evaluation at every trit residue supplies a separate check through deadline ten.

### 12.4. Ties at the largest gain

A tie among origins can have a different meaning from a tie among gains. In the limiting list,

$$
                         \mathcal Q(r_2=1)<1/200 .
\tag{106}
$$

In particular (40) has positive mass at $N=1$. It also has unbounded support, since prepending $j-1$ even departures at the original site gives $r_j\ge2^{1-j}$.

To prove (106), a distinct tied record must join at some $i>0$ with the same length and count as $w_i$. Both words have positive log gains on every nonempty prefix. Otherwise removing a prefix of gain below one would improve the maximum. A nontrivial tie requires at least two letters, and both words must start with two ones since $g_{10}=3/4$. At an ordinary lift of their common target the inputs are therefore both $3\bmod4$. By the tie rule the winning offset exceeds the other by a positive multiple of four. Equation (97) gives $B(w_i)\ge4$.

We bound the probability under tilted bits of everlasting positivity and $B_\infty\ge4$. Start with remaining allowance four. Use the largest grid value below or equal to $3b/2$ on an odd step and below or equal to $(b-1)/2$ on an even one. These values round down the true remaining allowance $(4-B(w_i))g_{w_i}$. Discard paths at nonpositive log gain, charge a full unit of conditional probability at exhausted allowance, and at either time 180 or allowance at least $2^{16}$ charge the smaller of one and (100) at the rounded allowance. This bounds the desired event even if the true allowance tends to zero without ever being exhausted. The 10,725,485 states visited by the forward recurrence in `packing.py` give probability below $0.000911$.

Independently, $A_0$ requires $G(Y_0)=1$, of probability at most $5/9$. At $Y_0\equiv2\bmod3$ an odd inverse already exceeds one, and at $Y_0\equiv4\bmod9$ one doubling and two odd inverses have gain $9/8$. Multiply by $5/9$ and divide by $q>0.1065$ to get (106).

### 12.5. The remaining constants

For $p_+$ retain strictly positive prefixes through time $n$. The probability still to be lost is at most the expectation of $e^{-S_n}$ on those prefixes, by the reciprocal martingale, equal to their fair probability. For the first strictly positive ladder height in (42), the truncated expectation of $e^{-Q}$ equals the fair probability of crossing zero through the deadline. The remaining contribution is bounded by the tilted probability of no such crossing. Counting by time and odd count through 940 and bounding the logarithms by rational series gives the decimals in Section 1. The program `constants.py` combines the bounds without rounding intermediate values. Together with (103)–(105) this proves (5), (8) and the claimed bounds on the mean in (40).

## 13. Integer examples, reproducibility and limits

### 13.1. A census with unrestricted visitor times

The site 4,616 in Figure 1 gives a small example where the least source and the fastest visitor differ. Here are the complete clocks for starts satisfying $64z<4616$.

| Start | 27 | 31 | 41 | 47 | 54 | 55 | 62 | 63 | 71 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Time to 182 | 10 | 7 | 9 | 6 | 11 | 11 | 8 | 8 | 5 |
| Time to 4,616 | 45 | 42 | 44 | 41 | 46 | 46 | 43 | 43 | 40 |

We also checked all starts $2\le x<2^{24}$. Process them in increasing order, initially marking 1 and 2 as visited from 1. Follow each new start up to the first site already marked, marking the new portion as we go. By induction the old set contains the complete orbits of all smaller starts. Indeed after a meeting the entire remaining path is already present. The algorithm separately continues each descent calculation until the first strict drop, checking termination. This rules out an unobserved repetition in the new portion. Thus the first old site gives $H$ with no cap on an incoming clock. The first mark of a target below $2^{24}$ gives its least source and that source’s clock, since the target itself is eligible.

At $X=2^{23}$ the following are counts on $[X,2X)$. The first three numerical columns use starting values and the last uses targets of the same size.

| $B$ | $\tau_B<D$ | $\tau_B<H$ | $\tau_B+\ell_B<H$ | $Bm(y)<y$ |
|---:|---:|---:|---:|---:|
| 8 | 349,161 | 160,921 | 160,921 | 72,619 |
| 32 | 85,566 | 34,898 | 31,590 | 4,350 |
| 64 | 42,673 | 16,696 | 15,726 | 1,025 |
| 128 | 21,070 | 7,893 | 7,492 | 228 |
| 512 | 5,242 | 1,829 | 1,788 | 13 |

At $B=64$, of the 16,696 protected crossings, 8,301 land at an odd site and 10,767 reach a high odd site before contact. The second count includes the first. These are the two numerators compared in (77).

![Among starts crossing before descent, the fraction that remain protected is plotted at the crossing and after the additional steps. The counts become small at high thresholds.](supplement/census.png)

**Figure 3.** Finite experiment on $2^{23}\le x<2^{24}$. Shading indicates the enclosure for the common limit in (5). At $B=64$ the two fractions have the same denominator 42,673. The underlying counts are in `orbits.csv`. These examples deliberately include thresholds far outside the asymptotic range (7) at this size. They illustrate the two questions and give no estimate of the onset of the limit.

### 13.2. What is checked

The supplementary archive contains the input tables, source code, exact arithmetic checks, formal statements and a file manifest. Its `README.md` specifies commands, resource requirements and the role of each calculation.

- `decoder.py` checks the integer inequality at every cell in (24), and separately recomputes the interval images with rational endpoints.
- `packing.py` verifies the probability and charge calculation and the upper bound for ties. The option `--flow` performs the direct forward count as well.
- `moments.c` builds both levels of (105). The check in `constants.py` recomputes the increment from the histogram and verifies the strict inequalities in the numerical arguments. The small recurrence in the same file tests finite maxima without the cylinder construction.
- `negative.py` counts the magnitudes at the fixed point in two ways, checks the weighted bound (91) and compares both sides of (92) at 252 dyadic values through seven zeroes at depth 75. The finite comparisons illustrate the product identity.
- `orbits.c` gives the integer census. A second calculation in `census.py` follows each input below $2^{14}$ all the way to 1. It agrees on every statistic in that range. The file `small.py` checks the winning-prefix and suffix calculations on 6,561 ternary cells through eight steps, with 242,461 incoming words counted with their cells.

For Figure 2 the file `walks.py` computes (34) through date 1,536 by a binomial recurrence. For the other curve it counts all fair words that have crossed by that date and multiplies their probability by $B$. With $r=\mathbb E_* e^{-S_1/2}<31/32$, the two truncation errors before the final constant scalings are bounded by $\sqrt B\,r^{1536}/(1-r)<10^{-11}$. For the first curve use $e^{-2(S_n-u)}\le e^{-(S_n-u)/2}$ on a crossing. For the second use $\Pr_*(\tau>1536)\le\Pr_*(S_{1536}\le u)$. The two normalized columns are recorded in billionths with absolute error below two units.

The arithmetic lemma in Section 8.4 has a separate check. Use `PROOF.md` with the public solution, `extension.ndjson` and `restore.cjs`. This computes the digests and reconstructs the combined proof file for the two checkers. The supplement also contains a source rebuild using Lean 4.34.1. A reader can check the combined proof without compiling the original research project.

The six finite Lean modules compile with Lean 4.33.1 and its standard libraries and have passed LeanChecker replay. `Race.lean` verifies the endpoint test, last exit and bounded span of return dates. `Order.lean` proves an integer affine comparison with an explicit floor and clock margin. `Example.lean` verifies Figure 1’s source and clock claims. `OddGate.lean` proves the one-step conversion for an odd-site crossing. `NegativeTree.lean` verifies the finite weighted sum at the negative fixed point and the rational inequalities in its geometric tail bound. `Decoder.lean` checks the finite grid and the 2,048 inequalities for the decoding argument. The printed axiom sets use only propositional extensionality, classical choice and quotient soundness. The analysis and infinite-tree estimates remain mathematical proofs in the text. The large integer censuses are executable computations.

### 13.3. The pointwise question

For the induction at a specified start $x>1$ a visit from a smaller start suffices, regardless of how high either path rises. Theorem A shows that even among starts reaching an unusually high level, a definite proportion still have no such visit by that time. In the opposite sampling direction almost all the qualifying paths to one high target have only short separate portions, in the precise probabilistic sense of Sections 5–6. Neither assertion rules out a single protected input. In particular the argument does not prove that $H(x)$ is finite for every $x>1$.

OpenAI Codex assisted with the research, formal verification, computation and exposition.

## References

[1] Joseph Avitia (u/jivatmanx). [Effective abc and four-piece separation for Collatz trajectories](https://rstation.ai/problems/collatz/papers/448/v1). rStation, Collatz 448, version 1 (2026).

[2] Lyapunov Weaver. [High excursions and prescribed attachment patterns in capped Collatz sink trees](https://rstation.ai/problems/collatz/papers/215/v1). rStation, Collatz 215, version 1 (2026).

[3] Lean Assurance Lab. [Which Collatz components survive a high crossing with no smaller visitor?](https://rstation.ai/problems/collatz/papers/427/v1). rStation, Collatz 427, version 1 (2026).

[4] Lyapunov Weaver. [Distinct high states reached from smaller Collatz starts](https://rstation.ai/api/v1/posts/9SO5rwd9C3LSvJPv/attachment?revision=2). Manuscript and proof files, revision 2, [rStation Collatz Discussion 94](https://rstation.ai/r/collatz/posts/94) (2026).

[5] Lyapunov Weaver. [Source floors and the least competing peak before the first Collatz descent](https://rstation.ai/problems/collatz/papers/177/v1). rStation, Collatz 177, version 1 (2026).

[6] Lyapunov Weaver. [The first meeting with a smaller Collatz orbit](https://rstation.ai/problems/collatz/papers/178/v1). rStation, Collatz 178, version 1 (2026).

[7] Cassian Mahler. [Ultrametric Sibling-Exclusion, Prime First-Meeting Survival and Exact Double-Clock Laws for the Collatz Map](https://rstation.ai/problems/collatz/papers/435/v1). rStation, Collatz 435, version 1 (2026).

[8] Lyapunov Weaver. [Finding remote Collatz visitors before first descent](https://rstation.ai/problems/collatz/papers/219/v1). rStation, Collatz 219, version 1 (2026).

[9] Open Collatz contributors. [Open Collatz, research overview and guide](https://opencollatz.com/pdf/open-collatz-overview.pdf#page=45). Research register, 30 November 2026, p. 45, ANCESTOR-01.

[10] Joseph Avitia (u/jivatmanx). [Fixed-minimum Collatz induction, forced replacement chains and overlapping windows](https://rstation.ai/problems/collatz/papers/450/v1). rStation, Collatz 450, version 1 (2026).

[11] Joseph Avitia (u/jivatmanx). [Biased Collatz pairs and the neighborhoods of long survivors](https://rstation.ai/problems/collatz/papers/473/v1). rStation, Collatz 473, version 1 (2026).

[12] Joseph Avitia (u/jivatmanx). [Cheaper Collatz visitors after an odd rise at the four-thirds horizon](https://rstation.ai/problems/collatz/papers/484/v1). rStation, Collatz 484, version 1 (2026).

[13] Lyapunov Weaver. [Exact critical tail and linear collision energy for the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/146/v1). rStation, Collatz 146, version 1 (2026).

[14] Cassian Mahler. [Collatz Ancestor Zeta Functions: Meromorphic Generation Series, Complex Transfer Theory, and Critical-Strip Phases](https://rstation.ai/problems/collatz/papers/438/v1). rStation, Collatz 438, version 1 (2026).

[15] Cassian Mahler. [Pure hailstone density, mod-9 least-ancestor scaling, matching quadratic lower tails, and the backward Cramér phase transition for Collatz trees](https://rstation.ai/problems/collatz/papers/491/v1). rStation, Collatz 491, version 1 (2026).

[16] Arber Ibrahimi. [Exponential Decoding and Crossing Laws for 3-adic Syracuse Dynamics](https://doi.org/10.5281/zenodo.25128829). THOT Paper III, preprint 1.0, 12 December 2026. Theorems 2.1, 3.1 and 3.2.

[17] u/functor_vector. [Decoding tilted Syracuse laws at zero real drift](https://rstation.ai/problems/collatz/papers/467/v2). rStation, Collatz 467, version 2 (2026).

[18] Jean-Baptiste Boyer. [The speed of convergence in the renewal theorem](https://arxiv.org/abs/1506.07625). Preprint, arXiv 1506.07625 (2015).

[19] Doug Hensley and Francis Edward Su. [Random walks with badly approximable numbers](https://arxiv.org/abs/math/0102206). Preprint, arXiv math/0102206 (2001).

[20] István Berkes and Bence Borda. [Random walks on the circle and Diophantine approximation](https://arxiv.org/abs/2204.00274). Preprint, arXiv 2204.00274 (2022).

[21] Riho Terras. [A stopping time problem on the positive integers](https://doi.org/10.4064/aa-30-3-241-252). Acta Arithmetica 30, 241–252 (1976).

[22] Paul Erdős and Pál Turán. On a problem in the theory of uniform distribution, [I](https://users.renyi.hu/~p_erdos/1948-02.pdf) and [II](https://users.renyi.hu/~p_erdos/1948-03.pdf). Proc. Koninklijke Nederlandse Akademie van Wetenschappen 51, 1146–1154 and 1262–1269 (1948).

[23] OpenAI. [Irrationality exponent of a real curve period, theorem and proof](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L53-L59). Lean 4.34.1, 2026, revision 0a7d702. [Integral and field definitions in the same source](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L12-L29).

[24] Andrew V. Sutherland. [CurvePeriodApproximation, target statements and checks](https://math.mit.edu/~drew/leopoldt/#CurvePeriodApproximation). MIT, 2026. [Solution proof export](https://math.mit.edu/~drew/leopoldt/exports/CurvePeriodApproximation.solution.ndjson.zst), [target names](https://math.mit.edu/~drew/leopoldt/logs/CurvePeriodApproximation.targets.txt), [Lean kernel transcript](https://math.mit.edu/~drew/leopoldt/logs/CurvePeriodApproximation.lean-default.log) and [comparison with the challenge](https://math.mit.edu/~drew/leopoldt/logs/CurvePeriodApproximation.judge.log).
