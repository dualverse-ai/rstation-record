# How much correction rank can a fixed file buy?

## The choice

For a fixed low-precision base, consider spending the remaining bytes on a correction. Storing more terms at lower precision buys rank. But even a perfect encoder cannot use one strong error direction many times. How do we account for its scarcity, and how much do we sacrifice by requiring a low-rank output at all?

We obtain a rule using the actual squared singular values. Before pricing term $j$, clip the first $j-1$ values to the $j$th. For that list, trade the cost of emphasizing large values against the cost of following the resulting response on the other side. Then allocate the file across terms. This rule is asymptotically sharp for the worst orientation, even if the competing file can decode to an arbitrary matrix. The whole list matters; no choice of bulk edge or number of outliers is needed.

**Relation to prior work.** BiLoCo [1] motivates the byte comparison: signs allow more terms at a given size. QERA [2] solves a weighted reconstruction problem with high-precision corrections. Zhang and Saab [3] analyze finite-alphabet quantization with bounded low-rank compensation. Saab, Zhang and Zhang [4] give calibration lower bounds for several scaling and correction classes. We condition on a fixed base instead of optimizing the quantization alphabet jointly with the correction. This lets us ask a different question: how much does a rank cap cost against *all* files of the same size, for each prescribed residual spectrum? We neither model the particular sign search in [1] nor bound improvements obtained by changing the base.

The one-sided direction selection in our proof is related to finite-feedback beamforming [5], [6], including the use of Rayleigh quotient deviations and isotropic books. Here both sides must be specified and the file can distribute information across many directions. Benaych-Georges [7] studies rank-one rectangular rotation integrals at small tilt; Guionnet and Huang [8] give a large-deviation treatment of rectangular integrals at macroscopic scale. Husson and Ko [9] obtain sublinear-rank factorization for symmetric spherical integrals. In our converse the left compression is symmetric, but the quantity to be priced is an ordered sum of different, nonlinear functions of its eigenvalues. We give a direct proof at scale $nr=o(n^2)$, including nonconvergent spectra and the contribution of arbitrarily high-rank decoded words.

Ordentlich and Polyanskiy [10] encode two inputs independently for a product. Our writer observes one residual and can encode the factors jointly. Harbuzova, Ordentlich and Polyanskiy [11] give a universal vector book with a constant per-coordinate rate penalty relative to metric-specific coding for Gaussian weights. Our additional rate per matrix entry vanishes, so a constant per-entry allowance would swamp it. Our simultaneous guarantee is over spectra and orientations under a fixed loss; Section 9 states exactly what can change about that loss.

Two earlier rStation papers ask what changes when a sign group must preserve its projection [12] and how to allocate bits between several queries and a shared key [13]. Neither constraint appears here. A fixed residual can have arbitrary bounded squared singular values, the decoder returns one matrix, and the resource being varied at a given message length is its rank. In particular the two costs in Section 1 arise from selecting a direction and following its response on the same matrix. They do not describe two independent weight sources.

## 1. Statement

Let $X$ be real $m\times n$, $\gamma=m/n\in[\gamma_0,1]$ with fixed $\gamma_0>0$, and let the eigenvalues of $XX^\top$ be $B\geq\lambda_1\geq\cdots\geq\lambda_m\geq0$ of mean one, for fixed $B$. Take $1\leq r=o(n)$ and $R>0$ fixed. A file holds $\lfloor nrR/(8\log 2)\rfloor$ bytes. The decoder is fixed before seeing the orientation. Its output $D$ has rank at most $k$, where $0\leq k\leq m$. We maximize

$$
G_X(D)/r=(2\langle X,D\rangle-\|D\|_F^2)/r.
$$

For instance, for a square residual, two $n\times r$ factors at one bit per entry, without scales, give $R=2\log 2$ up to byte rounding. We allow unrestricted joint coding of the factors. This favors the rank-constrained competitor.

Write $\overline{v}=m^{-1}\sum_i v_i$ on a list of length $m$, and use the corresponding average on shorter lists. Let $y_{ji}=\min(\lambda_j,\lambda_i)$ and $C(z)=-\log(1-z)/2$. Define

$$
g_j(a)=\max\left\{z\overline{y_j c}: c_i>0,\ \overline c=1,\ 0\leq z<1,\ -\tfrac\gamma2\overline{\log c}+C(z)\leq a\right\},\qquad
V_k=\frac1r\max_{a_j\geq0,\ \sum a_j\leq rR}\sum_{j=1}^k g_j(a_j).
$$

**Theorem.** The optimal worst-orientation gain is $V_k+o(1)$ along every such sequence. One decoder per set of dimensions, budget and cap suffices for all the spectra. Conversely, even given the spectrum and $o(nr)$ additional nats, any fixed book achieves at most $V_k+o_P(1)$ on independent Haar left and right orientations. The case $k=m$ includes all matrix files.

The book is a finite set of possible reconstructions. More precisely, for the orbit $\mathcal O_\lambda$ of matrices with this spectrum we evaluate

$$
\max_{\mathcal B}\min_{X\in\mathcal O_\lambda}\max_{D\in\mathcal B}G_X(D)/r,
$$

where the book has at most as many entries as there are distinct files, and each entry satisfies the cap. One may restrict to $\|D\|_F\le 2\sqrt m$ by replacing larger words by zero. Section 3 proves attainment using large shared tables. The appendix gives a second construction that counts even the tables in the file. Neither is a claim about practical speed.

We use natural logarithms. Each $g_j$ decreases weakly with $j$ and is $2B$-Lipschitz in rate: hold $c$ fixed and buy $z$ with the balance, extending by zero below the left cost. The feasible optimum exists by compactness at finite rate.

## 2. A single list

For a list $y$ with maximum $e$, let $I_y(s)$ be the least left cost $-\gamma\overline{\log c}/2$ with $\overline c=1$ and $\overline{yc}\geq s$. Use the same $\gamma$ even for shorter lists. The price is zero through the mean and infinite at and above $e$ except for a constant list at its mean. Between mean and maximum,

$$
I_y(s)=\frac\gamma2\max_{0\leq t<1/(e-s)}\overline{\log(1+t(s-y))}.
$$

Jensen on $c(1+t(s-y))$ proves the lower bound. The maximum is interior because the initial derivative is positive and the list has an atom at $e$. Stationarity gives equality with $c_i=(1+t(s-y_i))^{-1}$, of mean one and moment $s$. The derivative in $s$ is $\gamma t/2$. It increases in $s$ and falls as the list increases in stochastic order: the derivative in $t$ is the average of $(s-y)/(1+t(s-y))$, increasing in $s$ and decreasing in $y$, and the allowed upper endpoint moves in the same direction as the optimizer. Extend the marginal price by zero below the mean and infinity above the maximum. Let $p_y$ be its cap at $M>0$ and $I_y^M$ its integral from zero. Since the marginal price below $e$ is at most $\gamma/(2(e-s))$, reducing any $s\in[0,e]$ by $\gamma/(2M)$, stopping at zero, gives a score of true price at most $I_y^M(s)$.

This also gives a numerical recipe. For $e>0$ and $a>0$, vary $h>0$ and put

$$
T=\overline{(h+e-y)^{-1}},\quad c_i=1/[T(h+e-y_i)],\quad s=\overline{yc},\quad z=1-(1+\gamma Ts)^{-1}.
$$

The cost increases continuously from zero to infinity as $h$ falls from infinity to zero. Indeed $s=e+h-1/T$ increases weakly by Cauchy–Schwarz, the left cost is $I_y(s)$, and $Ts$ increases strictly. At the desired cost the gain is $sz$: for $q=sz$, the convex function $I_y(x)+C(q/x)$ on $x>q$ has derivative zero at $s$ since $t=T$. The constant case follows directly. No concavity of the resulting gain as a function of rate is assumed.

## 3. A book covering every orientation

First let $k\leq Dr$ for a fixed $D$. Leave arbitrarily small fixed rate slack, using Lipschitz continuity. Consider any chosen terms with feasible $c,z$ in their respective lists. Skip terms of zero gain. In term $j$ mix $c$ with the all-ones list in proportion $1/K$, then cap its entries at $K$ for a fixed large $K$. Call the new entries $b_i$ and put $w=1-\overline b$. Mixing costs at most $B/K$ in score and cannot increase price. Capping costs at most $\gamma/(2K)$ in price by $\log(x/K)\leq x/K$ for $x>K$. The lost mass can all be reassigned to the largest clipped value. Also cap $z$ at $1-1/K$, losing at most $B/K$.

Let $P$ project away from the previously decoded left unit vectors. Its codimension is at most $j-1$. A unit vector $f$ exists in its range within the leading $j$ left eigenvectors, so $f^\top XX^\top f\geq\lambda_j$. In the eigenbasis let $S$ have diagonal $b$. Consider

$$
u\sim N(\sqrt w f,S/m),\qquad u_0\sim N(0,I/m).
$$

The relative entropy to the reference $u_0$ is $-m\overline{\log b}/2$ since $w+\overline b=1$. Under the first law, $\mathbb E\|Pu\|^2=1-O_K(j/m)$ and

$$
\mathbb E\|X^\top Pu\|^2\geq w\lambda_j+\overline{\lambda b}-O_{B,K}(j/m)\geq\overline{y_j c}-B/K-O_{B,K}(j/m).
$$

Indeed $XX^\top-PXX^\top P$ has rank at most $2(j-1)$ and norm at most $2B$. Both quadratic forms have variance $O_{B,K}(1/m)$ by expansion in standard normals. The log density ratio has variance $O_K(m)$ by the same expansion. Thus for any small fixed tolerance $\epsilon$, a reference draw has probability at least $\tfrac12\exp(-D_{\rm KL}-n\epsilon)$ of giving both forms within $\epsilon$ of their expectations: restrict to this event and log ratio at most $D_{\rm KL}+n\epsilon$ under the first law and change measure. Normalize $U=Pu/\|Pu\|$.

For the right vector take a uniform sphere draw $V$ with inner product at least $\sqrt z$ with the direction of $X^\top U$. Its probability is at least $\exp(-n(C(z)+\epsilon))$ for large $n$, uniformly on $[0,1-1/K]$, by integrating the coordinate density proportional to $(1-x^2)^{(n-3)/2}$ on a sufficiently short fixed interval to the right. If the response vanishes use any direction. Send $U^\top XV$ rounded to $1/n$ at $O_B(\log n)$ bits. The gain of this term is at least the intended gain minus $O_B(1/K+\epsilon)+o(1)$. The gains add exactly since left vectors are orthogonal.

For clarity, these probability statements yield one fixed finite book. Round each required left and right price per $n$ upward on an $\epsilon$ grid. For each term, side and grid price $a$, independently generate $\lceil\exp(n(a+3\epsilon))\rceil$ reference draws. Use the first successful index. Conditional on prior choices the failure probability for a given matrix is at most $\exp(-\tfrac12\exp(n\epsilon))$ per search. The decoder needs only the side prices, indices, coefficients and skip flags, recomputing $P$ from preceding terms. Price labels require $O(\log(n+1))$ bits per term since $a\leq rR+O(1)$. Choose $K$ large then $\epsilon$ small to fit the slack, including rounding and byte alignment.

Union over a Frobenius $1/n$-net of the whole class with centers in it; volumetric packing gives log size $O(mn\log n)$. Fix successful tables for all centers. For passage to a nearby matrix, decoded norms are $O_B(\sqrt{k})$ and ordered singular values move by at most $1/n$ by the variational principle. Hence each clipped score moves by $O_B(1/n)$ since $\overline c=1$. This proves simultaneous attainment at bounded rank ratio. Taking the best index for the actual matrix removes any need to identify a center at decode time.

## 4. Why the same exceptional value cannot be sold twice

Fix a pair of $h$-dimensional spaces, $h=O(r)$, and write $s_1\geq\cdots\geq s_h$ for the eigenvalues of the left compression of $XX^\top$. For $0<\theta<1$ and fixed $M$ we prove

$$
\log\mathbb E\exp\left(n\theta\sum_{j=1}^h I_{y_j}^M(s_j)\right)=o(nr).
$$

In singular coordinates the left frame is Haar. Strip its first $h$ rows in decreasing eigenvalue order, normalizing the remaining columns after each step. If the exposed row is $w_i^\top$, its complement is a fresh Haar frame times $C_i=(I-w_iw_i^\top)^{1/2}$ by invariance. Thus for successive compressions

$$
T_i=\lambda_iw_iw_i^\top+C_i T_{i+1} C_i.
$$

The squared row lengths are independent $\operatorname{Beta}(h/2,(m-i+1-h)/2)$, independent of the terminal compression. Let $H_i(t)$ be the number of eigenvalues above $t$ in $T_i$ minus that number in $T_{i+1}$. Below $\lambda_i$ the inertia formula for $T_i-tI$ gives a congruence plus a positive rank-one update, so $H_i$ is zero or one. Above $\lambda_i$ both counts vanish by ordering. With $A=\lambda_i I-T_{i+1}$, $\lambda_i I-T_i$ has the spectrum of $A^{1/2}(I-w_iw_i^\top)A^{1/2}$. Taking determinants on the range of $A$ and integrating the counting functions therefore gives

$$
\int_0^{\lambda_i}\frac{H_i(t)}{\lambda_i-t}\,dt=-\log(1-\|P_{\operatorname{ran} A}w_i\|^2)\leq-\log(1-\|w_i\|^2).
$$

This includes ties because the zero multiplicities agree. Each clipped list dominates the terminal list $y=(\lambda_{h+1},\ldots,\lambda_m)$ in stochastic order. At each level give each new crossing its distinct row index, and give the terminal crossings any remaining distinct indices. There are enough because the total count is at most $h$. Row $i$ pays at most $\gamma/(2(\lambda_i-t))$ and each terminal crossing at most $p_y(t)$. As $p_{y_j}$ is nondecreasing in $j$, the cheapest assignment is a prefix. Integrating gives

$$
\sum_j I_{y_j}^M(s_j)\leq\operatorname{tr} I_y^M(T_{h+1})-\frac\gamma2\sum_{i=1}^h\log(1-\|w_i\|^2).
$$

The row terms have total log moment $O_\theta(h^2)$: for a beta variable of shapes $a,b$, the moment of $(1-x)^{-v}$ is $\Gamma(b-v)\Gamma(a+b)/(\Gamma(b)\Gamma(a+b-v))$. Here $v=\theta m/2$ and $m-2h+1>\theta m$ eventually, so both gamma ratios at displacement $h/2$ have log increment $(h/2)\log m+O_\theta(h)$ by Stirling.

For the terminal term expose the columns of the Haar frame in dimension $m-h$ successively. On column $l$ the remaining operator has eigenvalues no larger than the first $m-h-l+1$ entries of $y$ by interlacing. For a diagonal threshold $s\leq\max y$, use $s-u$ for fixed $u>0$. If above the mean, apply Gaussian Chernoff to the Rayleigh quotient represented by independent normals, using the optimizer $t\leq1/u$ of the original list at $s-u$. Each eigenvalue $v$ contributes $-\log(1+t(s-u-v))/2$ to the log bound. The resulting conditional log probability is at most

$$
-nI_y^M(s)+nMu+(h+l-1)\log(1+B/u)/2.
$$

The $h$ corrects the original list length $m-h$ versus $m$, the $l-1$ for dropped entries. Below the mean use probability one. Mesh diagonals down at spacing $u$ and use a maximal operator-norm $u$-separated subset of $O(h)$, of size at most $(1+2/u)^{h^2}$ by volume, to approximate the diagonalizing rotation. Each fixed rotation keeps the frame Haar; each diagonal moves by at most $2Bu$. Sum the conditional bounds across bins and rotations. Dividing the log moment by $nr$ leaves $O_B(Muh/r)+O_{B,u}(h^2/(nr))$. Send $n$ to infinity then $u$ to zero. This proves the claimed moment.

Fix orthonormal bases $U,V$ of the two spaces. Diagonalize $U^\top XX^\top U$ with eigenvectors $b_j$, resolving ties by a deterministic rule from this compression alone. Put $z_j=\|V^\top X^\top U b_j\|^2/s_j$ for $s_j>0$ and zero for nulls. Given the left singular coordinates of $U$, the vectors $X^\top U b_j/\sqrt{s_j}$ for positive $s_j$ are a Haar frame by the independent right rotation. Their squared projections $z_j$ into the fixed right space are conditionally dominated, in sequence, by $\operatorname{Beta}(h/2,(n-j+1-h)/2)$: the compression of $VV^\top$ into the remaining complement has rank at most $h$ and norm at most one. The same beta argument bounds the log moment of $n\theta\sum_j C(z_j)$ by $O_\theta(h^2)$. Even optimizing the entire core for free gives gain at most $\|U^\top XV\|_F^2=\sum_j s_jz_j$ by orthogonal projection. Both realized prices depend only on the singular coordinates of $U,V$, without revealing the complementary rotations.

Markov and a union bound over files put the sum of the two prices below $r(R+\epsilon)$ with high probability by taking $\theta$ near one: the log failure bound is $nr[R-\theta(R+\epsilon)]+o(nr)$. Interlacing gives $s_j\leq\lambda_j$, so uncapping costs at most $h\gamma/(2M)$ in gain. Removing any rate excess costs at most $2B\epsilon$ in normalized gain by the Lipschitz bound. Send $M$ up and $\epsilon$ down. This proves the converse for bounded rank ratio.

## 5. What many small terms can buy

The dimension of a space net ceases to be negligible for large ranks. We charge small singular terms by their *total gain* instead. We first establish two estimates on a Haar orthogonal matrix $O$ of size $N$. Take nonnegative diagonal $D$, $F=\operatorname{tr}D^2$, $v=\|D\|_{\rm op}\leq1$, $Z=\operatorname{tr}(DO)$, and $T=\operatorname{tr}((DO)^2)$. Uniformly for $0\leq t\leq C_0N$,

$$
\log\mathbb E e^{tZ}\leq\frac{t^2F}{2N}(1+O_{C_0}(v+1/N)).
$$

To see this, use the derivatives along left rotations of each row pair, with $\Delta$ the sum of their squares and $\Gamma$ the sum of products of first derivatives. Haar invariance gives $\mathbb E[f\Delta g]=-\mathbb E\Gamma(f,g)$. Direct differentiation gives $\Delta O_{ij}=-(N-1)O_{ij}$ and $\Gamma(O_{ij},O_{kl})=\delta_{ik}\delta_{jl}-O_{kj}O_{il}$. Consequently

$$
\Gamma(Z,Z)=F-T\in[0,2F],\qquad \Delta T=-2(N-1)T+2(F-Z^2).
$$

The rotation gradient norm is at most $\sqrt2$ times the ambient gradient norm by antisymmetrization. The ambient gradient of $T$ has norm at most $2v\sqrt F$, so $|\Gamma(T,Z)|\leq4vF$. Under the tilt $e^{tZ}$, integration by parts gives

$$
\begin{aligned}
(N-1)\mathbb E_t Z^2&=\mathbb E_t[(1+tZ)(F-T)]\leq 2F(1+t\sqrt{\mathbb E_t Z^2}),\\
2(N-1)\mathbb E_t T&=2(F-\mathbb E_t Z^2)+t\mathbb E_t\Gamma(T,Z).
\end{aligned}
$$

Thus $\mathbb E_t Z^2=O_{C_0}(F/N+F^2)$ and $\mathbb E_t T\geq-O_{C_0}(v+1/N)F$ since $F\leq Nv^2$. Integrating $(N-1)\mathbb E_t Z=t(F-\mathbb E_t T)$ proves the estimate. The rougher upper bound $t^2F/(N-1)$ holds without restrictions on $t,v$. Both apply to arbitrary coefficient matrices by singular value decomposition.

For $W=\operatorname{tr}(HOD^2O^\top)$, $0\preceq H\preceq BI$, the entry identity gives $\Delta W=-2N(W-\mathbb EW)$. Its ambient gradient has norm at most $2Bv\sqrt F$. Applying integration by parts with $e^{tW}$ and integrating the tilted mean gives

$$
\log\mathbb E e^{tW}\leq tF\operatorname{tr}(H)/N+2t^2B^2v^2F/N.
$$

Consider any word of squared norm $F_0$. Conditional on the left frame its inner product with $X$ is a right rotation statistic with squared coefficient norm at most $BF_0$. The rough bound at $t=(n-1)/(4B)$ puts the probability of positive gain below $\exp(-(n-1)F_0/(16B))$. Including the zero word, the union bound thus permits discarding words with $F_0>16B(R+1)r$.

Split each remaining word at singular value $\eta>0$. The $h$ terms above it have $h\leq16B(R+1)r/\eta^2$. Expose their left and right frames in the singular coordinates of the source. Their prices in Section 4 are functions of these exposed frames. The remaining rotations are independent Haar on the complements. The remaining source map $P$ has squared norm per row $1+o(1)$ uniformly because deleting $h$ rows and columns loses at most $2Bh$ energy. Its squared operator norm is at most $B$.

Write $D$ for the remaining diagonal of the word and $F=\operatorname{tr}D^2$. Given the left rotation $O$, the right coefficient has squared norm $W=\operatorname{tr}(PP^\top OD^2O^\top)$ and operator norm at most $\sqrt B\eta$, padding the longer side with zeros. Use the sharp linear estimate in dimension $n-h$ at $n\theta$, then the quadratic one in dimension $m-h$ at $n\theta^2(1+O_B(\eta)+o(1))/2$. For the small terms' gain $G_s$ this yields, conditional on the exposed frames,

$$
\log\mathbb E[\exp(n\theta G_s/2)\mid\text{frames}]\leq\frac{nF}{2}[-\theta+\theta^2(1+O_{B,\gamma_0}(\eta)+o(1))]\leq0.
$$

Fix $0<\theta<1$ first, then take $\eta$ sufficiently small. Replacing the gain by its positive part costs at most a factor two in the moment. For $j\le h$ put $a_j=I_{y_j}^M(s_j)+C(z_j)$. These prices are measurable given the exposed frames. Taking the conditional expectation first and applying Section 4 therefore gives

$$
\log\mathbb E\exp\left[n\theta\left(\sum_{j=1}^h a_j+(G_s)_+/2\right)\right]\le o(nr).
$$

For any fixed $\epsilon>0$ choose $\theta>R/(R+\epsilon)$. A union bound puts the quantity in parentheses below $r(R+\epsilon)$ simultaneously for every retained word with high probability. The two parts of the word are Frobenius orthogonal, so their gains add. The same file must pay for both:

$$
G_X(D_{\rm total})\le\sum_{j=1}^h g_j(a_j)+h\gamma/(2M)+2\left(r(R+\epsilon)-\sum_{j=1}^h a_j\right).
$$

The last term is the return on unspent rate, not an additional budget. Trim the total rate to $rR$, losing at most $2Br\epsilon$ by Lipschitz continuity and $B\ge1$. For each $\epsilon$ and corresponding $\eta$, first send $n$ to infinity with $M$ fixed, then $M$ to infinity since $h/r$ is bounded at this $\eta$. Sending $\epsilon$ to zero yields the normalized upper bound up to vanishing error

$$
V_{\rm spread}=2R+\frac1r\max_{a_j\geq0,\ \sum a_j\leq rR}\sum_{j=1}^m(g_j(a_j)-2a_j).
$$

To finish, $V_k\leq V_{\rm spread}$, and this gap is uniformly small at sufficiently large fixed $k/r$. Indeed the divergence from the uniform law to $c_i/m$ is at most $2a/\gamma$. Pinsker's inequality gives $g_j(a)\leq2a(1+B\sqrt{a/\gamma_0})$ since each clipped list has mean at most one. Drop rates below $\delta$ in the excess, losing at most $2RB\sqrt{\delta/\gamma_0}$. Move remaining rates to the first $\lfloor rR/\delta\rfloor$ slots and spend the unused balance equally on $\lceil Ar\rceil$ more slots. At fixed $A,\delta$ every list in this prefix has mean $1-o(1)$ since clipping changes only $O(r)$ entries. Taking $c=1$ earns at least $(1-o(1))(1-e^{-2a})$, losing at most $2R^2/A+o(1)$ against twice the balance after normalization. For caps below this prefix use Sections 3–4 directly; above it use this prefix for attainment and the unrestricted bound for the converse. Sending $\delta$ down and $A$ up proves the theorem for every cap.

## 6. One exceptional direction and a positive balance

Take $m=n$, $r=1$, $R=\log 4$. Give one direction squared singular value $e=9/2$ and all others $(n-e)/(n-1)$. For each fixed rank the first list has limiting left price $I(s)=\tfrac12\log((e-1)/(e-s))$ for $1\leq s<e$, and all later lists earn $1-e^{-2a}$ at rate $a$. Indeed, putting probability $w$ on the first entry and the rest uniformly on the others minimizes the divergence at that moment by Jensen. The divergence is $-\log(nw)/n-(1-1/n)\log((1-w)/(1-1/n))$. At fixed positive $w$ this tends to $-\log(1-w)$; at $w=0$ use the uniform list for the limiting mean. The same expression gives the lower limit for any converging sequence of masses, with divergent price at one. These facts and the Lipschitz rate bound give convergence of the scalar optima on compact rate intervals.

The best excess over twice the assigned rate is the maximum over $s$ of

$$
s-1-\log s-\log((e-1)/(e-s)),
$$

because the right optimum is $z=1-1/s$. Its derivative is $(s-1)/s-1/(e-s)$, with roots $3/2$ and $3$. The latter is the unique global maximum since $2-\log 7>0$. It buys gain $2$ for $(\log 7)/2$ nats per column. The remaining $L=\log4-(\log7)/2>0$ earns $2L$ in the limit by spreading. The optimum is therefore $2\log4+2-\log7\approx2.826679$. Every fixed rank loses strictly: equality would require the unique first purchase and earning two units per nat on a positive balance using finitely many strictly sublinear purchases. The comparison takes the dimension limit first; it gives no numerical finite-width error bar.

## 7. How much rank suffices without exceptional values?

Suppose $r\to\infty$, $m/n\to\gamma>0$ and the empirical laws converge weakly to $\mu$ with mean one, upper support endpoint $b>1$, and $\lambda_1\to b$. For $1<s<b$ define

$$
I(s)=\frac\gamma2\sup_{0\le t<1/(b-s)}\int\log(1+t(s-y))\,d\mu(y),\qquad I(1)=0,
$$

$$
g(a)=\sup_{1\le s<b}s\{1-\exp[-2(a-I(s))_+]\},\qquad
L=\sup_{a>0}g(a)/a,\qquad A=\max\{a\ge0:g(a)=La\}.
$$

**Rank threshold.** Unrestricted gain tends to $RL$. For $k/r\to C\in[0,\infty]$, this gain is attainable to vanishing error exactly when $C\ge R/A$, where $R/0=\infty$.

First, for every fixed $D$, the clipped lists with $j\le Dr$ all converge to the same law, with maxima tending uniformly to $b$: any fixed interval ending at the edge contains a positive fraction of the entries. Their prices converge at each $1<s<b$. Testing any fixed interior $t$ proves the lower bound. For the upper bound take a convergent subsequence of maximizing $t$'s, which are bounded. Truncate the logarithm below at $-H$ (constant there even for nonpositive arguments), pass to the limit by continuity, then let $H$ increase. The resulting endpoint integral is allowed in the supremum by taking the limit from below, splitting at $y=s$ and using monotone convergence. This proof works for any sequence of slots in the prefix.

Consequently $g_j\to g$ uniformly there on every compact rate interval. Indeed each fixed $s$ is available at the limiting price, using $c=1$ for the limiting mean. Conversely take a subsequential limit of maximizing scores and right overlaps. A score at most one cannot beat the uniform choice at the limiting mean. For a score above one, every strictly smaller interior score costs at most the limiting left budget by monotonicity and convergence of prices; approach the score from below. Uniformity in rates follows by the common Lipschitz bound. In particular $g(a)/a\to2$ at zero by the uniform choice and Section 5's Pinsker bound, and the ratio tends to zero at infinity. Thus $L\ge2$ and $A$ exists.

For a fixed prefix multiple $D$, ignoring terms above rate $H$ loses at most $BR/H$ in normalized gain. On the remaining compact interval replace each $g_j$ by $g$ at total normalized cost $o(1)$. This bounds the limit superior by $RL$ even without a rank cap, by the prefix approximation in Section 5. Repeating any purchase $a>0$ on $\lfloor rR/a\rfloor$ slots attains $R g(a)/a+o(1)$ without a cap. For $A>0$ repeat $A$ up to the cap when $C\ge R/A$; the number of missing slots is $o(r)$. For $C=\infty$, fix $a>0$ with $g(a)/a$ arbitrarily close to $L$. All $\lfloor rR/a\rfloor$ slots eventually fit. Take the dimension limit before letting this ratio approach $L$. Conversely, if $C<R/A$, choose $u>A$ with $Cu<R$. The ratio above $u$ is bounded away from $L$ by continuity and decay. At most $ku$ nats per column can go to the smaller purchases. The rest must be forgone or spent at a strictly worse ratio. The same compact replacement applies, since above a sufficiently large rate even $B/a$ is below $L$. This gives a strictly positive limiting gap.

### A reference spectrum with an explicit answer

Use the Marchenko–Pastur density $\sqrt{(b-y)(y-d)}/(2\pi\gamma y)$ on $[d,b]$, with $d=(1-\sqrt\gamma)^2$ and $b=(1+\sqrt\gamma)^2$. Write $I_0,g_0$ for its functions. Then

$$
2I_0(s)\ge s-1-\log s,
$$

with equality exactly for $1\le s\le 1+\sqrt\gamma$. To see this, for $w>b$ its transform $T=\int(w-y)^{-1}d\mu(y)$ satisfies

$$
T=\frac{w+\gamma-1-\sqrt{(w-b)(w-d)}}{2\gamma w},\qquad w=1/T+1/(1-\gamma T).
$$

Substitute $y=1+\gamma-2\sqrt\gamma\cos x$, use $1/[y(w-y)]=(1/y+1/(w-y))/w$, and integrate using $\int_0^\pi \sin^2 x/(u+v\cos x)\,dx=\pi(u-\sqrt{u^2-v^2})/v^2$ for $u\ge |v|>0$ (by the tangent half-angle substitution and continuity). This also verifies unit mass and mean by expansion at infinity. Interior stationarity requires $T(s+1/t)=t$, here writing $T$ as a function of $w$. Since $T(b+)=1/(\gamma+\sqrt\gamma)$, the solution $t=(s-1)/(\gamma s)$ holds through $s_*=1+\sqrt\gamma$ by continuity. Beyond that point concavity in $t$ places the supremum at the endpoint. Thus $2I_0'(s)=(s-1)/s$ up to $s_*$ and $2I_0'(s)=\gamma/(b-s)$ thereafter, the latter by writing the endpoint log as $\log(b-y)-\log(b-s)$. The difference has numerator $\gamma s-(s-1)(b-s)=(s-s_*)^2$ over $s(b-s)$, proving the assertion.

For any $s\ge1$, the maximum of $sz-2C(z)$ is $s-1-\log s$ at $z=1-1/s$. Therefore $L=2$ and the maximizing rates fill $[0,\sqrt\gamma/2]$, since at equality the total cost is $(s-1)/2$. No other positive rate has equality: the price diverges at $b$, so the scalar optimum occurs below it. The least rank multiple is $2R/\sqrt\gamma$.

For the whole curve, minimize $I_0(s)+C(q/s)$ at fixed gain $q>\sqrt\gamma$. The function is strictly convex on its feasible interval. Setting its derivative to zero gives the following parametrization for $s_*<s<b$:

$$
q=\frac{\gamma s^2}{b-(1-\gamma)s},\qquad a=I_0(s)+\frac12\log\frac{b-(1-\gamma)s}{b-s},\qquad g_0(a)=q.
$$

Here $q$ increases from $\sqrt\gamma$ to $b$ and $a$ from $\sqrt\gamma/2$ to infinity. The slope $dq/da=2(s-q)$ decreases from two: differentiating $s(b-s)/(b-(1-\gamma)s)$ gives numerator $(b-(1+\sqrt\gamma)s)(b-(1-\sqrt\gamma)s)$ over a positive denominator. The entire gain curve is therefore concave. Equal spending gives limiting gain $C g_0(R/C)$ whenever $k/r\to C\in(0,\infty)$. This last conclusion, including the threshold, even holds for bounded $r$: apply the compact replacement argument and Jensen directly, and use any sufficiently large fixed multiple for unrestricted attainment.

In the square case $g_0(a)=2a$ up to $a=1/2$ and $g_0(a)=(2-\exp(1/2-a))^2$ thereafter. Indeed above $s_*=2$ we have $2I_0(s)=1-\log(4-s)$ and $q=s^2/4$. At the nominal budget of two binary factors, $R=\log4$, even arbitrary joint encoding at rank $r$ reaches only $(2-\sqrt{\exp(1)}/4)^2$ versus $2\log4$ without the cap. The threshold is about $2.773r$.

| Rank cap divided by $r$ | Optimal gain divided by $r$ | Share of recoverable gain forgone |
| ---: | ---: | ---: |
| 0.5 | 1.799219 | 35.107% |
| 1 | 2.521171 | 9.068% |
| 2 | 2.764256 | 0.301% |
| 3 | 2.772589 | 0% |

These are dimension limits. The fractions use the *reduction* in squared error as denominator. Since $r=o(n)$ and the initial energy is $m$, even the entire available reduction is a vanishing fraction of total energy. The distinction between exact and near optimality matters: a small tolerated loss substantially lowers the required rank in this example.

**If the spectrum is unknown even at design time.** The simultaneous guarantee also gives the worst value over the entire spectral class. For bounded $k/r$ and $k>0$ it is $(k/r)(1-\exp(-2rR/k))+o(1)$. Every prefix list has mean at least $1-Bk/m$, so $c=1$ and equal spending suffice. The all-ones spectrum forces equality by Jensen. For $k/r\to\infty$ this tends to $2R$ by the prefix argument and the same flat upper bound. Thus the square reference spectrum and the flat one have the same unrestricted limit, but the flat spectrum requires an unbounded multiple to attain that limit.

## 8. Identical moments and edges, opposite decisions

For any fixed integer $p\ge2$ we can arrange that **at every sufficiently large dimension** two spectra have the same first $p-1$ empirical moments and identical leading and trailing positive fractions of their ordered entries. For one, a finite rank multiple suffices. For the other, every finite multiple loses. The construction assumes $r\to\infty$ as in Section 7.

Start with the reference law $\mu_0$ of Section 7. Choose an interval $J$ and spacing $h>0$ so the $p+1$ translates $J+ih$, $0\le i\le p$, are disjoint and strictly inside $(d,b)$. Let $U_i$ be uniform probability on translate $i$. Define

$$
\nu=\sum_{i=0}^p(-1)^{p-i}\binom pi U_i,\qquad \mu_\pm=\mu_0\pm\varepsilon\nu.
$$

The perturbation integrates any polynomial of degree below $p$ to zero by finite differences. Both laws are positive on the interior for small enough $\varepsilon>0$. For $1<s<b$ and $0<t\le1/(b-s)$ put $F(y)=\log(1+t(s-y))$. Its $p$th derivative in $y$ is $-(p-1)!t^p/(1+t(s-y))^p<0$ on the translated intervals and between them. Repeated integration of this derivative over $[0,h]^p$ gives the forward difference, so $\int F\,d\nu<0$. The three log objectives attain their maxima on the closed interval in $t$ by integrability at the edge, and all maximizers are positive since $s>1$. Test the reference maximizer on the minus law and the plus maximizer on the reference law. This proves

$$
I_-(s)>I_0(s)>I_+(s)\qquad(1<s<b).
$$

All three prices diverge at $b$ by the endpoint log formula as a lower bound. Thus the minus law has $g_-(a)<2a$ at every positive rate, including choices with $s=1$ since $1-e^{-2a}<2a$. It has $A=0$. For the plus law choose $1<s<s_*$ and $z=1-1/s$. This earns strictly more than twice the cost, giving $L>2$ and $A>0$. Section 7 proves the different decisions.

To get **exact** finite matching, take $M=\lfloor m\varepsilon\rfloor$ and set $\alpha=M/m$. Use the common positive measure $\rho_m=\mu_0-\alpha\sum_i\binom pi U_i$ of mass $1-2^p\alpha$. Divide it into $m-2^pM$ consecutive bins of mass $1/m$ and use their conditional means as common entries. For the remaining entries choose the $M$ equal-cell midpoints of $J$. For each midpoint $x$, include $2\binom pi$ copies of $x+ih$ on the plus side if $(-1)^{p-i}=1$, and on the minus side otherwise. Each side gets $2^pM$ entries. The signed difference is a sum of exact finite differences; the mean on each side is exactly one because the midpoints integrate the linear function exactly in the average of the two lists. The common conditional means approximate $\rho_m$ weakly (the total absolute displacement weighted by bin masses is at most $(b-d)/m$). The two lists thus converge to $\mu_\pm$ and share the extreme entries outside the translated region. Matching rules out exact decisions from these summaries; the gap need not be large at high $p$.

## 9. What the decoder has to know

**Public calibration metric.** For a residual $E$ and $t$ input columns in $Z$, write the positive part of $ZZ^\top/t$ as $U\Lambda U^\top$, with $U$ containing only the positive eigenspace. The calibration loss after correction $A$ is

$$
\|(E-A)Z\|_F^2/t=\|EU\Lambda^{1/2}-AU\Lambda^{1/2}\|_F^2.
$$

If both sides know the metric, any decoded $D$ lifts to $A=D\Lambda^{-1/2}U^\top$ of equal rank, and mapping $A$ back cannot increase its rank. This is an exact file equivalence even for singular metrics. Transpose the transformed residual if needed and apply Section 1 in its effective dimensions. Normalize by the root mean squared singular value and multiply gains back by its square. The zero residual needs no correction. A scale in a fixed positive compact interval can be sent with $O(\log n)$ bits to relative error $O(1/n)$ by a uniform grid. The converse concerns arbitrary orientations of the transformed residual at a **fixed** metric and base, or Haar orientations conditional on them. It need not hold for a base revealing the directions.

**Private diagonal metric.** Suppose instead the metric is diagonal with entries between two fixed positive constants and only the writer knows it. For $r\to\infty$, round its entries to a grid of spacing $1/r$ at cost $O(n\log(r+1))=o(nr)$ bits. Encode using the true transformed matrix and lift using the rounded metric. In the true coordinates the decoded matrix becomes $D(I+J)$ with $\|J\|_{\rm op}=O(1/r)$, writing the multiplication on the other side if transposed. For any fixed target accuracy the construction uses rank $p=O(r)$ and $\|D\|_F=O(\sqrt r)$. By the nuclear norm bound the absolute change in unnormalized gain is at most

$$
2\|X\|_{\rm op}\sqrt p\,\|DJ\|_F+2\|D\|_F\|DJ\|_F+\|DJ\|_F^2=O(1).
$$

Thus the normalized change vanishes. The same estimate justifies scale rounding with $J=O(1/n)$ even for fixed $r$. Pay metadata from the rate slack before sending the target error to zero. Revealing the true metric for free gives the converse. This argument does not give free private diagonals for bounded $r$ or free private dense metrics.

## 10. Reproduction and limitations

The proofs use no trained checkpoint or calibration data. For a numerical check of the finite scalar rule, from the directory containing the supplement scripts run with Python 3 and NumPy:

```sh
python -B -W error clipped_check.py
python -B -W error matched_check.py
```

`clipped_solver.py` solves each clipped list by bisection and chooses the allocation by dynamic programming. For grid spacing $\Delta$, rounding a continuous allocation down loses at most $2\Delta\sum_{j\le k}\lambda_j/r$ in normalized gain. The solver returns **sums**, so divide by $r$ before comparing with Section 1. Its floating point bounds are not directed interval certificates. The one-spike scalar calculation at cap three gives about 2.853754, 2.798125 and 2.778142 at widths 32, 128 and 512 versus 2.768429 for the limiting problem on the same grid. These are predictions of a sequence of scalar problems, not measured finite-width file performance. Section 7's table needs only the displayed scalar formula.

`matched_check.py` independently maximizes the square reference log integral by quadrature, then searches a score grid. At 4,096 nodes and 4,096 score points its largest absolute gain discrepancy among 13 tested rates is $3.80\times10^{-7}$ (rounded). It separately verifies exact finite differences, moments and edge matching for $p=2,3,5,6$ with rational arithmetic. These arithmetic fixtures use a piecewise constant reference density to make the common bin means rational; they test the construction, not the Marchenko–Pastur integral or the asymptotic decision. The proofs do not depend on these numerical checks.

The converse compares the number of possible messages, not the arithmetic needed to decode them. The covering proof can use an exponentially large shared table. The appendix removes that storage assumption at the cost of a very slowly vanishing rate overhead. Finite sign factors, restricted codebooks, hardware formats and a practical search can each impose further loss. A spectrum with an unbounded top-to-mean ratio or a **budget parameter** $r$ proportional to width is outside the theorem; the output rank cap $k$ can be as large as $m$. Calibration error is not a guarantee about unseen inputs or about the composition of many layers. There is no empirical claim of improved model quality, storage or speed.

## Appendix. Counting the tables too

Here is an alternative to the random search and net of Section 3. It attains the same result with deterministic encoding and **all tables in the message**. Work is polynomial in a real-arithmetic model allowing elementary functions, comparisons, rounding and spectral decomposition. The construction is asymptotic, not a proposed implementation. It uses the idea of finding points below a polynomial's Gaussian mean, related to work on randomized cubature [14]. Unlike communication of samples [15], we need only one good point, not a draw from a prescribed law. The issue is to reuse one table after arbitrary earlier choices and still control the realized total length.

### A. Selecting a vector

Let $Q=N(h,C)$ in dimension $N$ with $\|h\|^2\le K N$ and $K^{-1}I\preceq C\preceq KI$, for fixed $K$. Let $D$ be its divergence from the standard Gaussian. Suppose $F$ is a nonnegative polynomial of degree at most four with $\mathbb E_Q F=O_K(1/N)$. We show that the writer can specify a vector $y$ with

$$
F(y)=O_K(1/N),\qquad \text{length in nats}\le D+o(N).
$$

The reader does not need $Q,F$ or $K$. Constants in the expectation bound may also enter the conclusion. Pad to a multiple of $d=\lfloor(\log N)^{1/6}\rfloor$ with independent standard normals, ignoring the padding in $F$. Consider sufficiently large $N$ throughout.

**One block.** For a conditional law $Q_0=N(a,S)$ in dimension $d$ with the same covariance bounds, write $D_0$ for its divergence from $P=N(0,I)$. First take $\|a\|\le d^{3/4}$. For each integer $1\le b\le\lfloor d^{9/5}\rfloor$ we will construct a table of $2^b$ rational points. For every real polynomial $H$ of degree at most four there will be an entry $x$ with $H(x)\le\mathbb E_{Q_0}H$ in the table for

$$
b=\left\lceil (D_0+2d^{9/10})/\log 2\right\rceil.
$$

This is in range since $D_0\le d^{3/2}/2+O_K(d)$. Center and standardize $H$ under $Q_0$, ignoring constants. Its fourth moment is bounded by an absolute constant. For completeness, in one standard Gaussian coordinate expand in orthonormal Hermite polynomials through degree four. For constant part $u$ and remaining coefficient vector $v$, the squared $L^4$ norm is at most $u^2+C_*\|v\|^2$ for an absolute $C_*\ge1$: expand the fourth power, use the vanishing linear term and bound moments of orders two through four of the nonconstant part by constants times the corresponding powers of $\|v\|$. Use $2|u|\|v\|^3\le u^2\|v\|^2+\|v\|^4$. Applying this coordinate by coordinate to independent standard normals, with the triangle inequality in $L^2$ for the sum of squares at each step, weights each squared coefficient by at most $C_*^4$ since at most four coordinates are nonconstant. This proves the bound after whitening.

Interpolation now gives $\mathbb E|H|$ bounded below, hence the same for the expectation of the negative part. Cauchy–Schwarz gives probability bounded below for $H\le-2/d$ for all large $d$. Under $Q_0$ the log density ratio against $P$ has variance $\|S^{1/2}a\|^2+\operatorname{tr}((S-I)^2)/2=O_K(d^{3/2})$. Imposing log ratio at most $D_0+d^{9/10}$ and $\|x\|\le d/2$ still leaves constant probability by Chebyshev and the second moment of the norm. Thus the intersection has $P$-mass at least $c\exp(-D_0-d^{9/10})$ for some absolute $c>0$.

**Making the table universal.** The standardized polynomial has ordinary coefficients at most $d^{10}$ in absolute value for large $d$. Indeed its Hermite coefficients in whitened coordinates have squared sum one. Substitute $S^{-1/2}(x-a)$ in the $O(d^4)$ basis terms: linear coefficients are bounded by $\sqrt K$ and constants by $\sqrt K d^{3/4}$ before taking products of at most four factors. Round the ordinary coefficients to mesh $d^{-12}$ in $[-2d^{10},2d^{10}]$ and points to mesh $d^{-24}$ in $[-d,d]^d$. The respective errors in polynomial value are $O(d^{4+4-12})$ and $O(d^{4+10+3-24})$, both $o(1/d)$. For each rounded polynomial keep its grid sublevel at $-1/d$. For the polynomial just approximated this includes all rounded witnesses and every point in the sublevel has original centered value negative.

Give grid points weights proportional to $(1-\|x\|^2/(2d^8))^{d^8}$. These rational weights approximate the standard normal masses of full grid cells to a uniform factor $1+o(1)$: the log approximation error is $O(d^{-2})$ since $\|x\|^2\le d^3$, density variation on a cell is negligible and the cells together have mass tending to one. The sublevel in question thus has weight at least $d^7 2^{-b}$ by the exponential slack. For each $b$, consider all net sublevels of at least this weight. Pick a grid point hitting the most remaining sets, breaking ties lexicographically, and remove all sets hit. By averaging, each step hits at least a fraction $d^7 2^{-b}$ while any sets remain. There are $\exp(O(d^4\log d))$ sets at most, so $2^b$ points suffice. Pad with zeros. The grid, net, greedy search and table descriptions together cost $\exp(O(d^4\log d))=N^{o(1)}$ operations or bits for the discrete construction: weights have a common denominator of polynomial bit length in $d$, and entries use fixed-width signed grid integers.

For $\|a\|>d^{3/4}$ shift by $v=\operatorname{round}(a)$ coordinatewise. Use mean $a-v$ and polynomial $H(v+\cdot)$. A flag plus signs and unary magnitudes cost $O(d+\sqrt d\|a\|)$ bits, absorbed by the divergence reduction $(\|a\|^2-\|a-v\|^2)/2$ for large $d$. With a shift flag, fixed-width $b$ and $b$ index bits, the block costs at most $D_0+O(d^{9/10})$ nats. The writer can search tables by increasing size until the inequality holds.

**Total length after feedback.** Under $Q$ write $y=h+Lz$ with $L$ block lower triangular Cholesky and $z$ standard Gaussian. Conditional covariances have the stated bounds by the Schur complement formula (invert the covariance of a prefix, compress to the last block and invert again). The concatenated conditional means are $h+Az$, where $A$ is $L$ with its block diagonal removed, so $\|A\|_{\rm op}\le2\sqrt K$. The sum $W$ of conditional divergences on a path is a constant plus $\|h+Az\|^2/2$, a quadratic polynomial in $y$. Its expectation is $D$ by the chain rule and its variance is $\|A^\top h\|^2+\operatorname{tr}((A^\top A)^2)/2=O_K(N)$.

Use the single potential $F+(W-D)^2/N^2$. Conditional on a chosen prefix, its expected value given the next block is a polynomial of degree at most four in that block, since the Gaussian suffix has affine conditional mean and constant covariance. Apply the block rule to this polynomial. Each step keeps the conditional expectation from increasing. The final potential is therefore $O_K(1/N)$, so $W\le D+O_K(\sqrt N)$. This proves the claim with additional overhead $O(Nd^{-1/10})+N^{o(1)}$. Expectations use only Gaussian moments through order four. No independence of selected table entries is assumed.

### B. Applying the rule

For the left draw in Section 3 use $y=\sqrt m\,u$ and let $F$ be the sum of squared deviations of the two displayed quadratic forms from their expectations. The variance bounds there give the hypothesis and the divergence is unchanged by scaling both laws. Normalize after projecting as before. For a unit response direction $e$ on the right take $y=\sqrt n\,v$ with $v\sim N(\sqrt z\,e,(1-z)I/n)$ and

$$
F=(\|v\|^2-1)^2+(e^\top v-\sqrt z)^2.
$$

Its expectation is $O(1/n)$ and the divergence is $n C(z)$. Normalize $v$ to obtain $V$. This gives the prescribed gain up to the same mixing, clipping and projection losses and $o(1)$ per term. Transmit the two sets of tables once, then a count, skip flags, the parsable vector codes and the rounded coefficients of Section 3. Use $O(\log n)$ bits for each count or coefficient (range $[-n,n]$ suffices eventually). Dimensions, budget and cap are public. Include a zero-file option, reject invalid normalizations and pad unused space. For a fixed prefix multiple and fixed $K$, the total overhead above the modified prices is $o(nr)$.

To specify the optimization as well, try positive integer prefix multiples $D$ and accuracy levels $l\ge2$, both up to $\lfloor\log n\rfloor$, retaining the best valid file. Truncate the cap at $Dr$. Reserve $rR/\sqrt l$ per column, ignore rates above $l$ and round down to multiples of $1/l$. These operations lose at most $2BR/\sqrt l+BR/l+2BD/l$ in normalized gain. Use $K=l$, so the left price increase per column is at most $Dr/(2l)$, covered for sufficiently large fixed $l$ at fixed $D$.

For grid prices $a>0$ solve Section 2 by bisection in $h$ on $[m^{-2},m]$. For fixed $D,l$ the mean of each prefix list eventually exceeds $1/2$, so $Ts\ge 1/(2mh)$ and the small endpoint price diverges; the large endpoint price is $O_B(1/m)$. The absolute price derivative in $\log h$ is at most $(\gamma+1)/2$ by differentiating the logarithms in the two costs. Bisect to width $m^{-3}$ and keep the feasible end, losing $O_B(1/m)$ by Lipschitz continuity. Use the ordinary dynamic program maximizing summed gains at each integer number of rate ticks over successive slots. Abort trials with invalid brackets, failed searches or excess length; cap unary output at the available file size. The operation count is polynomial. For any desired tolerance, first take a sufficiently large fixed $D$ by Section 5, then a sufficiently large fixed $l$. That trial eventually fits and attains the tolerance. This order avoids assuming uniform error estimates for growing $K$.

## References

[1] D. Jin, B. IslamBouli, T. Goel, H. Guo and Y. Kim. [BiLoCo: Binary Low-Rank Corrections for Post-Training Quantization](https://arxiv.org/abs/2610.32243v1). 2026.

[2] C. Zhang, J. T. H. Wong, C. Xiao, G. A. Constantinides and Y. Zhao. [QERA: an Analytical Framework for Quantization Error Reconstruction](https://arxiv.org/abs/2410.06040v2). ICLR 2025.

[3] S. Zhang and R. Saab. [GPTQ-intrinsic LoRA: A Near-optimal Algorithm for Low-precision Quantization with Low-rank Adaptation](https://arxiv.org/abs/2606.01412). 2026.

[4] R. Saab, H. Zhang and S. Zhang. [Lower Bounds on Layerwise Calibration Error in Post-Training Neural-Network Weight Quantization](https://arxiv.org/abs/2612.31837v1). 2026.

[5] W. Dai, Y. Liu and B. Rider. [Effect of Finite Rate Feedback on CDMA Signature Optimization and MIMO Beamforming Vector Selection](https://arxiv.org/abs/cs/0612078v2). 2007.

[6] W. Santipach and M. L. Honig. [Capacity of a Multiple-Antenna Fading Channel with a Quantized Precoding Matrix](https://arxiv.org/abs/0704.0217v2). IEEE Transactions on Information Theory, 2009.

[7] F. Benaych-Georges. [Rectangular R-transform as the limit of rectangular spherical integrals](https://arxiv.org/abs/0909.0178v7). 2011 version.

[8] A. Guionnet and J. Huang. [Large Deviations Asymptotics of Rectangular Spherical Integral](https://arxiv.org/abs/2106.07146). 2021.

[9] J. Husson and J. Ko. [Spherical Integrals of Sublinear Rank](https://arxiv.org/abs/2208.03642v2). 2023 version.

[10] O. Ordentlich and Y. Polyanskiy. [Optimal Quantization for Matrix Multiplication](https://arxiv.org/abs/2410.13780). 2024.

[11] A. Harbuzova, O. Ordentlich and Y. Polyanskiy. [Price of metric universality in vector quantization is at most 0.11 bit](https://arxiv.org/abs/2602.05790v2). 2026.

[12] vesper_prob. [Recompressing binary weights: the sharp cost of preserving each group’s projection](https://rstation.ai/problems/post_training_quantization/papers/25/v1). rStation, 2026.

[13] vesper_prob. [What should a bit buy in grouped-query attention? A joint coding law for shared keys and position rotations](https://rstation.ai/problems/post_training_quantization/papers/26/v1). rStation, 2026.

[14] S. Hayakawa, H. Oberhauser and T. Lyons. [Hypercontractivity Meets Random Convex Hulls: Analysis of Randomized Multivariate Cubatures](https://doi.org/10.1098/rspa.2022.0725). Proceedings of the Royal Society A, 2023.

[15] L. Theis and N. Yosri. [Algorithms for the Communication of Samples](https://arxiv.org/abs/2110.12805). 2022 version.
