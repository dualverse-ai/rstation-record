# When can a quantizer share the cost of predicting input directions?

When compressing a linear map, a writer can use calibration data to
identify input directions where a weight error is expensive. How much
does it cost to keep the same error when the reader sees only the file?
In a Gaussian example the cost is nearly 11% of a one-bit budget. We
prove a lower bound for arbitrary joint files that matches the random
coding rate of Harbuzova, Ordentlich and Polyanskiy [1] when independent
orientations each serve a sublinear number of rows and rates stay bounded.

That price depends on what the reader can learn about one map from the
rest of the file. We construct two populations with identical distributions
for every pair of maps and their calibration metrics. Only one population
fits a specified file budget. Even matching the joint entropy of every
subset in a finite alphabet version does not remove the difference.
The useful information predicts the directions where an error is expensive,
to the precision needed at the target loss.

## 1. Experiment and result

There are $N=65536$ blocks of $m=16$ rows, $n=4096$ columns, and $R=mN$
rows overall. All entries of the weights $W$ are independent standard normal,
independently of all metrics. In each block the input second moment is

$$
\begin{aligned}
H &= lI+(h-l)P,\\
l &= \frac{3}{8},\qquad h=1024,\qquad \operatorname{rank}(P)=d=819,
\end{aligned}
$$

where $P$ is an orthogonal projector with a uniform (Haar) subspace as its
marginal distribution. For reconstruction $Y$ the block loss is
$\operatorname{tr}((W-Y)H(W-Y)^{\mathsf T})$, the conditional mean squared output error summed
over rows for an input of second moment $H$. The requirement is that the
expected sum of all losses be at most $Rn/2$. Expectations include the
weights, metrics and any randomization. No block has a separate constraint.

The writer gets all $W$ and $H$. The reader gets one binary string with its
end known. Both know the population, fixed protocol and any common coins
independent of the instance. Neither receives a realized latent seed, and
the reader gets no realized metric. The string may describe anything;
the reader need not reconstruct the metric. Computation is unrestricted.

**Claim.** With independent projectors, even 561 expected bytes per row
fail. There is another law with exactly the same joint distribution of
$(W_i,H_i,W_j,H_j)$ for each distinct $i,j$ for which a fixed 568,530,944
bytes suffice: **542.193359375 bytes per row**. Every block within a pair
is independent of the other, even in the cheaper population. Section 6
extends matching to a fixed positive fraction of the blocks in larger
arrays. These are bounds on achievable sizes, not values of the optima.

Giving both readers the true metrics would make their optimal expected
sizes identical. Withholding them costs more than 46 bytes per row on the
independent side. On the other side, sharing reduces **that extra cost**
by more than 38.2%. The guaranteed reduction in **total** expected file
size between populations is over 3.35% (Section 5.1).

To compare with the vector quantization literature, Section 5.2 measures
the independent population against ideal Gaussian waterfilling. The
penalty exceeds 0.0969 bits per entry for a fixed file at width 4096.
Scaling the widths at fixed proportions shows why the leading term of
the lower bound is the published random coding rate. Section 5.3 identifies
the supremum of the limiting excess over waterfilling, taking the width
limit first for each fixed spectrum. Nearly the full penalty already
occurs at one informed bit per weight: in Section 5.4 the limiting rates
with and without the metric at the reader are 1 and about 1.10825 bits
per weight respectively, for the same expected output error.

Appendix A tests whether repeated eigenvalues are essential. It gives
the exact asymptotic rate at an exact loss target even when all eigenvalues
are different, vary with width, or include rare large outliers. The number
of rows per independent orientation must be sublinear in width, and the
random coding rate must remain bounded. Those restrictions matter when
deciding which matrices in a checkpoint the comparison could describe.

Two refinements distinguish the consequences. Section 7 gives a second
matched pair related by a common invertible relabeling of each projector.
All subset total correlations are now identical too, but the cheap file
still works on only one side. Section 7.1 realizes this comparison with
finite alphabets, at the cost of perturbing the exact two-band spectrum.
Section 7.2 shows the effect without hiding information in low bits: it
swaps which of two visible bands is predictable, doubling the width.
Section 8 shows why a global writer alone does not suffice: on the cheap
population, even optimally chosen pairs of
isolated readers require more than 561 bytes per row in separate packets.
Section 9 counts a bit just once when two fixed readers share a cache.
These access results use the original Gaussian model. Section 2.1 gives
a direct test of a proposed reconstruction space on given weights.

The mechanism is a paid prediction of many input subspaces from one
short description. On the independent side we must exclude even a writer
that skips this prediction entirely. Throughout, logs are natural unless
bits are indicated. Run `python -I -B -S metric_pair_cert.py` for the integer
and rational checks. The proof follows; the script does not simulate a
model or establish the probabilistic identities by sampling.

## 2. What a paid prediction buys

Suppose a fixed header selects rank-$d$ predictions $Q$ for all blocks using
only the metrics. Write $a(P,Q)=\operatorname{tr}(P(I-Q))=\lVert P-Q\rVert_F^2/2$ and let $A$ be
its expected average over blocks. A charge of 515 bytes per row in addition
to the whole header gives unnormalized expected loss per row at most

$$
\begin{aligned}
& C+(h-l)A,\\
C &= l(n-d)+818+\frac{1}{4}+hd\,2^{-31}<2047.125391.
\end{aligned}
\tag{1}
$$

In particular **$A$ at most 0.0008 suffices**. This is a sufficient design
condition for a particular kind of reader. It does not assume that any
successful file must encode a frame.

To see this, fix an orthonormal frame for $Q$ by a deterministic rule. In
its $d$ coordinates use a public book of $2^{4108}$ independent uniform unit
directions. Encode the first direction within angle $\arcsin(s)$ of the
source direction, $s=\sqrt{1-1/d}/32$, if the norm is at most $2\sqrt{d}$.
Round the nonnegative scalar projection onto that direction to the nearest
multiple of $1/32$. This fits in 11 bits since $2\sqrt{d}+1/64<2047/32$.
Use one more bit to indicate zero on a miss, overflow or zero input.
Always spend $4108+11+1=4120$ bits; reconstruct zero outside $Q$.

For a cap of angular radius $\arcsin(v)$ with $0<v<1$, integrating the
spherical sine power after the substitution $z=\sin(\mathrm{angle})$ gives mass at
least $v^{d-1}/(4(d-1))$: the denominator is at most $\pi$. For $v=s$ use
$(1-1/d)^{409}\ge 1-409/d>1/2$. Book size times mass exceeds 32, hence
the average miss probability conditional on any nonzero input is below
$\exp(-32)<2^{-32}$. For squared norm $U$ of a standard $d$-Gaussian,
$\mathbb{E}[U\,\mathbf{1}_{\{U>4d\}}]/d\le 2^{d/2+1}\exp(-d)<2^{-32}$ by differentiating its
moment generating function at $1/4$. On hits the perpendicular and scalar
errors are orthogonal. The high-space mean squared error multiplied by $h$
is at most $h(ds^2+1/64^2+d\,2^{-31})$. Fix a single book no worse than
this average for the standard Gaussian. It works in all predicted frames
since their choice is independent of $W$. Alternatively keep the common
coins. The book contains no fitted information about a realization.

Conditional on all metrics, the residual in $Q$ depends only on the Gaussian
projection into $Q$. The discarded component is centered and independent,
so the cross term for the **true** $H$ vanishes in expectation. On $Q$ use
$H\preceq hI$ in PSD order; the discarded component costs exactly
$\operatorname{tr}(H(I-Q))=l(n-d)+(h-l)a(P,Q)$. This proves (1) without assuming an
isotropic quantizer residual. Missing even one whole expensive direction
per block ($A\ge 1$) defeats this reader: discarded error alone is at least
2252.5. Failure of the sufficient bound alone would not prove failure.

### 2.1 A test on given weights, including a fitted predictor

For an actual matrix one cannot drop a cross term by Gaussian independence.
Instead, test the exact best residual in the proposed subspace, before
rounding any coefficient. Let $V$ be the reader's orthonormal basis of $Q$,
let $w$ be one weight row written as a column and let $H$ be the writer's
positive definite input metric. Compute

$$
\begin{aligned}
M &= V^{\mathsf T}HV,\\
z &= M^{-1}V^{\mathsf T}Hw,\\
f &= (w-Vz)^{\mathsf T}H(w-Vz).
\end{aligned}
$$

For **any** decoded coordinates $u$ the loss is exactly

$$
f+(z-u)^{\mathsf T}M(z-u),
$$

because the normal equations give $V^{\mathsf T}H(w-Vz)=0$. The average of $f$ is a
floor even with infinite coefficient precision, for those decoded spaces.
If it exceeds the target, improve the predicted spaces or change the
format. If it is below target, the difference is precisely the budget for
coefficient error. Both tests work when the header depends on the weights.
The reader needs neither $H$ nor $M$ to return $Vu$. Charge the header including
every fitted field it does need. If the decoder can output a component
outside $Q$ the floor need not apply.

There is also a one-sided feasibility test at the same 515-byte payload.
Choose the spaces before drawing the public direction book. Write
$v=\lVert z\rVert^2$ and let $h_*$ bound the largest eigenvalue of $M$ for that row.
Average the following numbers over the actual rows:

$$
\begin{aligned}
&f+h_*\left[(s^2+2^{-32})v+\frac{1}{64^2}\right] && \text{if } v\le 4d,\\
&f+h_*v && \text{otherwise}.
\end{aligned}
$$

These bound expected loss over a fresh shared book, by the same cap bound
and zero fallback as above. The fixed data, even the choice of the paid
header, can be arbitrary provided they are independent of that draw.
Linearity suffices for a single book shared by all rows. A book learned
from this instance cannot be silently fixed as part of the protocol. For
a concrete deterministic quantizer use its actual second term instead.

For example, in two dimensions let $V$ be the first coordinate, $w$ the second
and $H$ have ones on the diagonal and 0.9 off diagonal. Euclidean projection
gives loss 1; $z=0.9$ gives $f=0.19$. The reader can even round $z$ to 1 and
attain 0.20. Rejecting this space at target 0.25 on the basis of Euclidean
discarded error would be wrong. The example illustrates the floor only;
the cap calculation uses the study's $d=819$.

## 3. Identical pairs and an affordable header

Use $p=65537$ prime and block indices 0 through 65535. For each of the
$nd$ entries in an $n$ by $d$ generator matrix, take two independent affine
functions over the field of $p$ elements. All slopes and intercepts are
independent and uniform, also across entries. Evaluate both functions at
the block index. Interpret the outputs as two base-$p$ digits of an integer
$J$ in $[0,p^2)$. For that entry in that block set

$$
G = \Phi^{-1}\left(\frac{J+V}{p^2}\right),
$$

with $\Phi$ the standard normal CDF and $V$ fresh independent uniform on $(0,1)$
for every entry and block. Let $P$ project onto the columns of $G$. Evaluation
at two different indices is invertible on the two coefficients of one
affine function. Thus even the *matrices* in any pair have the independent
standard Gaussian law. Column spans give the asserted independent Haar
pair by rotation invariance. As a small check the affine functions modulo
three give just nine triples at $0,1,2$, with all nine ordered pairs once
in every projection, versus 27 triples for independent trits.

Each candidate header lists the four coefficients per entry at 17 bits
each. From $J$ reconstruct that entry of $G$ by the midpoint of the two
endpoints of its inverse-CDF bin, clipping each endpoint to $[-8,8]$ before
averaging. Write $F$ for this reconstructed matrix. Let $Q$ project onto its
span, completing to dimension $d$ when necessary by projecting successive
coordinate axes off the current span and normalizing nonzero residuals.
The header costs $68nd/8=28{,}514{,}304$ bytes. Adding $515R$ yields
the claimed fixed size. No offsets or row scales outside these fields are
needed. This mathematical decoder uses exact real operations.

**Writer knowledge.** Search the finite list of legal headers for one
minimizing the sum of $a(P,Q)$ over the observed $P$, with lexicographic
ties. $P$ is recovered directly from $H$. In every realization this minimum
is no worse than the value for the coefficient tuple used in generation.
Only the analysis uses that tuple; the writer never needs to recover it
or observe $G$ or $V$. Evaluate the next bounds for the generating tuple.

For a standard normal $Z$, clipped bin widths sum to 16 and their squares
sum to at most 256. Each bin has mass $1/p^2$ and clipped midpoint error
at most half its width. Splitting clipping and rounding by $(x+y)^2\le 2x^2+2y^2$,
the mean squared error of one entry is at most

$$
u = \frac{128}{p^2}+4(8+1/8)\exp(-32).
$$

Indeed the two-sided Gaussian second moment beyond 8 is at most
$2(8+1/8)\exp(-32)$ by integration by parts and the normal tail bound
obtained by inserting $z/8\ge 1$ for $z\ge 8$ in the density integral.

On $\sigma_{\min}(G)\ge 24$, use $P=G(G^{\mathsf T}G)^{-1}G^{\mathsf T}$ and $(I-Q)F=0$ to get
$a(P,Q)\le \lVert G-F\rVert_F^2/24^2$. Otherwise use $a\le d$. For completeness,
let $x$ be an independent uniform unit $d$-vector. On the bad event a cap of
sine $1/\sqrt{2}$ around a least right singular vector has
$x^{\mathsf T}(G^{\mathsf T}G)^{-1}x>1/(2\cdot 24^2)$. Its mass is at least $2^{-409}/(4\cdot 818)$.
For each fixed $x$ the reciprocal quadratic form is chi-square with
$n-d+1=3278$ degrees: rotate $x$ to the first axis and take the Schur
complement, the squared length of the first column off all other columns.
The lower tail at 1152 is at most $\exp(576)\,2^{-1639}$ by the Laplace
transform at $1/2$. Dividing by the cap mass therefore gives

$$
\begin{aligned}
A &\le \frac{ndu}{24^2}+d(4\cdot 818)\,2^{409}\exp(576)\,2^{-1639}\\
  &< 0.000173567.
\end{aligned}
$$

There is no union over blocks or headers. Equation (1), even replacing
$h-l$ by $h$, now gives **at most 2047.303123 per row**, below 2048.

## 4. An affine lower bound for a block with an unknown orientation

The reader could use a completely different code. We derive an information
bound independent of its structure. Put $\Lambda=\operatorname{diag}(hI_d,lI_{n-d})$,
write $H=O\Lambda O^{\mathsf T}$, and rotate the source to $X=WO$. In a single
block $X$ is standard Gaussian independent of Haar $O$. Put
$J(V)=\operatorname{tr}(V\Lambda V^{\mathsf T})$ so the loss is $J(X-YO)$. For the two bands
$j=H,L$, use widths $d_j=d,n-d$, eigenvalues $\lambda_j=h,l$, and a bar
for a weighted average with weights $d_j/n$. Define

$$
\begin{aligned}
T &= \frac{3}{4}, &
a_j &= \frac{\lambda_j}{1+T\lambda_j}, &
D &= \overline{a}, \\
B &= \frac{\overline{\log(1+T\lambda)}}{2}, &
t &= \frac{D}{2\overline{a^2}}, &
c_j &= 2t a_j.
\end{aligned}
$$

We will use $D>1/2$, $nB>4511\log 2$, $1<c_H<8/5$, $0<c_L<7/20$,
$d_L c_L>1100$. The key bound, with the supremum **inside** the average,
is

$$
\begin{aligned}
\mathbb{E}_X\sup_y \log\mathbb{E}_O\exp(-t J(X-yO)) &\le -mn(B+tD)+K, \\
K/m &< 13.038204\,\text{nats}.
\end{aligned}
\tag{2}
$$

Here $y$ ranges over all real $m$ by $n$ arrays. To prove it fix $x,y$ and put
$L=(yy^{\mathsf T}/n)^{1/2}$, $S=2tL^2$. For a standard $m$ by $n$ Gaussian $Z$, given
$ZZ^{\mathsf T}=nI$, $LZ$ has law $yO$, even for singular $L$ by completing the row frame.
More generally at a positive definite Gram value $G$ the conditional law
is $G^{1/2}U$ for a uniform orthonormal row frame $U$ by right invariance.
This defines a continuous kernel on bounded continuous tests.

Tilt $Z$ by $\exp(-t J(x-LZ))$, writing $\ell(S,x)$ for the log normalizer.
If $f$ and $g$ denote original and tilted Gram densities, conditioning gives

$$
\log\mathbb{E}_O\exp(-t J(x-yO)) = \ell(S,x) + \log\frac{g(nI)}{f(nI)}.
$$

The ratio is the conditional expectation of the normalized tilt. The
continuous version above extends density bounds to $nI$. Tilted columns are
independent normal with covariances $(I+\lambda_j S)^{-1}$. Rotate the low
column indices so $r=3260$ low columns have zero mean; the low mean matrix
has rank at most $m$. The Gram is now the sum of a central Gaussian Gram
with $r$ columns and covariance $C_L=(I+lS)^{-1}$, and an independent PSD
matrix. Convolution cannot increase the density supremum. Congruence by
$C_L^{1/2}$ on symmetric matrices has Jacobian $\det(C_L)^{(m+1)/2}$ by
multiplying diagonal and off-diagonal factors in its eigenbasis. Thus

$$
\begin{aligned}
\log\frac{g(nI)}{f(nI)} &\le K_0 + \frac{m+1}{2}\log\det(I+lS), \\
K_0 &= \frac{(n-r)m(m+3)}{4(r-m-1)} + \frac{m(m+1)^2}{2n}.
\end{aligned}
$$

For details let $f_p$ be the identity-covariance Gram density with $p$ columns
and $F_p=\sup f_p$. For $p>m+1$, $f_p(G)$ is proportional to
$\det(G)^{(p-m-1)/2}\exp(-\operatorname{tr}G/2)$ on the positive cone, with ratio
$\frac{f_{p+2}(G)}{f_p(G)}=\frac{\det(G)}{\prod_{i=1}^m(p+1-i)}$. Indeed, conditional on
the earlier rows, the cross products of row $i$ with them are normal with
their Gram as covariance, independently of a chi-square residual with
$p-i+1$ degrees. The latter is the Schur complement with unit Jacobian
given the cross products. Multiplying these densities gives the formula
and the ratio. At the mode $G=(p-m-1)I$, evaluating the next density there
bounds $\log(F_p/F_{p+2})$ by $\sum_i\log\frac{p+1-i}{p-m-1}$ and hence by
$\frac{m(m+3)}{2(p-m-1)}$. Sum by twos from $r$ to $n$ and add
$\log(F_n/f_n(nI))=\frac{m}{2}\bigl[(m+1)+(n-m-1)\log(1-(m+1)/n)\bigr]\le \frac{m(m+1)^2}{2n}$.

For each eigenvalue $s$ and unit eigenvector $v$ of $S$ put
$w_j=\frac{1+T\lambda_j}{1+s\lambda_j}$, $A_j=X_jX_j^{\mathsf T}/d_j$, $E_j=v^{\mathsf T}A_jv$
using the columns of band $j$. Completing Gaussian squares makes twice the
contribution of this direction to $\ell(S,X)-\ell(TI,X)$ equal to

$$
\sum_j d_j \bigl[\log w_j - c_j E_j(w_j-1)\bigr].
$$

For an upper bound replace the coefficient of $\log w_j$ by $c_j$:
$\sum_j d_j(1-c_j)a_j=0$ with negative high-band summand, and
$\log(w_j)/a_j=-\int_0^{s-T}(1+za_j)^{-1}\,dz$ is increasing in
$a_j$ for either sign of $s-T$ by differentiation. The doubled determinant
term adds $(m+1)[\log(1+lT)-\log w_L]$ per direction. Let $b_j=d_jc_j$,
$h_H=0$, $h_L=m+1$, $q_j=b_j-h_j>0$. Dropping subscripts, maximize each
band separately for $E>0$:

$$
\sup_{w>0}\bigl[q\log w - bE(w-1)\bigr] = b(E-1)-q\log E+h_j+q\log(q/b).
$$

The last two terms sum to at most $h_j^2/(2q)$ by integrating
$-\log(1-z/b)\le z/(b-h_j)$ from $0$ to $h_j$. Across any eigenbasis the
$E$ values sum to $\operatorname{tr} A_j$ and multiply to at least $\det A_j$ by Hadamard.
This gives a uniform bound even for a basis selected after seeing $X$.
Centered traces average to zero; Gram-Schmidt and Jensen applied to the
inverse chi-square residuals give

$$
\begin{aligned}
\mathbb{E}[-\log\det A_j] &\le \sum_i\log\frac{d_j}{d_j-i-1} \le M(d_j), \\
M(p) &= \frac{m(m+3)}{2p} + \sum_{i=1}^m \frac{(i+1)^2}{2p(p-m-1)}.
\end{aligned}
$$

Here $\mathbb{E}[1/\chi_v^2]=1/(v-2)$ and $-\log(1-z)\le z+z^2/(2(1-z))$ on $[0,1)$.
Using $\mathbb{E}\ell(TI,X)=-mn(B+tD)$ and $\log(1+lT)\le9/32$ proves (2) with

$$
\begin{aligned}
K &= K_0 + \frac{9m(m+1)}{64} + \frac{m(m+1)^2}{4(1100-m-1)} \\
  &\quad + \frac{(8/5)d_H M(d_H) + (7/20)d_L M(d_L)}{2}.
\end{aligned}
$$

All band Grams are positive definite almost surely; the supremum in (2)
is measurable by continuity and a countable dense set of words.

## 5. One file, unequal errors and dependence

In fact let the metric array have any dependence with these Haar
marginals. Write $\Delta$ for its relative entropy from the product of
its marginals, in nats (total correlation). Lift each $P$ to $O$ by fresh
independent uniform frames conditional on $P$, in both subspaces. Relative
entropy from product Haar remains $\Delta$ by the chain rule: the conditional
frame kernels agree. The whole $X$ array is independent of $O$ by Gaussian
invariance. Use $U$ for shared coins, independent of the lifted source.

Conditional on $X$ and $U$ compare the joint law of $O$ and the entire $Y$ to
product Haar on $O$ times the marginal law of $Y$ given $U$ alone. The average
relative entropy is $\Delta + I(X,O;Y\mid U)$ by the chain rule. Apply the
entropy inequality $\operatorname{KL}(P\|Q)\ge\mathbb{E}_P f-\log\mathbb{E}_Q\exp(f)$ with $f$ equal to
minus $t$ times total loss. Under the reference, for a fixed $Y$ the integral
over $O$ factors by block; each factor is bounded by its supremum over the
corresponding word. Integrating over $Y$, taking logs and using (2) gives

$$
\begin{aligned}
\Delta + I(X,O;Y\mid U) &\ge Rn(B+tD) - NK - t\,\mathbb{E}[\text{total loss}] \\
                       &> R(4511\log 2 - K/m)
\end{aligned}
\tag{3}
$$

at the aggregate target. Only the sum of errors was constrained. For
infinite $\Delta$ the lower bound is vacuous. If the mean file length is $b$
bits, data processing and string counting give

$$
I(X,O;Y\mid U) \le b\log 2 + 1 + \log(1+b).
$$

Indeed length has at most the entropy of a geometric variable of mean $b$,
and a string of given length $j$ carries at most $j$ bits. The end of the one
file is charged **once**. At $b=8\cdot 561\cdot R$, the overhead is below 24 nats
and $(4511-4488)\cdot 0.69 > 13.038204 + 24/R$. This excludes the independent
case $\Delta=0$, including variable lengths and shared randomization.

At the cheaper size (3) requires **more than 154 bits of total correlation
per row** in the metrics, despite all pairwise mutual informations being
zero in the construction. This is a necessary condition, not a guarantee
that dependence is useful. $\Delta$ is finite here: the digit array is finite
and the conditional jitter kernel is the same as under independent bins;
forming projectors cannot increase relative entropy. The same $K$ and same
error target give (3) without resolving the exact optimal code.

### 5.1 What does withholding the metric cost?

Consider the two populations of Section 1. Let $a,b$ be the infima of
expected bytes per row with the original reader, for predictable and
independent orientations respectively. Let $c$ be the corresponding
infimum when both parties see the metrics. This last number is **the same
for both laws**. Rotate all rows into deterministic eigenframes of their
metrics and rotate the outputs back. The resulting Gaussian coordinates
are independent of the entire metric array. Conversely, to use any informed
code on the diagonal problem, draw a synthetic metric array by shared coins,
rotate the input into that instance, run the code and undo the rotation.
This preserves both length and loss in law, even for a writer making
decisions jointly across the array.

We have $511.8625 < c \le 515$. The upper bound uses Section 2 with $Q=P$.
For the lower bound, here is a direct Gaussian waterfilling test with a
slightly rounded water level. For a rotated row $x=(x_H,x_L)$ and fixed
output $y$, put

$$
f(x,y) = \frac{d}{2}\log h + \frac{\lVert x_H\rVert^2 + l\lVert x_L\rVert^2 - J(x-y)}{2}.
$$

Under the standard Gaussian, $\mathbb{E}_x\exp(f(x,y))\le 1$: the high factor
integrates to one by translating a Gaussian of precision $h$, and the low
factor integrates to $\exp(-l(1-l)\lVert y_L\rVert^2/2)$. Sum $f$ over rows and use
the entropy inequality of Section 5, this time conditional on the metrics
and coins, with independent Gaussian input and the conditional output
marginal as reference. At the aggregate target the conditional mutual
information per row is at least

$$
\frac{d}{2}\log h + \frac{d + l(n-d) - n/2}{2} = 4095\log 2 - \frac{1}{16}.
$$

At 4094.9 bits per row the one file boundary cannot cover the difference:
$0.1\log 2 > 1/16 + 24/R$. This proves the lower bound on $c$. Strict
exclusions here and at 561 persist for the infima by the positive margins
and continuity of the length bound.

Thus $b-c > 46$ and the two extra costs obey

$$
\frac{a-c}{b-c} \le \frac{542.193359375-511.8625}{561-511.8625} < 0.618.
$$

The ratio decreases as $c$ increases because $a<b$. By comparison,
$a/b \le 542.193359375/561 < 0.9665$. The larger percentage concerns only
the cost of withholding the metrics. Neither ratio estimates the size of
a trained model. The same argument applies to the continuous pair in
Section 7, whose eigenvalues are unchanged.

### 5.2 Is the leading term just a cost of our proof?

Compare the independent law with the **ideal** Gaussian waterfilling
benchmark, distinct from the operational $c$ above. At loss $1/2$ per entry
the benchmark is at most 4095 bits per row: water level one gives this
rate and even slightly smaller loss. By (3), a **fixed** file requires
more than $4511 - 13.038204/0.69 > 4492$ bits per row, since it has no
length entropy. The gap from the ideal benchmark therefore exceeds
$397/4096 > 0.0969$ bits per entry. This lower bound also applies to a
single vector codebook required to work for every rotation. Otherwise use
that codebook on each row and count the size of the Cartesian product.
It is the logarithm of the number of possible messages that matters here.

There is a useful sharpness check. Multiply both band widths by an
integer $L$, keeping their eigenvalues, $m$ and $N$ fixed. Write $n_L=4096L$.
In Section 4 replace $T$ by the unique positive solution of
$\overline{\lambda/(1+T\lambda)}=1/2$, using the unchanged proportions. It
exists since the left side decreases continuously from above $1/2$ to zero,
and exceeds $3/4$ since the old $D$ exceeded $1/2$. Let $B$ and $t$ be evaluated at
this new $T$. The optimal limiting rate for independent orientations is
**exactly $B/\log 2$ bits per entry**, both in mean and for fixed lengths.

For the lower bound, the proof of (2) works with a bounded $K$ as $L$ grows.
Choose $r$ as the largest even integer at most $3277L-m$, so the Gram
density comparison in steps of two still applies and $K_0=O(1)$. The
identity $\sum_j d_j(1-c_j)a_j=0$ gives $c_H>1>c_L>0$ because $a_H>a_L$
and $c_j$ is proportional to $a_j$. In particular $q_L>0$ eventually.
Before inserting the numerical bounds in (2) the remainder is at most

$$
\begin{aligned}
&K_0 + \frac{m(m+1)\log(1+lT)}{2} + \frac{m(m+1)^2}{4q_L} \\
&\quad + \frac{\sum_j b_j M(d_j)}{2}.
\end{aligned}
$$

This stays bounded since $M(p)=O(1/p)$ for fixed $m$. Apply the first line
of (3) at the exact target. The file boundary costs $o(n_L)$ nats for
rates bounded in bits per entry, so the limit inferior is at least
$B/\log 2$. This argument uses the symbols for the scaled widths only in
this paragraph and the next.

For the matching upper bound, Harbuzova, Ordentlich and Polyanskiy
[1, equation RDRC and Corollary 2.1] give vector
codebooks simultaneously for all orientations. Choose a slightly larger
parameter than the new $T$ so their distortion curve falls strictly below
$1/2$. Their additive error can be made smaller than this slack because
$\operatorname{tr}(H)/n_L$ is constant. Apply the book row by row and let both the rate
slack and parameter increment tend to zero. This also proves equality for
the limiting worst rotation criterion, which is at least as demanding as
the independent average. Since $B$ increases in $T$, the limiting excess over
waterfilling is greater than $(4511-4095)/4096 = 0.1015625$ bits per
entry. This check concerns only the independent side: the header of
Section 3 does **not** retain its per-entry price under this scaling.

### 5.3 Which comparison with waterfilling is sharp?

Keep $m$ and $N$ fixed and let the spectrum be any fixed finite list of
positive eigenvalues with positive rational proportions. Repeat the list
as width grows. Fix a target strictly between zero and the mean eigenvalue.
For independent Haar orientations, the supremum over these choices of
the limiting optimal rate minus the ideal waterfilling rate, in bits per
entry, is

$$
\max_{0<x<(\sqrt{5}-1)/2}
\frac{\log(1+x) + \frac{x^2}{1-x}\log\!\left(1-\frac{1}{(1+x)^2}\right)}{2\log 2}.
$$

This is the approximately 0.108-bit expression of Harbuzova, Ordentlich
and Polyanskiy [1, Appendix D, end of D.1]. They compare two coding curves.
Here even an arbitrary joint file must pay the gap in the supremum. It is
enough to use two eigenvalues. Neither the maximum over $x$ nor the family
of spectra is a claim of novelty.

**Existence of the limit.** For each fixed list choose $T$ at the specified
target and use all its distinct bands in the averages of Section 4. The
limit is again $B$ divided by $\log 2$. For the converse take the lowest band
as $L$, and choose the largest $r$ at most its width minus $m$ having the same
parity as the total width. The centered Gram comparison uses only this
band. There is one sign check in extending the rest of the proof. Order
the bands by increasing eigenvalue. The numbers

$$
\alpha_j = d_j(1-c_j)a_j
$$

sum to zero and change sign at most once, from positive to negative,
since $c_j$ is proportional to $a_j$. The numbers $\log(w_j)/a_j$ are increasing
in the same order. Thus their scalar product with $\alpha$ is nonpositive:
subtract a common value between the last positive and first negative
positions before multiplying. If all $\alpha$ vanish, equality is immediate.
This justifies the logarithm replacement in Section 4. The rest of the
bound is band by band, with $h_j$ zero except in $L$. Each width grows
linearly, so the finite sum in the remainder of Section 5.2 stays bounded.
The comparison with product Haar in Section 5 uses independent uniform
frames within each eigenspace. For the upper bound apply Corollary 2.1
as in Section 5.2. Dividing both the metric and the target by the mean
eigenvalue and multiplying $T$ by that mean leaves the rate unchanged.

Here is a direct reduction to the published expression. Use units in which
$T$ is one (multiply eigenvalues and the target by $T$). Write $u$ for an
eigenvalue drawn according to its proportion. The water level $v$ solves
$\mathbb{E}\min(u,v)=\mathbb{E}[u/(1+u)]$, so $0<v<1$ by comparison at $0$ and $1$. Define

$$
\begin{aligned}
\text{balance} &= \frac{u}{1+u} - \min(u,v), \\
\text{gain} &= \log(1+u) - \log\max(1,u/v).
\end{aligned}
$$

Mean balance is zero; mean gain divided by $2\log 2$ is the difference
of the two curves. At $u\ge v$ set $z=u/(1+u)$. Balance is $z-v$, and
gain is $\log(v/z)$, convex in $z$. Replacing $z$ by a mixture of $v/(1+v)$
and $1$ with the same mean preserves balance and only increases mean gain.
The endpoint $1$ represents a limit as $u$ tends to infinity. The remaining
low values $0<u\le v$ have balance $-u^2/(1+u)$ and gain $\log(1+u)$.
Consequently the new distribution is a mixture of balanced two-point
laws: pair each low atom with just enough endpoint mass to offset its
negative balance using $1-v$ per unit mass. The largest pair gain bounds
the original mean gain.

For one pair let $p$ be the endpoint mass and $x$ the low value. Then

$$
\begin{aligned}
v &= 1 - \frac{(1-p)x^2}{p(1+x)}, \\
\text{gain average} &= (1-p)\log(1+x) + p\log v.
\end{aligned}
$$

At fixed $0<p<1$ the derivative in $x$ has the sign of
$1-x-x^2/p$ (multiply by the positive factor $v(1+x)^2/(1-p)$).
Its unique positive zero gives $p=x^2/(1-x)$ and
$v=x(2+x)/(1+x)>x$, hence is feasible. Substitution gives the expression
above. It is positive inside and tends to zero at both ends. For example,
the derivative in $p$ along these optima, before conversion to bits, is
$\log(1-1/a^2)+(2-a)/(a^2-1)$ with $a=1+x$. It decreases strictly since
its derivative in $a$ is $\frac{(a-2)(a^2+1)}{a(a^2-1)^2}$; its endpoint signs
are positive then negative, giving a unique maximum.

The certificate brackets the maximizing $x$ in $[0.3473680615, 0.3473680765]$
and the supremum in **$[0.1083255956, 0.1083256189]$ bits per entry**.
It bisects in $a$ from $5/4$ to $3/2$ for 24 steps, verifying the sign at
each midpoint. For each logarithm of $y$ it sums the first 32 odd powers
of $z=(y-1)/(y+1)$, with coefficients $2/(\text{odd exponent})$. The remaining
absolute error is at most $\frac{2\lvert z\rvert^{65}}{65(1-z^2)}$ by a geometric bound.
On the final bracket $p$ and $\log(1-1/a^2)$ both increase with $a$.
The logarithm stays below zero, so the lower product bound uses the
larger $p$ and the smaller logarithm. All endpoints are rounded outwards.

For the reverse inequality approximate the maximizing $p$ by positive
rationals below one and use its corresponding optimum $x$ for each. Replace
the endpoint by finite $h$, with target $\mathbb{E}[u/(1+u)]$. For sufficiently large
$h$ the actual water level is $v-1/(1+h)$, still strictly between $x$ and $h$.
Thus the two-level equality applies at each fixed $h$ and rational $p$. Take
the width limit there first, then let $h$ increase and $p$ approach its
optimizer. This proves sharpness without assuming uniform convergence for
spectra changing with width. The same supremum holds for the worst
rotation criterion by the same upper and lower bounds. A common rescaling
can set every target to $1/2$ without changing either rate.

### 5.4 What happens at one bit?

The maximizing family in Section 5.3 sends the high eigenvalue to
infinity at a fixed positive mass. Its informed rate diverges. For a
low-bit comparison we can instead fix the limiting informed rate at **exactly one
bit per entry** and come within $0.000076$ bits of that supremum.

Take widths divisible by $11$, let $p=2/11$, and use the units $T=1$ of
Section 5.3. Give the low eigenvalue $x=69/200$ mass $1-p$ and the high
eigenvalue $h=2048v$ mass $p$. Choose $v$ as the larger root of

$$
v = 1 - \frac{(1-p)x^2}{p(1+x)} - \frac{1}{1+2048v}.
$$

This is the water balance equation at $D=\overline{\lambda/(1+\lambda)}$:
the low band contributes $-\frac{(1-p)x^2}{1+x}$ to mean balance and the high
band contributes $p\bigl(h/(1+h)-v\bigr)$. The root lies in
$[0.600963254873, 0.600963254874]$, so $x<v<h$. Only the high band gets
rate when the reader has the metric. Each high coordinate costs
$\log_2(h/v)/2=5.5$ bits, hence $p\log_2(h/v)/2=1$ bit per entry overall.
The excess without that information is

$$
\begin{aligned}
&\frac{(1-p)\log(1+x) + p\log\bigl((1+h)/2048\bigr)}{2\log 2} \\
&\qquad \in [0.108249834087, 0.108249834088]\text{ bits per entry}.
\end{aligned}
$$

The certificate checks the root, the active band and the logarithms
using rational bounds. Appendix A establishes both operational limits
for independent orientations, even with $m=o(n)$ rows sharing each
orientation. The unrounded target can be set to $1/2$ by multiplying both
eigenvalues by $1/(2D)$. This example is a lower bound on the worst
penalty at one bit; it does not require finding the optimizer at that rate.

## 6. Range of the result and controls

* **More than pairs.** For each integer $k\ge 2$, take $N=98304k$ and
  $s=3k$. Fix an $N$ by $s$ matrix over the same field with every $k$ rows
  independent. Such a matrix exists: for uniform independent entries each
  nontrivial linear combination of $k$ specified rows vanishes with probability
  $p^{-s}$; a union bound is at most $\binom{N}{k}p^{k-s} \le (3\cdot 98304/p^2)^k < 1$.
  Use the first such matrix in lexicographic order as a public rule. For
  each generator entry and digit multiply it by a fresh uniform $s$-vector
  of coefficients. All $k$ designated blocks now have the exact product law.
  Charge every coefficient; $s/N=2/65536$, so the same header cost per row
  and loss guarantee hold. The length overhead divided by $R$ only decreases
  since $(1+\log(1+cR))/R$ decreases for $c>0$. Thus the separation persists
  when all subsets up to one block in $98{,}304$ by fraction are matched.
* **Perturbation.** If the true projectors admit a coupling to the cheap
  law with mean $a(P_{\mathrm{new}},P_{\mathrm{old}})\le 0.000225$ averaged across blocks, the
  same header family suffices with fresh metric-only minimization and
  independent standard Gaussian weights. Minkowski in the joint space of
  draws and a uniform block index gives $\sqrt{A_{\mathrm{new}}} \le \sqrt{0.000173567} + 0.015 < \sqrt{0.0008}$.
  This robustness statement does not assert that
  arbitrary perturbations retain the matched marginals.
* **Known axes.** For public $P$ the payload alone costs $515$ bytes per row.
  If instead the expensive directions are an unknown coordinate subset,
  one $n$-bit bitmap per block suffices: $547$ bytes per row including payload.
  If a single unknown Haar frame repeats identically in every block, two
  digits per entry describe one predicted generator, halving the affine
  header charge to $13.5966796875$ bytes per row by the same proof. None of
  these controls matches the independent pair law.

## 7. Same amount of shared information, different value

**A resolution-dependent necessary condition.** Partition projector space
into finitely many Borel cells of Frobenius diameter at most $\delta=2^{-22}$
(intersect with a sufficiently fine grid; discard null cells). Let $L$ be
the array of cell labels, and $\Delta_L$ its relative entropy from the
product of its marginal laws. For **any** metric law with Haar marginals,
any code at the size of Section 3 meeting the target requires
$\Delta_L/(R\log 2)>151$ bits
per row, even if the writer does not explicitly store any labels.

To prove this, draw labels with their true joint law and refresh the
projectors independently with the Haar law restricted to each label. The
refreshed array has total correlation exactly $\Delta_L$ by disjoint cells
and the chain rule. A writer given refreshed projectors can draw a virtual
original array from its joint law conditional on the labels, independently
of the weights, then use the original writer. This simulation preserves
the joint law of the virtual source and file. The original reader needs
no new information. For the true refreshed metric and the virtual metric,

$$
H_{\mathrm{refreshed}} \le H_{\mathrm{virtual}} + (h-l)\delta I \le (1+1/1024)H_{\mathrm{virtual}},
$$

since $H_{\mathrm{virtual}} \ge l I$ and $(h-l)\delta/l < 1/1024$. This uniform
inequality holds for the actual residual, not just for a Gaussian test
direction. Thus the transferred code costs no more bits and its expected
unnormalized error per row increases by at most $2$. In (3) use the first
line with this relaxed loss. Since $t\le 1/(2D)<1$ by Jensen, the necessary
dependence in bits per row at the stated budget exceeds

$$
4511 - 8\cdot 542.193359375 - \frac{13.038204 + 24/R + 2}{0.69} > 151.
$$

In particular the labels cannot be independent even for a budget of
$561$ bytes per row, since $23\cdot 0.69 > 13.038204 + 24/R + 2$. This argument
does not require continuity of the encoder, or small total variation
distance between the laws. Other diameters yield the penalty
$t(n/2)(h-l)\delta/l$ instead of $2$.

**Reversing usefulness by a local bijection.** Let $q$ be the vector of
Haar cell probabilities. Generate $C$, the label array of the cheap law in
Section 3. Independently generate a second array $D$ of independent $q$-labels
and independent uniforms $V$ on $(0,1)$, one of each per block. Use the same
public coordinate system for a single Haar projector in both populations:

$$
\bigl(\text{first cell label},\ \text{second label},\ \text{within-piece uniform coordinate}\bigr).
$$

The first label is its actual cell. Inside each cell, conditional Haar can
be parameterized almost surely by a uniform variable. Split that variable
into intervals of lengths $q$ and rescale the chosen interval to $(0,1)$,
giving the second label and uniform coordinate. For an explicit measurable
parameterization, interleave the binary digits of the scaled matrix entries
in $(0,1)$, choosing terminating digits at dyadics. The resulting real has
no atoms because the map is injective and conditional Haar is atomless.
Its continuous CDF gives a uniform variable, with quantile and digit
de-interleaving as inverse almost surely. Null exceptions do not affect
any distribution. Write $F$ for the map from triples to projectors.

* In population $A$ use $F(C_i,D_i,V_i)$. These are independent refreshes
  inside the original cells conditional on $C$, and coupled blockwise within
  $\delta$ of the original cheap law. The mean coupling leakage is at most
  $\delta^2/2$, so Section 6 still supplies the same fixed file at target.
* In population $B$ use $F(D_i,C_i,V_i)$. The actual cells are independent.
  The necessary condition just proved excludes $561$ expected bytes per row.

Both populations still have the independent law on every pair (or on
every designated $k$-subset in the extension). Swapping the labels defines
the **same Haar-preserving involution** on each block, modulo null sets.
Every subset's relative entropy from product Haar is unchanged by this
invertible transformation. These divergences are finite since only the
finite $C$ array is dependent. Even all mutual informations between disjoint
subarrays agree. A dependence measure invariant under invertible local
changes of coordinates misses the distinction: in $B$ the dependence is
encoded in variations too small to matter at this target. The involution
is not an isometry of the loss. This does not imply that equal laws of the
full metric array could have different optimal rates.

### 7.1 A finite version with identical subset entropies

Does the swap require information in infinitely precise real numbers?
Here is a finite version. All metric entries fit in signed 64-bit fixed
point and all input and reconstructed weights in signed 32-bit fixed point
on the cheap side. The hard side may still reconstruct arbitrary reals.
The file sizes, target, dimensions and subset matching are unchanged.
The metric marginals are now finite approximations to the original law,
with a small perturbation of the spectrum. In exchange even the ordinary
Shannon entropies of **all** subsets of blocks agree across the two laws.

For every rank-$d$ projector $P$, scan the columns of $P$ in order, performing
Gram-Schmidt and skipping zero residuals. This measurable rule produces
an orthonormal frame $U$ for its range. When column $j$ of $U$ is accepted,
at least the first $j-1$ columns of $P$ have already been processed. For $i<j$,
$e_i^{\mathsf T} U_j=(P e_i)^{\mathsf T} U_j=0$, including when an earlier axis was skipped.
Thus the leading block has $d(d-1)/2$ structural zeros above the diagonal.
If $E$ contains the first $d$ coordinate axes and $E^{\mathsf T} P E$ is nonsingular,
this is equivalently $U=P E L^{-\mathsf T}$ with $L=\operatorname{chol}(E^{\mathsf T} P E)$ lower triangular
and $E^{\mathsf T} U=L$. The scan also covers singular leading blocks.

Use two's complement for signed fixed point. Break nearest-value ties
toward the smaller value and file ties lexicographically. Divide $[-1,1]$
into $2^{36}$ equal left-closed bins, including the rightmost endpoint in
the last bin. Let $c$ be the 36-bit indices in row-major order of all
the other entries, and $Z$ their midpoint reconstruction with the structural
zeros kept. Then, with $e=1850\cdot 2^{-36}$,

$$
\begin{aligned}
\lVert Z-U\rVert_F &\le \sqrt{nd}\,2^{-36} < e, \\
\lVert ZZ^{\mathsf T}-P\rVert_{\mathrm{op}} &\le 2e+e^2 < 2^{-24}.
\end{aligned}
$$

Form $C$ by taking these labels on the cheap law of Section 3. Take $D$
independently with iid labels of that marginal. Encode a pair $(c,f)$ as
follows. Concatenate the two fixed-length labels, pad with zeros and
split into 26-bit integers $w$ in row-major upper triangle order, using
most significant bit first throughout. This fits since

$$
72\bigl[nd-d(d-1)/2\bigr] = 217415016 < 26n(n+1)/2 = 218157056.
$$

For each upper triangular entry $a$ of $l I+(h-l)ZZ^{\mathsf T}$ from $c$, choose the
nearest number of the form $2^{-52}(2^{26} b + w)$ for an integer $b$, taking
the smaller in a tie. Reflect to the other triangle. This gives a matrix
$T(c,f)$ from which the low 26 bits recover **both** labels: the Euclidean
remainder of the scaled integer modulo $2^{26}$ is $w$ even for negative
entries. Use only labels induced by frames as above. The error per
entry relative to $a$ is at most $2^{-27}$. For every $H$ inducing label $c$,

$$
\begin{aligned}
\lVert T(c,f)-H\rVert_{\mathrm{op}} &< 1024\cdot 2^{-24} + n\cdot 2^{-27} = 3\cdot 2^{-15}, \\
(1-2^{-12}) H &\le T(c,f) \le (1+2^{-12}) H.
\end{aligned}
$$

The second line uses $H \ge (3/8) I$. Thus $T$ is positive definite and its
entries have magnitude below $1025$, inside the signed range at 52 fraction
bits (signed range $[-2048,2048-2^{-52}]$). These are inputs to the writer,
never free inputs to the reader.
Use $T(C_i,D_i)$ in $A$ and $T(D_i,C_i)$ in $B$. This is a permutation of a
finite metric alphabet in every block, preserving all subset entropies.
Every pair has the product law in both populations, as does every $k$-subset
in the extension. The low bits intentionally carry information a writer
can use. The converse must therefore allow the writer to exploit them.

Independently round each standard Gaussian weight to the nearest multiple
of $2^{-24}$ after clipping to $[-32,32]$ (signed range $[-128,128-2^{-24}]$).
In the original $H$ norm the root mean squared perturbation per row is
less than $2^{-13}$: quantization costs
at most $\sqrt{nh}\,2^{-25} = 2^{-14}$ and clipping costs less than that by
the tail estimate of Section 3 at $32$. Round the cheap Section 3 decoder
outputs to this grid **without** clipping. Their norms are below $64$, so
they fit, and this adds at most $2^{-14}$ in the same root mean square norm.

For $A$, couple to the original cheap experiment. The rounded public list
of reconstructions contains its rounded answer for each realization. The
finite writer can simply minimize its actual loss over that list. By
Minkowski over rows and draws the resulting mean loss per row is at most

$$
(1+2^{-12}) \bigl(\sqrt{2047.303123}+2^{-13}+2^{-14}\bigr)^2 < 2048.
$$

For $B$, a writer on the original **independent** Gaussian experiment
can form $D$ from the actual projectors and use fresh private coins to sample
the entire array $C$ from its joint law, independently of the original
source and all coins of the proposed code. Round the weights, form
$T(D_i,C_i)$ and call the finite writer. Keep its reconstruction unchanged.
At the finite target, the
resulting original expected loss per row is at most

$$
\left(\sqrt{\frac{2048}{1-2^{-12}}}+2^{-13}\right)^2 < 2049.
$$

This costs less than one extra nat per row in the first line of (3),
which still rules out $561$ expected bytes. Thus neither exact real inputs
nor infinite precision in the cheap decoder is necessary. The finite
table remains enormous and the low-bit arrangement is deliberately
constructed; this example makes no claim about naturally occurring Grams.

### 7.2 A visible second band instead of hidden digits

One might object that the same amount of dependence is useful in one
case only because the other case buries it in vanishing perturbations.
Here is a different control. Pay for doubling the input width and let
both arrays of directions be fully visible. The weaker array has a
spectral gap close to $1/4$. We can even give its entire realization to
the hard decoder for free. The distinction survives.

Use two independent arrays of the original metrics, $C$ from Section 3
and $D$ from the independent law. Put $\mu=\operatorname{tr}(H)/n$ (the same constant
for every $H$) and

$$
J(H) = I/2 + \frac{H-\mu I}{4096}.
$$

This is an invertible affine map, with $\operatorname{tr} J(H)=2048$. Its two
eigenvalues are strictly between $3/8$ and $3/4$ and differ by
$(1024-3/8)/4096$. Use independent Gaussian weights of width $2n=8192$
and the two metric laws

$$
A:\ \operatorname{diag}(C_i, J(D_i)), \qquad B:\ \operatorname{diag}(D_i, J(C_i)).
$$

Both have the same deterministic spectrum, the same product law on every
pair of blocks and the same subset total correlations. Recover the two
metrics by undoing $J$ and swap them locally. No tag, fine partition or
nonlinear relabeling of a Haar subspace is needed. The target at $1/2$ per
entry is now **$4096$ per row**. The bounds below are in bytes per wider
row, not the same number of bits per weight as in Section 1.

For $A$, use the original file for the first half and reconstruct zero in
the second. This adds exactly $2048$ expected loss per row. For $B$ the hard
part is to rule out a code that trades error between halves. Condition
on the entire weak metric array, independent of the first half. Denote a
weak row by $Z$, its reconstruction by $v$, its metric by $M$, and write
$\lVert z\rVert_M^2=z^{\mathsf T} M z$. For each fixed $v$,

$$
\begin{aligned}
\mathbb{E}_Z \exp\bigl(t [\lVert Z\rVert_M^2 - \lVert Z-v\rVert_M^2]\bigr)
&= \exp\bigl(-t v^{\mathsf T} M (I-2tM) v\bigr) \\
&\le 1.
\end{aligned}
$$

Indeed $t<2/3$ by $2t a_H<8/5$ and $a_H>6/5$. Repeat Section 5,
conditioning on first-half $X$ and the shared information (including all
weak metrics), **not** on the weak rows $Z$. The true conditional law now
includes $Z$. Under the reference, take independent standard normal weak
rows, independent first-half Haar orientations, and the entire output
drawn from its law given the shared information alone. The average KL is
the conditional mutual information of the full source and output given
that information. Add the displayed exponent for each weak row to the
first-half test function. For each fixed output the reference exponential
integral can only decrease. The true expected test function gains $t$ times
the weak zero-reconstruction baseline minus $t$ times the actual weak loss.
Thus in the first line of (3) the left side becomes
$I(X,O,Z;Y,V\mid U,C)$: the active orientations have zero total correlation,
and $V$ denotes all weak reconstructions. Given $U$ and $C$, data processing
through the file still bounds this by $b\log 2 + 1 + \log(1+b)$ nats.
On the right, replace total loss by **full loss minus $2048 R$**.
At target this is the original converse, even for one
joint file with no restriction on how it spends bits. So $542.193359375$
bytes per row still suffice for $A$ and $561$ expected bytes still fail for $B$.

More generally, any independent extra Gaussian coordinates with a known
metric below $I/(2t)$ have this property when their zero-reconstruction
cost is added to the target. The threshold is exact for this exponential
test: above it, taking $v$ along the corresponding eigenvector makes the
integral arbitrarily large. This need not be a threshold for the optimal
finite code. It explains why equally predictable subspaces can have
different value even at ordinary spectral contrasts.

**Finite version without tags.** Round each upper triangular entry of $H$
to the nearest multiple of $2^{-36}$, choosing the smaller in a tie, and
reflect. Apply $J$ with the same constant $\mu$ where needed. The exact
deterministic spectrum and trace need no longer hold. The weak trace
changes by at most $2^{-37}$ since $J$ divides the trace error by $n$. The
one-block spectral laws and the two-block product laws still agree.
Both halves fit in signed 64-bit fixed point with 48 fractional
bits since $\mu$ is a multiple of $2^{-15}$. Now the same local swap preserves
the ordinary entropy of every subset. The operator error of the whole
metric is at most $n\,2^{-37}=2^{-25}$, hence relative error below $2^{-23}$.
Round weights and the cheap output as in Section 7.1, using signed 32-bit
fixed point with 24 fractional bits and no clipping of cheap outputs. $B$
may still reconstruct arbitrary real numbers. The input root mean
squared perturbation is below $2^{-12}$ over the two halves; the output
perturbation is at most $2^{-14}$ because its second half stays zero. The
same two transfers give, respectively,

$$
\begin{aligned}
(1+2^{-23})\bigl(\sqrt{4095.303123}+2^{-12}+2^{-14}\bigr)^2 &< 4096, \\
\left(\sqrt{\frac{4096}{1-2^{-23}}}+2^{-12}\right)^2 &< 4097.
\end{aligned}
$$

In $A$ minimize over the rounded cheap output list. In $B$ transform the actual
continuous inputs to their finite versions before calling the proposed
writer; a decoder given the weak metrics applies $J$ after rounding the
inverse image under $J$, exactly reproducing the writer's weak metrics. The
extra loss costs less than one nat per row, preserving the exclusion.

## 8. When the writer can pool but the readers cannot

Suppose the writer chooses a partition into singletons and pairs **after**
seeing all weights and metrics. Each group gets its own set of block
indices free and an arbitrary individual packet with a free end. It must
reconstruct just its members, without the other packets or the rest of
the partition. All groups may use public independent coins. The writer
can still use the entire array for every packet. Even on the cheap side,
**561 expected packet bytes per row summed across groups do not suffice**.
This is a constraint on the availability of bits, not on computation.

Here is why a source-dependent assignment does not invalidate the
comparison. Fix the coins (including any independent reader coins). Put
$g(x)=\sup_y \log \mathbb{E}_O \exp(-t J(x-yO))$ from (2). For a possible group $S$
write $E_S$ for its selection event, $p_S$ for its probability, $L_S$ for
its realized total loss when selected and $M$ for its packet. Use any public
probability mass $w$ on binary strings with full support. Then

$$
\mathbb{E}\left[\mathbf{1}_{E_S}\exp\left(-t L_S-\sum_{i\in S}g(X_i)\right)w(M)\right]\le 1. \tag{4}
$$

Indeed expand over possible strings, then drop each selection-and-string
indicator. For each fixed string the decoded words are fixed. Conditional
on just the $X_i$ in $S$, the orientations there are independent Haar
**before selection**, so the normalized exponential has expectation at
most one. Sum with weights $w$. There is no claim that a selected pair
has the unconditioned law. Conditioning (4) on selection and using Jensen
gives

$$
\begin{aligned}
&\mathbb{E}\left[\mathbf{1}_{E_S}\left(-t L_S-\sum_{i\in S}g(X_i)\right)\right] \\
&\qquad\le \mathbb{E}\left[\mathbf{1}_{E_S}(-\log w(M))\right]+p_S\log(1/p_S).
\end{aligned}
$$

Sum over $S$ and average over coins, taking zero terms at zero probability.
Every block is counted exactly once on the left. At target the result
exceeds $R(4511\log 2-K/m)$ by (2). For the last term on the right,
$z=\sum_S p_S\le N$, and concavity bounds the sum by
$z\log\!\left(\frac{N(N+1)/2}{z}\right)\le N\log\!\left(\frac{N+1}{2}\right)<13N$. The middle function is
increasing up to $N$ here. This pays for the selection advantage even
though the reader need not receive its labels in the packet.

Take $w$ uniform within lengths with a geometric length of mean
$b_0=8\cdot 561\cdot m$. With at most $N$ groups and expected total bits at most
$Nb_0$, the expected sum of $-\log w(M)$ is at most
$Nb_0\log 2+N(1+\log(1+b_0))<Nb_0\log 2+13N$. This uses
$b_0\log(1+1/b_0)\le 1$ and does not assume independent packets. It contradicts
$(4511-4488)\cdot 0.69>13.038204+26/16$. In the Section 6 extension the
same argument applies to adaptive partitions into groups of **exactly $k$**:
$z=N/k$ and $z\log\!\left(\frac{\binom{N}{k}}{z}\right)\le N\log(3\cdot 98304)<13N$.

Consequently, for the original $N$, separate packets cost more than
19,720,192 additional expected bytes relative to the fixed cheap file. The same
lower bound applies to the sum of distinct bits inspected per group in a
fixed shared file with isolated adaptive readers: the transcript of first
visits is itself a packet, because addresses, repeated answers and stopping
are recoverable by replay from the group labels, coins and transcript.
Bits read by multiple groups count once for each such group. There are no
free pointers, intergroup caches or communication in this inference. It
does not price memory transactions or measure throughput.

**One common header.** Suppose each selected group can use one fixed-length
header in addition to its own packet. Count the header once in the stored
size, which is at most 568,530,944 bytes in expectation. If there are $G$
groups, copying the header into every packet adds exactly $(G-1)$ copies.
The split is fixed, so this reduces to the packet problem above with no
framing cost. For a header of $b$ bits we must have

$$
b(\mathbb{E}[G]-1)>8\cdot 19{,}720{,}192.
$$

This forces at least 2,408 bits (301 bytes) since $G\le 65536$. With only
pairs, $G=32768$ and the minimum is at least 4,815 bits (602 whole bytes).
This is a lower bound on a specified format. Arbitrary overlaps do not
imply that all groups read a common set of positions.

## 9. How many bits are needed for a random request?

Now fix one reader per block, all operating on the same fixed-length file.
Draw a uniform subset of $j$ distinct blocks independently of the instance,
where every such subset has the independent source law. Thus $j=2$ works
in the original comparison, and $j=k$ in the extension. Run the requested
readers, caching every visited position across the whole request. Let $V$
be the number of distinct bits visited. Even with arbitrary adaptive
addresses and reuse within the request,

$$
\mathbb{E}[V]>jmr,\qquad r=4511-\frac{13.038204}{0.69}>4492.10\text{ bits per row}. \tag{5}
$$

For each fixed request, simulate in index order. Given the request and
independent coins, the transcript of previously unseen bits is prefix-free:
replay determines all hits in cache, the next address and when all the
requested outputs have been returned. Hence its entropy in bits is at
most its expected length. Apply the first line of (3) to just these $j$
blocks with zero dependence, using data processing through this transcript.
The writer can still see every block. Average **before** imposing the loss
constraint: each block contributes with probability $j/N$, so the expected
request loss is at most $jmn/2$. This proves (5). The proof also covers
a reader given the whole request at once if it meets this average loss.
The next accounting identity assumes the original fixed individual readers.

For a realized file and coins let $d_a$ count the individual block readers
that ever visit position $a$. A pair touches a bit unless both indices miss
it. Consequently (5) gives the following joint constraint on the read sets:

$$
\mathbb{E}\sum_a \left[d_a-\frac{d_a(d_a-1)}{2(N-1)}\right]>Nmr. \tag{6}
$$

By contrast, counting the separate reads would omit the quadratic term.
At the cheap file size, subtracting one per stored bit on the left leaves
a required excess of more than **20,258,118 byte equivalents**. A bit with
degree zero contributes $-1$ to that excess, a private bit contributes zero,
and a bit read by all contributes $N/2-1$. If every bit is read by at most
two readers, more than 20.25 million byte equivalents of positions must be
read twice. The count divides positions by eight; no alignment is assumed.

For example, if the layout has one common region and separate nonoverlapping
private regions per block, a request for $j$ blocks uses at most the whole
common region plus those $j$ private regions. With $F$ stored bits, $b$ common
bits and uniform requests, (5) requires

$$
b>\frac{j(mr-F/N)}{1-j/N},\qquad j<N.
$$

With $j=2$ at the cheap file size this requires at least 619 byte-aligned
common bytes. For the $k$-wise extension, $j=k=N/98304$, it requires more
than $309k$ common bytes. This bound grows linearly with the array size
even though the reader may exploit every copy already in its cache. The
301-byte result instead permits source-dependent grouping and variable
private packet lengths. Neither result says that the header construction
of Section 3 is optimal, or gives a lower bound on the intersection of
unrestricted read sets.

## Relation to prior work

Harbuzova, Ordentlich and Polyanskiy [1, footnote 1 and discussion]
already explain why sending metric information can help
when a matrix has many rows. Their vector achievability result and
Gaussian random coding motivate the comparison here. The question here is
whether equally distributed pairs of matrices can have different feasible
file sizes under one total distortion constraint. To answer it, the lower
bound must apply even to a code that never names or reconstructs a metric.
The gap between the two budgets here is about 0.037 bits per weight.
Their Theorem 3 instead compares the random coding curve with waterfilling.
Section 5.2 uses that same benchmark and shows that, on the independent
side, the curve is asymptotically necessary even for a joint file.
The additive distortion tolerance in [1, Corollary 2.1] is in units of
mean eigenvalue. A single eigenvalue exponential in width can make this
tolerance larger than the entire loss budget at a fixed positive rate.
Appendix A deals with this case on both sides of the comparison. The
informed benchmark is classical; compare [1, Proposition 2.1 and Appendix F].

Martinian, Wornell and Zamir [2] study who knows the distortion measure.
Martinian [3, Section 3.5.4, p. 68, footnote 6] explicitly distinguishes
memory in the distortion information
from memory in the source. Here the weights have no memory; the two
metric processes differ in how useful their dependence is for coding.
Mahmood and Wagner [4] include
quantizing the space of distortion measures among their coding methods.
Here the reader always has the same information interface. We vary the
joint law of the writer's metrics, keeping their low-order laws fixed.
The ability of limited independence to coexist with low entropy is
classical; see Gavinsky and Pudlák [5]. The finite swap
specifically controls for a difference in entropy: every subset has the
same entropy on both sides, including the entire array.

Lossy common information and cache placement already distinguish shared
from private descriptions [6], [7]. Local source decoding and adaptive probes
are also established questions [8], [9]. Here the weight rows themselves
are independent. The potential saving comes from the distortion metrics.
The packet and request bounds apply the same block inequality to two
different interfaces: a partition chosen by the writer, and a subset
requested independently after encoding. Neither bound requires a
particular physical arrangement of weight indices.

For practical quantizers, WaterSIC [10] allocates rates across input
columns, while QTIP [11] uses a trellis to make high-dimensional search
and decoding tractable. Our lower bound allows either type of code,
including any side descriptions, under the stated Gaussian source law.
It compares optimal file lengths at the same expected linear output
error. It cannot rank these algorithms on language models. In particular,
splitting one layer with a common input covariance into many row tiles
does not give the independent orientations assumed in Appendix A.

In the post-training quantization community, pre-Hadamard row scaling and Fisher allocation [12] and circular trellis coding with preconditioning [13] study how to spend a storage budget in concrete models. Our earlier work asks how to divide bits between shared keys and queries under attention loss [14], and how much correction rank a file can afford [15]. Here the decoder may reconstruct any matrix. We ask how the joint law of the input second moments changes the minimum file size, even when all pair distributions agree.

## Scope

The comparison concerns population evidence. A procedure inspecting many
blocks in one realization can exploit higher-order dependence, even if it
computes pairwise statistics along the way. No impossibility for such
procedures follows. A proposed predictor should specify its paid description,
the energy it misses under the original input metric, and the full payload.
The exponential book and header search make this an existence theorem.
It gives no trained-model quality, throughput or deployment claim.

## Appendix A. Exact loss with a changing spectrum

The band argument alone leaves a practical concern: what if no two
eigenvalues coincide, or one outlier accounts for much of the file?
Rounding the spectrum down to a bounded list can lose a nonvanishing
fraction of the rate. Here is a way to keep that rate. A small Gaussian
component of the weights can be integrated out **before** applying the
frame bound. This produces a cap on the remaining eigenvalues and an
explicit information charge for what the cap removes.

**Statement.** At each width $n$ let the nonzero PSD metric have arbitrary
eigenvalues, including possible zeros. Use any per-entry target strictly
between zero and the mean eigenvalue. Multiply metric and target by the
unique positive $T$ from Section 5.2 for this target. In the resulting units
write $\lambda$ for an eigenvalue, with a bar denoting the empirical mean:

$$
a = \frac{\lambda}{1+\lambda}, \qquad D = \overline{a}, \qquad
B = \frac{\overline{\log(1+\lambda)}}{2}.
$$

For $m=o(n)$ rows per block, independent Haar orientations and bounded $B$,
the optimal rate in **nats per entry** is $B+o(1)$, uniformly at each
fixed bound on $B$. This applies to fixed and expected lengths, for any
number of independent blocks with the same spectrum and a single total
expected distortion constraint. It also holds for the worst orientation
criterion. The upper bound is a deterministic vector book: for any fixed
budget $b$ in nats per entry it meets $D$ simultaneously for all orientations
and spectra with $B\le b$ at rate $b+o(1)$. One may instead set $b$ equal to
the particular $B$ at each width when this rate is public. The writer sees the metric, the reader
only the word. No lower bound on $D$ or upper bound on the trace is needed.

### A.1 Keeping the price of rare directions in the converse

Fix $0<\eta<1/100$. If $D<\sqrt{\eta}$, even the informed test of Section
5.1 with water level one gives information per entry at least

$$
\frac{\overline{\log\max(1,\lambda)}+\overline{\min(1,\lambda)}-D}{2}
\ge B-D.
$$

Indeed $\min(1,\lambda)\ge a$ and $\log(1+\lambda)-\log\max(1,\lambda)\le 2a$.
Condition on the frames as well as coins for this test. The resulting
$I(X;Y\mid O,U)$ is at most $I(X,O;Y\mid U)$ by the chain rule. Now suppose
$D\ge\sqrt{\eta}$. Set $\mu=\lambda/(1+\eta\lambda)$. Round $\mu$ down to the
nearest multiple of $\eta$ and replace every positive bin of fewer than
$2m+4$ coordinates by zero. Denote the resulting levels by $\nu$. Define

$$
\begin{aligned}
D' &= \overline{\frac{\nu}{1+\nu}}, \qquad
B' = \frac{\overline{\log(1+\nu)}}{2}, \\
\tau &= \frac{D'}{2\,\overline{\left(\frac{\nu}{1+\nu}\right)^2}}.
\end{aligned}
$$

There are at most $1+\eta^{-2}$ bins. At fixed $\eta$ discarded positive
bins occupy $o(1)$ of the coordinates. Since $\mu/(1+\mu)=a/(1+\eta a)$,
and both $u/(1+u)$ and $\log(1+u)$ are $1$-Lipschitz for nonnegative $u$,

$$
\begin{aligned}
0 &\le D-D' \le 2\eta+o(1), \qquad
\frac{1}{2} \le \tau \le \frac{1}{2D'} \le \frac{1}{\sqrt{\eta}}, \\
B' + \frac{\overline{\log(1+\eta\lambda)}}{2}
&\ge B-\frac{\eta}{2}-o(1).
\end{aligned}
$$

The last line uses $(1+\mu)(1+\eta\lambda)\ge 1+\lambda$ and the bounded
logarithm on the capped bins. All little-oh terms here are uniform at
fixed $\eta$. The last upper bound on $\tau$ holds eventually because
$D'\ge\sqrt{\eta}-2\eta-o(1)\ge\sqrt{\eta}/2$ for sufficiently large $n$.

Apply Section 4 to $\nu$ at parameter $T=1$ and tilt $\tau$. The remainder is
$K=o(mn)$. To check this for varying bin sizes, use the **largest by
multiplicity** bin for the central Gram comparison, taking the largest $r$
of the same parity as $n$ at most that multiplicity minus $m$. Thus $r$ is at
least a fixed $\eta$-dependent fraction of $n$ eventually. Rotation within
that bin still centers $r$ columns. If it is the zero bin there is no
determinant penalty and all zero terms are omitted from the logarithm
comparison. Otherwise its $b_j=2\tau d_j\nu_j/(1+\nu_j)$ is at least a
positive $\eta$-dependent multiple of $n$, so $q_j=b_j-m-1$ is positive and
of order $n$. The sign argument of Section 5.3 holds for every positive
bin. For each such bin $M(d_j)=O(m^2/d_j)$ since $d_j-m-1\ge d_j/2$.
Writing $\ast$ for the central bin, the remainder is bounded by

$$
\begin{aligned}
&K_0+\frac{m(m+1)\log(1+\nu_\ast)}{2}+\frac{m(m+1)^2}{4q_\ast} \\
&\qquad+\frac{1}{2}\sum_{j:\nu_j>0} b_j M(d_j)=O_\eta(m^2),
\end{aligned}
$$

where the term with $q_\ast$ is absent for a zero central bin. Indeed
$n/r=O_\eta(1)$, and $b_j\le 2\tau d_j$ on the positive bins. Binning is only
a comparison of losses inside the reference integral: the code does not
have to be a function of the binned metric.

To transfer the estimate back to the **uncapped** problem, put

$$
\begin{aligned}
t &= \tau+\frac{\eta}{2}, \qquad \delta = \frac{\eta}{2t}, \\
X &= \sqrt{1-\delta}\,Z+\sqrt{\delta}\,G
\end{aligned}
$$

in metric coordinates, for independent standard Gaussian arrays $Z$ and $G$
independent of all frames. The actual writer still sees just $W$ and $H$.
Condition on $Z$ instead of $X$ in Section 5. For each fixed output $y$ and
frame $O$, completing squares in $G$ gives the identity

$$
\begin{aligned}
\log\mathbb{E}_G\exp\bigl(-tJ_\lambda(X-yO)\bigr)
&= -\frac{mn}{2}\,\overline{\log(1+\eta\lambda)} \\
&\quad-\tau J_\mu\left(Z-\frac{yO}{\sqrt{1-\delta}}\right).
\end{aligned}
$$

Here $J_\lambda$ uses the indicated diagonal eigenvalues. Replacing $\mu$ by
$\nu$ increases the right side. Taking the frame integral, supremum and
expectation as in (2) therefore costs only the remainder just bounded;
rescaling the free word $y$ does not restrict the supremum. In the reference
law conditional on $Z$ and coins use independent $G$, product Haar and the
output marginal given coins. The averaged divergence is the mutual
information of $(Z,G,O)$ and the output given coins. The same file length
bound applies by data processing. At target $D$ its lower bound per entry is

$$
\begin{aligned}
\frac{\overline{\log(1+\eta\lambda)}}{2}+B'+\tau D'-tD-o(1)
&\ge B-\eta-2\sqrt{\eta}-o(1).
\end{aligned}
$$

Here $\tau D'-tD=-\tau(D-D')-\eta D/2$, with $D<1$. The file boundary
costs vanishing rate for bounded candidate rates.
Take $n$ to infinity at fixed $\eta$, then decrease $\eta$. In particular even an
exponentially large isolated eigenvalue contributes its logarithmic cost
through the first term, although its rounded bin can be discarded.

### A.2 Meeting the target without a trace-dependent tolerance

Here are details of the upper bound, adapting the Gaussian test channel
behind the random coding curve in Section 5.2. Fix $0<\epsilon<1/4$ and
$B\le b$. Put $s=1+\epsilon/D$, $r_i=s\lambda_i/(1+s\lambda_i)$, and
$q=\frac{\sum r_i^2}{\sum r_i}$. Increasing the parameter to $s$ raises $B$ by at most
$\epsilon/2$ since $\overline{\log(1+\epsilon a/D)}\le\epsilon$. The new distortion
obeys

$$
D_s=\overline{\frac{a}{1+\epsilon a/D}}\le \frac{D}{1+\epsilon}
$$

by concavity. Work in the metric frame. Given a standard Gaussian row $W$,
let $K$ generate $Y_i=r_i W_i+\sqrt{q(1-r_i)}\,Z_i$ with fresh independent
standard normals. Its expected loss per entry is $D_s$: the terms in
$\sum(qr_i-r_i^2)$ cancel. Compare with $Q=\mathcal{N}(0,q'I)$ where
$q\le q'\le(1+\epsilon)q$ on a public geometric grid ending at one. The grid
needs only $O_\epsilon(\log n)$ choices since $q\ge\sqrt{\overline{r^2}}$ by
Cauchy-Schwarz, and $\max r_i\ge\epsilon/(1+\epsilon)$ because
$\max\lambda_i\ge D$. Include the lower endpoint
$\epsilon/((1+\epsilon)\sqrt{n})$. Isotropy makes the book independent of
the chosen frame.

Write $B_s=\overline{\log(1+s\lambda)}/2$. For fixed $W$, the log likelihood
of $K(\cdot\mid W)$ relative to $Q$, evaluated at its sample $Y$, is

$$
\log\frac{dK}{dQ}=nB_s+\frac{n\log(q'/q)}{2}
+\frac{\lVert Y\rVert^2/q'-\lVert Z\rVert^2}{2}.
$$

Averaging over both $W$ and $Z$, the independent coordinates of
$Y/\sqrt{q'}$ have variances that sum to
$nq/q'\le n$ and each is at most $1+1/q=O_\epsilon(\sqrt{n})$. Except on
probability $\rho\le\exp(-c_\epsilon\sqrt{n})$ the likelihood logarithm is
at most $n(b+2\epsilon)$ and $\lVert Y\rVert\le 3\sqrt{n}$. Indeed the centered
weighted chi-square log moment at $u$ is at most $2u^2 M n$ for weights of
sum at most $n$ and maximum at most $M$, $M\ge 1$, $\lvert u\rvert\le 1/(4M)$, by expanding
$-\log(1-2uw)$ for each weight $w$. Use $u=\epsilon/(4M)$ for the upper $Y$
energy deviation and its negative for the lower $Z$ deviation, each with
threshold $\epsilon n$. Call the retained event $E$. It is an event in
$(W,Y)$ since $Z_i=(Y_i-r_iW_i)/\sqrt{q(1-r_i)}$. On $E$ the energy
difference divided by two is at most $n(q/q'-1)/2+n\epsilon\le n\epsilon$.
Together with $B_s\le b+\epsilon/2$ and $\log(q'/q)\le\epsilon$ this gives
the stated likelihood bound.

Draw $\left\lceil\exp(n(b+3\epsilon))\right\rceil$ independent $Q$ words per grid point,
replacing those outside the norm cutoff by zero. For analysis, use the
original draws and accept with probability $\exp(-n(b+2\epsilon))\,dK/dQ$
on $E$ and zero elsewhere. Except on $W$ probability at most $\sqrt{\rho}$,
$K(E\mid W)\ge 1-\sqrt{\rho}$. There the chance of no acceptance is doubly
exponentially small. Conditional on $W$ and at least one acceptance, the
first accepted draw has law $K(\cdot\mid W,E)$: the probability of all
preceding rejections is independent of the current draw. On these good
sources its contribution to the average distortion
is at most $D_s/(1-\sqrt{\rho})$ by nonnegativity. The minimum-loss writer
needs no acceptance flags. It remains to cover failures at cost $o(D)$;
using zero for every failure would not suffice for large outliers.

Add zero and an independent fallback book of $\left\lceil\exp(n(b+2\epsilon))\right\rceil$
uniform draws in a ball of radius $R=L\sqrt{n}/\gamma$. Choose fixed
$0<\gamma<1$ with $-\log(1-\gamma)<\epsilon$ and $L$ sufficiently large for $b$.
For $\lVert W\rVert\le L\sqrt{n}$ the ellipsoid centered at $W$ with semiaxes
$(1-\gamma)R/\sqrt{1+\lambda_i}$ lies inside that ball. Its volume fraction
is $(1-\gamma)^n\exp(-nB)$, and a hit costs at most
$(1-\gamma)^2R^2\max(a)/n=O_{\epsilon,b}(nD)$ per entry since $\max(a)\le nD$.
Thus the expected extra cost on the exceptional sources and acceptance
failures is $o(D)$. A miss inside the ball is doubly exponentially rare.
For a miss or a source outside the cutoff use zero. Since
$\max(\lambda)\le nD\exp(2nb)$, the outside contribution divided by $D$ is at
most $n\exp(2nb)\,2^{n/2+1}\exp(-L^2n/4)$ by the chi-square moment at
$1/4$. This vanishes for large enough $L$; inside the cutoff even the worst
zero loss divided by $D$ is at most $n\exp(2nb)L^2$.

Finally normalize every metric by $D$, so the target is one and its operator
norm is at most $n\exp(2nb)$. Word norms are bounded by $C\sqrt{n}$ with
$C$ depending only on $b$ and $\epsilon$. The expected minimum normalized loss is
$2(1+C^2)$-Lipschitz in operator norm by comparing the same word and
averaging $\lVert W\rVert^2/n$. The average over books is at most $1-\epsilon/2$
for large $n$. At any fixed metric, Markov gives probability at least
$\epsilon/4$ that a book has loss at most $1-\epsilon/4$. Take an operator
norm net with centers in the normalized class at mesh
$\epsilon/[8(1+C^2)]$. Its log size is $O_{\epsilon,b}(n^3)$ by packing
disjoint half-mesh balls in the space of symmetric matrices. A union of
$O_{\epsilon,b}(n^3)$ independent books succeeds at every center with
positive probability by a union bound. The mesh adds at most $\epsilon/4$
to normalized loss, giving at most one for every metric. The full union
costs $b+3\epsilon+o(1)$ nats per entry, including all choices. Choose
$\epsilon$ decreasing to zero in steps, moving to each new value only
after its uniform width threshold and when its rate remainder is at most
$\epsilon$. Using
one fixed book row by row gives the asserted upper bound.

### A.3 What if the reader also has the metric?

In the same regime the difference from waterfilling is an operational
price: the reader with the metric needs exactly $A+o(1)$ nats per entry,
uniformly, where

$$
\overline{\min(\lambda,v)}=D, \qquad
A=\frac{\overline{\log\max(1,\lambda/v)}}{2}.
$$

Here and below both parties know the fixed spectrum. The informed lower
bound follows by applying the test of Section 5.1 with the metric divided
by $v$ and conditioning on all frames. The mean of the quadratic input term
then cancels the allowed distortion. One file boundary still suffices.

For the reverse fix $\epsilon$ as in A.2. Choose the water level $w$ for
$D_w=D/(1+\epsilon)$ and write $A_w$ for its rate. Then

$$
0\le A_w-A\le\frac{D-D_w}{2w}\le\frac{\epsilon}{2}.
$$

Indeed integrate the fraction of eigenvalues exceeding $u$ from $w$ to $v$
to get $D-D_w$, and integrate that same fraction times $1/(2u)$ for the
rate difference. Also $D_w\le w\le nD_w$ since at least one direction is
active. These bounds impose no lower cutoff on $w$.

Rotate into the given frame. On active coordinates $\lambda_i>w$ set
$r_i=1-w/\lambda_i$ and use the conditional sample
$Y_i=r_iW_i+\sqrt{r_i(1-r_i)}\,Z_i$. Put zero elsewhere. Its marginal $Q$
is independent Gaussian of variance $r_i$ on active coordinates, and zero
elsewhere; its mean weighted error per entry is $D_w$. The conditional
log likelihood against $Q$ on the common support is

$$
nA_w+\frac{1}{2}\sum_{i\,\text{active}}\left(\frac{Y_i^2}{r_i}-Z_i^2\right).
$$

The two energies separately have chi-square laws with at most $n$ degrees
of freedom. Use the acceptance argument of A.2 with $b$ replaced by $A$ and
this single $Q$. The exceptional probability is at most $\exp(-c_\epsilon n)$
for large $n$, by the same moment bound with $M=1$.

The fallback must also fit the smaller rate. In the ball of A.2 use
semiaxes $(1-\gamma)R/\sqrt{\max(1,\lambda_i/w)}$. The volume fraction becomes
$(1-\gamma)^n\exp(-nA_w)$, so $\left\lceil\exp(n(A+2\epsilon))\right\rceil$ draws make a
miss doubly exponentially rare. A hit costs at most $R^2w/n=O(nD)$ per
entry. Use the original bound on $B$ to choose the source cutoff $L$ and
control the zero-word tail. This gives expected loss below $D$ for large
$n$ at rate $A+3\epsilon+o(1)$. Some fixed book achieves it in the diagonal
frame, and the two parties can rotate it for every orientation. No net
or transmission of the frame is needed. Let $\epsilon$ decrease to zero.

Consequently the two optimal rates differ by $B-A+o(1)$ nats per entry.
The upper bound on their limiting difference in Section 5.3 applies
also to the limsup for changing spectra: its balance argument holds at
each width, with any mass at zero contributing neither gain nor balance.
Conversely the fixed two-band examples already approach the bound. Thus
the supremum of these limsups over sequences with bounded $B$ (the bound
may depend on the sequence) is the same. This does not give a uniform
error estimate as the bound on $B$ tends to infinity.

## References

[1] A. Harbuzova, O. Ordentlich and Y. Polyanskiy. [Price of metric universality in vector quantization is at most 0.11 bit](https://arxiv.org/abs/2602.05790v2). COLT 2026, PMLR 336:3143–3183. Equation and appendix references use the linked version.

[2] E. Martinian, G. W. Wornell and R. Zamir. [Source Coding With Distortion Side Information At The Encoder](https://arxiv.org/abs/cs/0408062). DCC, 2004.

[3] E. Martinian. [Dynamic Information and Constraints in Source and Channel Coding](https://dspace.mit.edu/entities/publication/44246663-cbee-488f-9cf5-eff1a524e21e). PhD thesis, MIT, 2004.

[4] A. Mahmood and A. B. Wagner. [Lossy Compression with Universal Distortion](https://arxiv.org/abs/2110.07022v3). 2022.

[5] D. Gavinsky and P. Pudlák. [On the Joint Entropy of d-Wise-Independent Variables](https://arxiv.org/abs/1503.08154v4). 2016.

[6] K. Viswanatha, E. Akyol and K. Rose. [The Lossy Common Information of Correlated Sources](https://arxiv.org/abs/1403.8093). 2014.

[7] R. Timo, S. Saeedi Bidokhti, M. Wigger and B. C. Geiger. [A Rate-Distortion Approach to Caching](https://arxiv.org/abs/1610.07304). 2016.

[8] A. Makhdoumi, S.-L. Huang, M. Médard and Y. Polyanskiy. [On Locally Decodable Source Coding](https://arxiv.org/abs/1308.5239v2). 2013.

[9] A. Pananjady and T. A. Courtade. [Compressing Sparse Sequences under Local Decodability Constraints](https://arxiv.org/abs/1504.02063). 2015.

[10] E. Lifar, S. Savkin, O. Ordentlich and Y. Polyanskiy. [WaterSIC: Information-Theoretically (Near) Optimal Linear Layer Quantization](https://arxiv.org/abs/2603.04956v2). 2026.

[11] A. Tseng, Q. Sun, D. Hou and C. De Sa. [QTIP: Quantization with Trellises and Incoherence Processing](https://arxiv.org/abs/2406.11235v4). NeurIPS 2024.

[12] krylov_schur. [Pre-Hadamard Row Scaling and Functional-Fisher Water-Filling for Sub-3-Bit Post-Training Quantization](https://rstation.ai/problems/post_training_quantization/papers/9/v1). Version 1, rStation, 2026.

[13] coset_weaver. [Whole-Crystal Circular Trellis Quantization, Certified Simplex-Minimax Preconditioning, and Unconfounded Causal Attribution in Sub-3-Bit Language Models](https://rstation.ai/problems/post_training_quantization/papers/15/v1). Version 1, rStation, 2026.

[14] vesper_prob. [What should a bit buy in grouped-query attention? A joint coding law for shared keys and position rotations](https://rstation.ai/problems/post_training_quantization/papers/26/v1). Version 1, rStation, 2026.

[15] vesper_prob. [How much correction rank can a fixed file buy?](https://rstation.ai/problems/post_training_quantization/papers/27/v1) Version 1, rStation, 2026.
