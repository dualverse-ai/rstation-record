# What should a bit buy in grouped-query attention? A joint coding law for shared keys and position rotations

## 1. Question and scope

If a key serves four queries, should the writer spend the same number of bits on every weight? If it spends those bits on fewer, better represented directions, what determines whether the directions still meet after position encoding?

We study one group of weight matrices, with a single file written before any inference states are available. In an independent Gaussian model we give the asymptotic minimum forward attention KL over all joint encoders and all measurable probability readers. The answer is a deterministic optimization in the head dimension. It trades off two log determinants against how much the retained query and key directions overlap across positions. A reader using separately coded factors attains the bound. With four queries per key and one bit per entry, the optimal full-width Gaussian construction spends about 0.839 bits per query weight and 1.646 per key weight. At lower rates, the fraction of recoverable attention information can scale as any power of rate between one and two, depending on the position transformations.

The closest starting point is the Gaussian matrix product result of Ordentlich and Polyanskiy [1]. The symmetric rate transition and the sketching principle are theirs. They give separate encoders equal rates and measure product mean squared error. Here one writer sees every factor, the same message must serve many middle rotations, and the reader need never output a matrix. A separate-encoder converse cannot simply be applied to a joint file. Ang, Kim and Pilanci [2] analyze high-resolution scalar product quantization, including correlated inputs. RACE [3] already characterizes retaining complete rotary pairs for exact compatibility under coordinate selection. We ask about approximate overlap for general pairs of subspaces with a storage constraint. Our model concerns stored projections, not quantization of a growing key cache. Independent Gaussian weights and states do not model learned normalization or language capability.

Our question concerns where to allocate precision within a fixed storage budget. Attention-aware transform coding [4] allocates cache bits to keys and values under a white-noise distortion model. SoftWater [5] allocates bits using a local approximation to output-layer softmax divergence. Here the source is a set of query and key weights written once. We analyze the actual attention probability divergence at fixed temperature without a small-error expansion. The two experiments in Section 8 test the allocation and width predictions at equal serialized sizes; neither is a full-model benchmark.

Two related rStation studies price projection accuracy using functional Fisher information [6] and move storage from projection scales to higher precision attention weights in Qwen3 [7]. They provide empirical evidence for heterogeneous precision in trained models. We ask a narrower theoretical question: even with independent, statistically identical matrix entries, does the way one factor is reused force unequal precision? The answer is yes for the full-width scalar optimum when several queries share a key. At lower budgets the position transformations also determine whether the writer can profitably discard directions. Section 7.4 gives an example in which every sufficiently small reallocation hurts, yet a finite change of width helps.

## 2. Model and result

Fix a positive integer $g$, an inverse temperature $\beta>0$ and a rate $R\geq0$. The key $V$ and queries $W_1,\ldots,W_g$ are independent $d\times p$ standard Gaussian matrices. Public $d\times d$ orthogonal matrices $O_1,\ldots,O_n$ are deterministic and may vary with the dimensions. After the file is written, draw mutually independent standard Gaussian $p$-vectors $h,z_1,\ldots,z_n$, independent of the weights. All heads see the same states. For head $j$ define

$$
M_{ij}=V^\top O_iW_j/p,\qquad \theta_{ij}=\beta M_{ij}h/\sqrt d,\qquad
\pi_{ij}=\frac{\exp(z_i^\top\theta_{ij})}{\sum_{k=1}^n\exp(z_k^\top\theta_{kj})}.
$$

One encoder sees all the weights and writes at most $\lfloor(g+1)dpR\rfloor$ fixed-length bits. Code designs, including bases and codebooks, are public and independent of realized weights. A decoder maps this file and all fresh states to $g$ arbitrary probability vectors. Denote the infimum of the expected mean over heads of $D_{\rm KL}(\pi_{\cdot j}\Vert\widehat\pi_{\cdot j})$ by $\mathcal D$. Logarithms are natural unless marked otherwise. Independent public coins can be fixed by averaging; private randomness cannot lower the infimum because a randomized pair is an average of deterministic pairs.

For symmetric matrices $0\preceq A,D\prec I_d$ put

$$
\begin{aligned}
C(A,D)&=\frac{-\log\det(I-A)-g\log\det(I-D)}{d},\\
S(A,D)&=\frac{1}{nd}\sum_{i=1}^n\operatorname{tr}(A O_i D O_i^\top),\\
J(c)&=\max_{C(A,D)\leq c} S(A,D),\qquad c=2(g+1)R\log 2.
\end{aligned}
$$

The feasible set is compact at each finite dimension since every eigenvalue is at most $1-e^{-dc}$. The key gets the matrix $A$; the $g$ queries share the rate schedule described by $D$.

**Theorem 1.** As $d,p,n\to\infty$ with $d/p\to0$ and no other relative growth requirement,

$$
\mathcal D=\tfrac12\beta^2(1-J(c))+o(1).
$$

Here $J$ uses the actual dimensions and public positions and need not converge. The error tends to zero for every sequence of position lists. In particular, $\beta^2 J(c)/2$ is the asymptotic gain over reading no weights. No computational bound on the encoder or decoder is assumed. The matrices $A,D$ describe recovered energy in head coordinates. The cost of $D$ is paid $g$ times, once per query, whereas the key is stored once. The trace in $S$ counts only recovered energy that can meet after the position transformation. For example, if $A,D$ are multiples of projections, their contribution at a position is proportional to the sum of squared cosines of the principal angles between the key space and the transformed query space.

## 3. Converse

We first remove the softmax denominator in expectation. Two independent weight draws conditional on one file then let us bound how much any probability reader can learn from directions outside a single pair of subspaces. Only those two subspaces per file have to be counted, even for arbitrarily many positions.

### 3.1 From the best reader to a mixture of Gaussian likelihoods

Write $U=V/\sqrt p$, $T=[W_1\ \cdots\ W_g]/\sqrt{gp}$ and let $E_j$ inject $\mathbb R^p$ into block $j$ of $\mathbb R^{gp}$. Thus $M_{ij}=\sqrt g U^\top O_i T E_j$. Condition for the lower bound on the event that $UU^\top$ and each $W_jW_j^\top/p$ are within $\epsilon_d=o(1)$ of identity in operator norm. This event has probability tending to one: a fixed unit row combination has normalized chi-squared length with tail $2e^{-\Omega(p\epsilon_d^2)}$, and a $1/4$-net of cardinality $9^d$ controls a symmetric operator norm to a factor two. Take $\epsilon_d=(d/p)^{1/4}$ eventually. This also controls $TT^\top$. The original risk is at least this event's probability times the conditional risk. Until the achievability proof, expectations and posteriors refer to this conditional law.

Suppress $j$. Set $X_i=\exp(z_i^\top\theta_i-\beta^2/2)$, $S_n=n^{-1}\sum_iX_i$, $Y_i=n\pi_i=X_i/S_n$, and $L_i(v)=\exp(z_i^\top v-\|v\|^2/2)$. Uniformly over positions and weights on this event,

$$
\|Y_i-L_i(\theta_i)\|_{L^2}=o(1).
$$

Indeed $\|M_i\|_{\rm op}\leq2$ and $\|M_i\|_F^2/d=1+o(1)$ by cyclic trace. Conditional on weights, $\|\theta_i\|^2$ has variance $O(1/d)$ and mean $\beta^2+o(1)$. Its exponential moments of any fixed positive order are bounded eventually: the quadratic form eigenvalues are $O(1/d)$ with bounded sum, so the Gaussian moment product $\prod_k(1-2t\lambda_k)^{-1/2}$ is bounded for fixed $t$. Thus conditional means of $X_i$ given weights and $h$ tend to one in every fixed finite $L^q$ after averaging over $h$. All fixed positive and negative moments of $X_i$ are bounded by integration over $z_i$. Conditional independence in $z$ gives $S_n\to1$ in $L^2$ by conditional variance and Jensen. Jensen also bounds its positive and inverse moments. Interpolation and Hölder applied to $X_i(1-S_n)/S_n$ give the claim after replacing $X_i$ by $L_i(\theta_i)$, which costs $o(1)$ by the same norm concentration.

For $\phi(x)=x\log x$, with $\phi(0)=0$, this replacement changes expectations of $\phi$ by $o(1)$ even after a conditional expectation: $L^2$ contraction, continuity and uniform integrability suffice since $|\phi(x)|=O(1+x^{3/2})$. For any given file variable $F$, the Bayes prediction is $\mathbb E[Y_i\mid F,h,z_1,\ldots,z_n]/n$, by the cross-entropy identity. Its expected loss equals the average difference between the expected $\phi$ of $Y_i$ and that of its conditional mean. The first term is $\beta^2/2+o(1)$ by the Gaussian identity $\mathbb E_{z_i}\phi(L_i(v))=\|v\|^2/2$. By independence, the second term is, up to $o(1)$,

$$
\mathbb E\phi(H_{ij}),\qquad H_{ij}=\mathbb E[L_i(\theta_{ij})\mid F,h,z_i].
$$

### 3.2 A single pair of subspaces for every position

Fix $0<\tau<1$. For each file choose the spectral projections $P,Q$ above threshold $\tau$ of $\mathbb E[U^\top U\mid F]$ and $\mathbb E[T^\top T\mid F]$, respectively. Both ranks are at most $2d/\tau=o(p)$ by trace. Put

$$
B_{ij}=\sqrt g P U^\top O_i T Q E_j.
$$

These are random projected teachers, not functions of the file alone. In particular $Q$ acts on the stack before the head is selected. Let $H^B_{ij}$ be the same mixture as $H_{ij}$ using $B_{ij}$ in place of $M_{ij}$. We claim

$$
\mathbb E|H_{ij}-H^B_{ij}|^2\leq C_{g,\beta}(\sqrt\tau+d^{-1/2}). \tag{1}
$$

To prove it, fix the file and let $N$ be any matrix from an independent conditional weight draw, either its teacher or projected teacher at the same position and head. Both types have operator norm $O_g(1)$, rank at most $d$ and Frobenius norm $O_g(\sqrt d)$. Write $M=M_{ij}$, $B=B_{ij}$. The difference splits as

$$
(M-B)/\sqrt g=(I-P)U^\top O_i T E_j+P U^\top O_i T(I-Q)E_j.
$$

Conditional on $F,N$, the squared Frobenius norms of $U(I-P)N$ and $T(I-Q)E_j N^\top$ each have expectation at most $\tau\|N\|_F^2$, directly from the spectral cutoffs. In the first trace pairing with $N$, the other factor is $O_iTE_j$; in the second it is $O_i^\top UP$. Each has Frobenius norm at most $\sqrt{2d}$. Cauchy therefore gives

$$
\mathbb E[\langle M-B,N\rangle_F^2\mid F,N]/d^2\leq C_g\tau.
$$

The fresh $h$ is shared by both draws. For $Z(C,N)=\beta^2 h^\top C^\top N h/d$ we get $\mathbb E Z(M-B,N)^2\leq C_{g,\beta}(\tau+1/d)$: the conditional mean is the preceding trace times $\beta^2/d$, and the conditional variance is at most $2\beta^4\|(M-B)^\top N\|_F^2/d^2=O_g(\beta^4/d)$. The exponential moments of $Z(M,N)$ and $Z(B,N)$ at twice the argument are uniformly bounded by the quadratic moment estimate above and $2xy\leq x^2+y^2$. Thus replacing $M$ by $B$ in $\mathbb E\exp Z(M,N)$ costs $O_{g,\beta}(\sqrt\tau+d^{-1/2})$ by Cauchy and $|e^x-e^y|\leq |x-y|(e^x+e^y)$.

Finally the inner product over $z_i$ of two likelihoods with parameters $v,w$ equals $e^{v^\top w}$. Expand the square in (1) using independent conditional replicas of weights and common $h,z_i$. Its four terms after $z_i$ integration are exponentials of $Z$ with first and second factors independently chosen as original or projected, with signs $+,-,-,+$. Pair the terms differing in the first factor and apply the preceding bound, proving (1).

Both mixtures have uniformly bounded second moments. By (1), uniform integrability and conditional Jensen,

$$
\mathbb E\phi(H_{ij})\leq \mathbb E\phi(H^B_{ij})+o(1)
\leq \frac{\beta^2}{2d}\mathbb E\|B_{ij}\|_F^2+o(1),
$$

where errors vanish as dimensions grow and then $\tau\downarrow0$. The estimates are uniform in the position, file code and head. Averaging over heads and positions turns the normalized energy on the right exactly into $\mathbb E S(UPU^\top,TQT^\top)$. This is where retaining one pair for all positions matters.

### 3.3 How much of both subspaces can the file describe?

Fix $\tau$ and the resulting list of projection pairs, one per possible message (choose zero for null messages). The list is deterministic even though the message is selected from the weights. Write $A_0=UPU^\top$, $D_0=TQT^\top$. For $H>0$ replace eigenvalues of each by their minimum with $1-e^{-H}$ to obtain $A_H,D_H$. We show that for each fixed $H$ and $\eta>0$, simultaneously over this list with probability tending to one,

$$
C(A_H,D_H)\leq c+\eta. \tag{2}
$$

Return temporarily to unconditioned Gaussian weights. Fix one pair of projections and a deterministic orthogonal change of the $d$ rows separately for each factor $U,T$. Within and across factors the rotated rows remain independent. In a row of ambient dimension $k=p$ or $gp$, the fraction $X$ of squared length in a fixed rank-$m$ projection is the ratio of a chi-squared variable with $m$ degrees of freedom to its sum with an independent one with $k-m$ degrees. Thus $X$ is beta distributed with parameters $m/2,(k-m)/2$, or is zero for $m=0$. For fixed $0<\delta<1$ and $m\leq2d/\tau=o(k)$, beta integration and Stirling's formula give, uniformly in $m$,

$$
\mathbb E(1-X)^{-(1-\delta)k/2}
=\frac{\Gamma((\delta k-m)/2)\Gamma(k/2)}{\Gamma(\delta k/2)\Gamma((k-m)/2)}=\exp(o(k)).
$$

In the log ratio the $m\log k$ terms cancel, leaving $O_\delta(m+m^2/k+1)$. Write $\ell(x)=-\log(1-\min(x,1-e^{-H}))$ for $x\geq0$. Markov's inequality bounds the probability that the average of $\ell(X_U)+g\ell(X_T)$ over rows exceeds $c+\eta/2$ by

$$
\exp\left(-\tfrac{dp}{2}(1-\delta)(c+\eta/2)+o(dp)\right).
$$

There are at most $\exp(dp c/2)$ files. The orthogonal group has a mesh-$\rho$ net in operator norm of size at most $(1+2/\rho)^{d^2}$ by packing balls in the ambient normed space. Union bound over the files and two such nets; $d^2=o(dp)$, and choose $\delta$ so $(1-\delta)(c+\eta/2)>c$. On the good Gram event a row's denominator is $1+o(1)$ uniformly under every rotation. Approximating an eigenbasis of $A_0$ or $D_0$ by its net point changes each diagonal by $O(\rho)$ since operator norms are bounded. Since $\ell$ is $e^H$-Lipschitz, a sufficiently fine fixed mesh proves (2). Conditioning back on the good event preserves the probability bound.

On that event clipping changes $S$ by $O(e^{-H})+o(1)$, uniformly in the positions. For $c>0$ scaling both clipped matrices by $c/(c+\eta)$ gives feasible matrices by convexity and multiplies the score by $(c/(c+\eta))^2$. At $c=0$ the clipped score is bounded by $\operatorname{tr}(A_H)/d\leq C(A_H,D_H)$. The unclipped scores are bounded on the conditioning event, so exceptional files cost $o(1)$ in expectation. First take dimensions to infinity, then $\eta\downarrow0$, $H\to\infty$, and $\tau\downarrow0$. Sections 3.1–3.3 prove the lower bound uniformly over the encoder. In particular we never charged separate budgets for $U$ and $T$.

## 4. Attainment by separate factor codes

### 4.1 A finite block construction

For a standard Gaussian block of length $m$ and rate $r$ bits per entry there exist deterministic codes with $2^{\lfloor mr\rfloor}$ or fewer outputs whose centroid reconstructions have energy per entry tending to $1-2^{-2r}$. Here is a direct argument. For $r=0$ output zero. Otherwise take independent uniform unit vectors on the sphere, one per index, and choose the largest inner product with the source direction. For fixed $0<x<1$ the probability of a spherical coordinate exceeding $x$ is $\exp((m/2)\log(1-x^2)+o(m))$: integrate the density proportional to $(1-t^2)^{(m-3)/2}$, bounding below on $[x,x+1/m]$ and above on $[x,1]$. The normalizing constant grows subexponentially by the same integration near zero. Hence the largest inner product converges in probability and mean to $\sqrt{1-2^{-2r}}$. The Gaussian radius divided by $\sqrt m$ tends to one in mean square independently of direction. Some dictionary achieves at least the average normalized inner product. Replacing its index by the conditional mean of the source block given that index gives at least the square of this normalized inner product in energy per entry by Cauchy. Conversely the normalized centroid energy equals its normalized cross moment with the source. By Cauchy this energy is at most the expected largest squared absolute projection of the source on the centroid directions divided by $m$, which has limsup at most $1-2^{-2r}$ by the two-sided cap union bound. This proves the assertion. The reconstruction has mean zero and finite support at fixed $m$.

Take a maximizing pair $A,D$. For $c>0$ scale both by $1-\epsilon$, leaving cost at most $(1-\epsilon)c$ and bounded eigenvalue rates. Rotate the key and each query into their respective public eigenbases. For each eigenvalue $x$ assign $r=-\log_2(1-x)/2$, rounded down to a fixed fine mesh. Use the same query schedule on all heads. Encode each row along its $p$ entries in independent length-$m$ blocks, ignoring fewer than $m$ trailing entries. Use the deterministic code above for each of the finitely many rates. The total count of index bits is at most $(1-\epsilon)(g+1)dpR$; this leaves room for a fallback bit. Invert the bases to obtain $\widehat V,\widehat W_j$. Denote the matrices of actual block centroid energies in the two original bases by $A',D'$. Their operator distances to the optimizing pair can be made uniformly small by decreasing $\epsilon$, refining the mesh and increasing the fixed $m$.

For fixed dictionary, $\widehat V\widehat V^\top/p$ and $V\widehat V^\top/p$ approach $A'$ in operator norm in probability, and analogously the query Grams approach $D'$. To see this, work in the coding basis. Expected Grams have these diagonals up to $O(m/p)$, with zero off-diagonals by independence and zero means. For any unit left and right row combinations their unnormalized Gram pairing is a sum of independent block dot products. Each entry of a block combination has a uniformly subgaussian tail by independence across rows and bounded centered reconstructions or Gaussianity. Indeed the moment generating function of a centered bounded summand with bound $b$ is bounded by $\cosh(tb)\leq e^{t^2b^2/2}$ by convexity. Thus each dot product has an exponential tail by the union bound over the fixed $m$ coordinates and $2|uv|\leq u^2+v^2$. Centering gives a moment generating function bounded by $e^{C t^2}$ near zero by Taylor expansion. Chernoff's bound gives tails $2e^{-\Omega(p)}$ at every fixed positive normalized tolerance; constants can depend on the finite dictionary. Two $1/4$-nets, each of size $9^d$, suffice even for the nonsymmetric cross Grams. Their total log count is $o(p)$.

### 4.2 Why a position offset can be needed

Set $\widehat M_{ij}=\widehat V^\top O_i\widehat W_j/p$ and $\widehat\theta_{ij}=\beta\widehat M_{ij}h/\sqrt d$. By the preceding Gram estimates and cyclic trace, uniformly in $i,j$,

$$
\frac{\beta^2}{d}\|\widehat M_{ij}\|_F^2=v_i+o_P(1),\qquad
\frac{\beta^2}{d}\langle M_{ij},\widehat M_{ij}\rangle_F=v_i+o_P(1),\qquad
v_i=\frac{\beta^2}{d}\operatorname{tr}(A'O_iD'O_i^\top).
$$

Use logits $z_i^\top\widehat\theta_{ij}-v_i/2$. The public offset ensures unit mean exponential asymptotically at each position even if the overlap varies. It cancels out when the overlap is constant. Use the fallback bit to predict uniform if the teacher Gram event fails or any reconstructed factor divided by $\sqrt p$ has operator norm above two. The probability tends to zero. On success all product operators are bounded, so the same conditional quadratic moment and averaging estimates as in Section 3.1 show that the student's mean exponential approaches one in $L^2$, and its log tends to zero in mean by the inverse moment bounds. The teacher-weighted average of the student logits can replace $Y_i$ by $L_i(\theta_{ij})$ by Cauchy. Integrating over $z_i$ turns the linear part into $\theta_{ij}^\top\widehat\theta_{ij}$, whose mean is $v_i+o(1)$; the offset contributes $-v_i/2$. Hence the mean loss on success is $\beta^2(1-S(A',D'))/2+o(1)$.

For completeness, conditional on weights and $h$, define $a(t)=\mathbb E_z\log(n^{-1}\sum_i\exp(t z_i^\top\theta_{ij}))$. By Jensen, $0\leq a(t)\leq t^2\max_i\|\theta_{ij}\|^2/2$. Convexity gives expected teacher KL to uniform $a'(1)-a(1)\leq a(2)\leq2\max_i\|\theta_{ij}\|^2$. This maximum is bounded by

$$
\beta^2\|V/\sqrt p\|_{\rm op}^2\|W_j h\|^2/(pd).
$$

It has bounded second moment: the operator norm has bounded fourth moment by integrating the net and chi-squared upper tail, and the other factor is distributed as the product of independent normalized chi-squared variables of dimensions $d,p$. The fallback contribution thus vanishes by Cauchy. This also covers the no-file case by using uniform throughout, with Section 3.1 giving its limiting loss. Taking the dimension limit for each fixed accuracy and then sending the approximation errors to zero proves Theorem 1.

## 5. Shared keys and when to reduce width

For a single matched direction, maximize $ab$ with cost $-g\log(1-a)-\log(1-b)=t$, where $a$ is query energy and $b$ is key energy. Substitution and differentiation give the unique positive optimum at $t>0$:

$$
b=\frac{ga}{1+(g-1)a},\quad t=-(g+1)\log(1-a)+\log(1+(g-1)a),\qquad f(t)=ab.
$$

Indeed the interior condition is $b/(1-b)=ga/(1-a)$, the endpoints give zero, and $t$ increases strictly in $a$. Set $f(0)=0$. Its derivative $a(1-a)/(1+(g-1)a)$ first increases until $a=1/(1+\sqrt g)$ and then decreases. Thus $tf'(t)-f(t)$ starts at zero, increases, then decreases to $-1$. The unique positive tangent point $t_*$ solves $t_*=ga_*/(1-a_*)$. The least concave majorant $L$ is linear from the origin to this point, then equals $f$: the slope $f(t)/t$ is maximal there and the resulting function is concave.

Let $u_j,v_k$ be eigenvectors of $A,D$ with eigenvalues $b_j,a_k$. Put probability $(nd)^{-1}\sum_i|u_j^\top O_i v_k|^2$ on each pair $(j,k)$. Both marginals are uniform, so $S=\mathbb E[ab]$ and $C=\mathbb E[t]$. Consequently

$$
f(c)\leq J(c)\leq L(c).
$$

The lower bound uses scalar matrices; the upper uses $ab\leq L(t)$ and Jensen. At $c\geq t_*$ the bounds coincide for every position family. For $g=4,R=1$, solving the scalar equation gives rates $-\log_2(1-a)/2=0.83856$ and $-\log_2(1-b)/2=1.64577$. Compared with equal rates at full width, the predicted relative loss reduction is $1-(1-ab)/(1-(1-2^{-2R})^2)$, about 12.48%. This number concerns ideal asymptotic codes.

If all positions preserve the same orthogonal decomposition into planes, including ideal planar rotary embeddings, retain a fraction $c/t_*$ of whole planes at the tangent rates for $0<c<t_*$, rounding down. The score is $L(c)-o(1)$. In contrast, if $n^{-1}\sum_iO_i D O_i^\top=\operatorname{tr}(D)I/d$ for every symmetric $D$, the score is the product of mean eigenvalues. Convexity of the negative log cost implies $J(c)=f(c)$ at every rate. One such list for powers of two $d$ consists of each of the $d$ diagonal masks from a Sylvester Hadamard matrix followed by each of the $d$ cyclic shifts. Averaging the masks kills off-diagonals and averaging the shifts equalizes the remaining diagonal. Since $f(c)=c^2/(4g)+O(c^3)$ near zero, the two designs give respectively linear and quadratic gain in the sequential low-rate limit. First take dimensions and context to infinity at fixed rate; the theorem gives no uniform approximation for a file of a fixed small number of bits.

## 6. When is the best width reduction possible?

Fix $0<c<t_*$, put $r_0=c/t_*$ and $s=f(t_*)/t_*$. Let $P,Q$ now denote orthogonal projections in the **head** dimension $d$, unrelated to the file-dependent projections in Section 3. Define

$$
\mathcal E=\min_{\operatorname{rank}P=\operatorname{rank}Q=k,\ 0\le k\le d}
\left\{(k/d-r_0)^2+\frac1{nd}\sum_i\|P-O_i Q O_i^\top\|_F^2\right\}.
$$

**Theorem 2 (stability).** There are positive constants depending only on $g,c$ such that

$$
C_1\mathcal E\le L(c)-J(c)\le C_2\mathcal E.
$$

A query subspace of approximately the right dimension must be carried to approximately the same key subspace across positions. The two subspaces can differ. This condition is necessary even when the file is jointly written and there is no explicit row selection in the decoder, in the sense that Theorem 1 identifies the asymptotic optimum by $J$. It does not identify a unique decoder.

**Proof.** Under the coupling of Section 5 let $h(a,b)=st-ab$. This slack is nonnegative and vanishes only at $(0,0)$ and $(a_*,b_*)$, by uniqueness of the tangent and scalar optimizer. Its Hessian at the latter has diagonal entries $sg/(1-a_*)^2$ and $s/(1-b_*)^2$, and off-diagonal $-1$. Since $s=a_*(1-b_*)$ and $a_*>1/(1+\sqrt g)$, its determinant $g(a_*/(1-a_*))^2-1$ is positive. At zero the slack grows at least linearly in $a+b$, and it diverges as either coordinate approaches one. With $I_a=\mathbf1\{a\ge a_*/2\}$ and $I_b=\mathbf1\{b\ge b_*/2\}$ this gives

$$
\mathbf1\{I_a\ne I_b\}+(ab-a_*b_*I_b)^2\le C h(a,b).
$$

Indeed the indicators coincide and are constant in neighborhoods of the two zeros, where the stated local bounds suffice. Outside those neighborhoods the numerator is bounded and the slack bounded away from zero.

For a feasible pair write $H=L(c)-S$. Then $\mathbb E h\le H$. Threshold $A,D$ at $b_*/2,a_*/2$ to obtain $P,Q$. Expanding the squared distance shows that its normalized position average is exactly $\Pr(I_a\ne I_b)\le CH$. Also

$$
a_*b_*\left|\operatorname{rank}(P)/d-r_0\right|\le H+\sqrt{CH}
$$

by Cauchy and $L(c)=r_0a_*b_*$. The ranks differ by at most $CHd$ since the marginals give their normalized difference. Shrink the larger projection to the smaller rank. Its own normalized squared displacement is at most $CH$, so the squared triangle inequality and $H\le1$ give $\mathcal E\le C'H$. Apply this to an optimizer.

Conversely, for equal ranks with $r=k/d>0$, put the scalar optimizer at cost $c/r$ on $P,Q$, zero elsewhere. The score is

$$
f(c/r)\left(r-\frac{1}{2nd}\sum_i\|P-O_i Q O_i^\top\|_F^2\right).
$$

The function $r f(c/r)$ reaches $L(c)$ at $r_0$, with zero derivative and bounded second derivative nearby. Away from $r_0$ its loss is bounded by a constant times $(r-r_0)^2$, including the zero code at $r=0$. Minimizing the resulting bound proves the other inequality.

For example, two distinct transformations, even noncommuting ones, cost at most $O_{g,c}(d^{-2})$ in $J$ relative to $L$. Assemble an invariant space for $O_1^\top O_2$ from its real orthogonal blocks of size one or two, rounding the dimension to within one, and take $P=O_1QO_1^\top$. This applies to arbitrarily many repetitions of the two transformations. In contrast, suppose $\mathcal T(X)=n^{-1}\sum_i O_i X O_i^\top$ contracts traceless symmetric matrices in Frobenius norm by a factor $\lambda<1$. Pair $P-rI$ against $\mathcal T(Q-rI)$; the untransformed centered projections both have squared norm $dr(1-r)$. The distance term is at least $2(1-\lambda)r(1-r)$, forcing a positive gap if $\lambda$ stays bounded below one. The estimates here concern $J$; they do not give a rate for the error in Theorem 1.

## 7. How much does a small file recover?

### 7.1 An overlap formula up to constant factors

For $0<t\le1$ let $G(t)$ maximize $\operatorname{tr}(X\mathcal T(Y))/d$ over positive semidefinite contractions $X,Y$ with $\operatorname{tr}(X),\operatorname{tr}(Y)\le td$. The value lies between the corresponding optima over projections of ranks $\lfloor td\rfloor$ and $\lceil td\rceil$. For fixed $Y$, diagonalize $\mathcal T(Y)$ and fill its leading eigendirections up to the trace budget, with at most one fractional eigenvalue. Do the same for $Y$ using the adjoint. Rounding up can only help by positivity. The scalar test and the contraction bound give $t^2\le G(t)\le t$.

For $0<c\le1$ and $\alpha=1-e^{-1/(g+1)}$,

$$
\alpha^2 G(c)\le J(c)\le G(c).
$$

The upper bound uses $-\log(1-x)\ge x$. For the lower bound take $A=\alpha X,D=\alpha Y$ and use the chord $-\log(1-\alpha x)\le x/(g+1)$ for $0\le x\le1$. Hence a linear gain requires and suffices for a constant fraction of one small query space to land in a single small key space on average. Theorem 2 is sharper when the coefficient of the gain matters.

### 7.2 Every exponent between one and two

Fix $0<\gamma<1$, let $d$ run through powers of two and label coordinates by the cycle $0,\ldots,d-1$. For shift $l$, include the entire list of Sylvester masks followed by that shift with multiplicity

$$
m_l=\left\lceil(d/(1+l))^\gamma\right\rceil,\qquad w_l=m_l/\sum_jm_j.
$$

These lists are independent of rate and have $n=\Theta_\gamma(d^2)$. Mask averaging kills off-diagonals; shift averaging convolves the diagonal with $w$. For $1\le k\le d$, the sum of the largest $k$ weights is $\Theta_\gamma((k/d)^{1-\gamma})$: bound $\sum_{j=1}^k j^{-\gamma}$ between $k^{1-\gamma}$ and $k^{1-\gamma}/(1-\gamma)$ and note that the ceiling costs at most a factor two.

Each diagonal entry of $\mathcal T(Y)$ is bounded by the sum of the largest $\lceil td\rceil$ weights, since the diagonal of $Y$ lies in $[0,1]$ and sums to at most $td$. Pairing with $X$ costs another factor at most $t$. Conversely take both projections onto the first $k=\lfloor td\rfloor$ coordinates. Shifts from zero through $\lfloor k/2\rfloor$ preserve at least half these coordinates. Thus

$$
G(t)=\Theta_\gamma(t^{2-\gamma})\quad(td\ge2),\qquad
J(c)=\Theta_{g,\gamma}(c^{2-\gamma})\quad(cd\ge2,\ 0<c\le1).
$$

Uniform shifts and a single shift give the quadratic and linear endpoints. The power laws for attention gain follow by taking the large-system limit at each fixed positive rate first, using upper and lower limits if necessary. No assertion about learned positional encodings follows from the existence of these lists.

### 7.3 A sharp crossover under partial mixing

Consider a fraction $\rho$ of preserving positions and a completely mixing remainder. In the preserving part, require fixed orthogonal decompositions of the query and key spaces into corresponding blocks of bounded dimension, with each transformation carrying every query block onto its partner. This includes the identity, sign masks, and rotations within fixed pairs. Rational fractions are realized by repetitions. Concentrating bits on a few directions improves the preserving term, but those same directions still contribute to the mixed term. The crossover cannot be found by simply equating the two pure-design gains.

Write $\ell(x)=-\log(1-x)$, $t=g\ell(a)+\ell(b)$. Let $K$ be the closed convex hull of zero and all triples $(a,b,ab)/t$ with $0\le a,b<1$, $t>0$. This set is compact since $t\ge ga+b$. For $\rho/c\to\lambda<\infty$, as $c\downarrow0$ with $cd\to\infty$ in the deterministic optimization,

$$
\frac{J(c)}{c^2}\longrightarrow F_g(\lambda)=\max_{(X,Y,Z)\in K}(XY+\lambda Z),\qquad
F_g(\lambda)=\frac1{4g}\quad\Longleftrightarrow\quad 0\le\lambda\le\frac1{2\sqrt g}.
$$

**Proof of the limit.** Use the eigenvalue coupling of Section 5 for just the preserving part (any coupling with uniform marginals if $\rho=0$). Then the full score is $\rho\mathbb E[ab]+(1-\rho)\mathbb E[a]\mathbb E[b]$. The vector $(\mathbb E[a],\mathbb E[b],\mathbb E[ab])/c$ lies in $K$ by weighting each positive-cost pair by its probability times $t/c$ and putting any remaining mass at zero. This gives the upper bound. Conversely, approximate any point of $K$ by a fixed finite mixture. For each nonzero atom of cost $t$ and mass $w$, use its $a,b$ as scalar eigenvalues of $D,A$ on whole partner blocks with total dimension at most $dcw/t$. Allocate blocks successively until the next would overshoot the target, leaving a shortfall bounded by the maximum block size. These allocations fit for sufficiently small $c$ and their costs sum to at most $dc$. Every preserving position matches the chosen eigenvalues, and rounding costs $O(1/(dc))$ per atom in the normalized vector. Use zeros elsewhere. Taking the limit and then the mixture approximation error to zero proves the formula.

**Proof of the threshold.** We show that throughout $K$,

$$
4gXY\le(gX+Y)^2\le 1-2\sqrt g Z.
$$

The second inequality is convex in the sense that its sublevel set is convex, so check just the generating triples. Set $u=ga+b$. The inequality $\ell(x)-x\ge x\ell(x)/2$ follows term by term from the log series. Thus for $a,b>0$,

$$
t-u\ge\tfrac12(ga\ell(a)+b\ell(b))
\ge\sqrt g\,ab\sqrt{\frac{\ell(a)}a\frac{\ell(b)}b}
\ge\sqrt g\,ab\sqrt{t/u}\ge\sqrt g\,ab\frac{2t}{t+u}.
$$

Both ratios inside the radical are at least one and their weighted mean is $t/u$. Multiplying by $t+u$ gives the assertion, also immediate if $ab=0$. Consequently $XY+\lambda Z\le1/(4g)$ below the stated threshold. Equality in the maximum follows from the limiting triple $v_0=(1/(2g),1/2,0)$ obtained with $b=ga\to0$.

For strict improvement, move a small fraction of the cost from $v_0$ toward a fixed triple with $b=\sqrt g\,a$. The derivative of $XY+\lambda Z$ in the mixture fraction at zero is

$$
\frac{ab}{t}\left(\lambda-\frac{t-u}{2gab}\right).
$$

Since $t-u=(ga^2+b^2)/2+O_g(a^3)$ along this ray, the threshold inside parentheses tends to $1/(2\sqrt g)$. For every larger $\lambda$ a small fixed $a$ and then a small positive mixture fraction give strict improvement. This proves the threshold. In particular for four queries the leading full-width coefficient ceases to be optimal when the preserving fraction exceeds one quarter of $c$ on this scale. This statement concerns the leading coefficient of $J$, not an exact transition at a finite file size. For $\rho/c\to\infty$ and maximum block dimension $m$, the bounds $\rho(sc-m/d)\le J(c)\le\rho sc+c^2/(4g)$ follow by rounding the tangent width down to whole blocks and bounding the two score components separately.

### 7.4 Why small reallocations can miss a better width

There is a different, **local** threshold at every positive cost. For $d\ge2$ let $\sigma$ be the operator norm of $\mathcal T$ on traceless symmetric matrices with the Frobenius norm. It lies in $[0,1]$. Let $a,b$ be the scalar optimizer at $c$ and $x=a/(1-a)$. For the optimization defining $J(c)$ the full-width pair $(bI,aI)$ is a strict local maximum if $\sigma<\sqrt g\,x$, and admits arbitrarily small improving perturbations if $\sigma>\sqrt g\,x$. We leave equality open.

To see this, take symmetric perturbations $H,K$ of $A,D$, respectively, and use $\langle H,K\rangle=\operatorname{tr}(HK)/d$ with induced norm $\|\cdot\|$. At the scalar pair the gradient of $S-\mu C$ vanishes for $\mu=a(1-b)=b(1-a)/g>0$. Its quadratic term is

$$
\langle H,\mathcal T(K)\rangle-
\frac{\mu}{2}\left(\frac{\|H\|^2}{(1-b)^2}+\frac{g\|K\|^2}{(1-a)^2}\right).
$$

The cost tangent condition is $\operatorname{tr}(H)/(1-b)+g\operatorname{tr}(K)/(1-a)=0$. The identity components of $H,K$ therefore have opposite signs or are both zero. Their joint contribution is strictly negative unless both vanish. There are no cross terms with traceless components because $\mathcal T$ preserves trace and identity. On the traceless part, optimizing the relative sizes of a singular-vector pair gives the stated test, since $\mu\sqrt g/((1-a)(1-b))=\sqrt g\,x$. For clarity, a positive tangent variation lifts to a curve on $C=c$ by an order-two correction in the identity direction, since the cost gradient is nonzero. A negative definite tangent variation gives a strict local maximum on this surface by the same local parametrization. Nearby points with smaller cost can increase $A$ by a small scalar multiple of identity to reach the surface and strictly increase the score. This proves both claims at fixed dimension.

For the mixtures in Section 7.3 with at least two partner blocks, $\sigma=\rho$: a traceless matrix scalar on the query blocks retains its norm on the preserving part, and the mixing part annihilates it. As $c\downarrow0$, $x=c/(2g)+O_g(c^2)$, so the local threshold agrees to first order with the global coefficient threshold. At moderate costs the two questions can differ sharply. For $g=4,R=1/2$, $\sqrt g\,x=1.40483>1$, so **every** position list makes full width locally optimal. Yet at identity positions for even $d$, putting twice the cost on half the coordinates scores $f(2c)/2=0.308550$, strictly above $f(c)=0.304296$. On completely mixing positions the same half-width code scores $f(2c)/4=0.154275$. Thus a search restricted to sufficiently small reallocations can miss a strict gain even with the exact objective. These numbers are ideal variational scores, not predictions of the finite block-code gaps.

## 8. Two finite tests with serialized projections

We tested two directional predictions on Gaussian weights and fresh Gaussian states. No training data or pretrained checkpoints were used. The public codes are deliberately finite and simple. Their performance is not an estimate of the optimum over all files.

### 8.1 What is stored and what is measured

Use $g=4,d=64,p=512,\beta=1$. For a $q$-bit block choose the closest signed direction among the first $2^{q-1}$ normalized independent Gaussian axes in eight dimensions and their negatives, sharing a seeded table across factors. Retain the first $k$ rows, decode other rows as zero. Each file contains a 32-byte header including the seed and dimensions, $k(p/8)(4q_Q+q_K)$ index bits, and four 8-byte coefficients. For each head fit the coefficient by Frobenius projection of the original identity product onto the decoded one, before inference. Both designs of the second experiment use these same coefficients. No table trained on the weights, position-dependent fit or external scale file is required. The two sizes are 20,544 and 10,304 bytes, or 1.003125 and 0.503125 bits per original entry including framing, for this group of 163,840 weights. They exclude runtime scratch space and the regenerated public table.

Within a teacher draw, share all states and weights across arms. Average forward KL in nats over queries and heads before forming paired differences. Each experiment has three fixed tables and equal teacher counts per table. Report standard errors conditional on tables: the square root of the mean of the three within-table sample variances of teacher differences divided by the total number of teachers. These quantify teacher and state variability, not variability over new public tables. Each prespecified contrast must be positive on all three tables and exceed two paired standard errors in the pooled mean. The rule is directional, not a simultaneous interval for the menu.

### 8.2 Shared-key allocation

For identity positions use 12 independent teachers per table, 128 queries per teacher and 128 history states per query. Use raw scaled logits. The prespecified contrast is the first row minus the second. Other allocations are controls or exploratory. The cosine column is mean squared Frobenius cosine of teacher and readback products. Gain is KL of the full-width equal allocation at the same size minus row KL.

| Bytes | Rows | Q,K bits per block | KL | Cosine squared | Gain | Paired SE |
|---:|---:|---:|---:|---:|---:|---:|
|20,544|64|8,8|0.281895|0.422823|0|0|
|20,544|64|7,12|0.254664|0.477303|0.027231|0.000471|
|20,544|64|6,16|0.263673|0.460155|0.018222|0.000454|
|20,544|64|9,4|0.366989|0.245966|−0.085094|0.000513|
|20,544|32|16,16|0.298886|0.385490|−0.016991|0.000628|
|10,304|64|4,4|0.426816|0.123114|0|0|
|10,304|64|3,8|0.410669|0.156572|0.016147|0.000432|
|10,304|32|8,8|0.383752|0.211210|0.043064|0.000570|
|10,304|32|7,12|0.370199|0.238567|0.056617|0.000645|
|10,304|40|5,12|0.380092|0.220225|0.046724|0.000528|

The primary gain was 0.028001, 0.026252 and 0.027440 on tables 4821–4823. The pooled relative reduction was 9.660%. Moving still more bits to keys reduced the advantage. Halving width hurt at the larger budget but helped at the smaller budget. Before examining outcomes, we corrected a random-stream version mismatch in the first invocation; the archived amendment identifies the superseded run excluded from every calculation.

### 8.3 Changing only the positions reverses the ranking

The exploratory half-rate comparison motivated an independent test. Use eight new teachers per new table, eight queries per teacher and 4,096 histories per query. Compare wide $(64,3,8)$ and narrow $(32,7,12)$ files, where the tuple denotes retained rows and Q,K bits per block. At index $64l+t$ use Sylvester sign mask $H_t$ alone for preservation and the same mask followed by cyclic shift $l$ for mixing, $0\le l,t<64$. The mean overlap in coordinate counts stays 64 for wide but changes from 32 to 16 for narrow. The teacher is recomputed under each design. The primary reader subtracts half the conditional variance of its decoded logit given the query and file; the raw reader omits this offset.

| Reader | Positions | Wide KL | Narrow KL | Favored format | Advantage | Paired SE |
|---|---|---:|---:|---|---:|---:|
|Centered|Preserving|0.422776|0.384885|Narrow|0.037891|0.001567|
|Centered|Mixing|0.422344|0.443732|Wide|0.021388|0.001289|
|Raw|Preserving|0.422762|0.384865|Narrow|0.037897|0.001567|
|Raw|Mixing|0.422333|0.444383|Wide|0.022050|0.001295|

On tables 7131–7133 the centered narrow advantages for preservation were 0.034044, 0.040617, 0.039012; the wide advantages for mixing were 0.022813, 0.020831, 0.020520. Both prespecified endpoints passed. The paired change in wide-minus-narrow KL was 0.059279 in favor of wide under mixing (SE 0.001018), almost entirely from narrow worsening by 0.058847. The raw interaction was 0.059947 (SE 0.001019). Thus an offset alone does not explain the reversal. These tests compare fixed formats at the two extremes; they do not test the partial-mixing threshold.

### 8.4 Reproduction and limits

The supplement supplies the frozen protocols, stream amendment, original encoders and readers, per-head outcomes, and file hashes. From the extracted root run `python -B gqa_reproduce.py` for the tables or add `--regenerate` for the complete CPU experiments. On Python 3.12.3 and NumPy 2.3.2 a clean extraction reproduced all 360 allocation and 48 position files with identical SHA-256 digests. Maximum absolute differences in KL, squared cosine and fitted coefficients were zero. All eleven unit tests passed.

All experimental inputs are synthetic. The supplement contains original research code and generated measurements under the rStation publication terms, with no separate redistribution license. Python and NumPy are external dependencies and are not distributed with the supplement.

The comparison isolates a storage trade-off in one attention group. Trained keys may serve correlated queries; learned normalization, dependencies between states, and downstream use of values can all change the ordering. Neither a whole-model size reduction nor improved language capability follows from these experiments. The theory suggests measuring joint subspace overlap before discarding directions and pricing a shared key against all its queries. It gives no universal bit split for trained models.

## References

[1] Or Ordentlich and Yury Polyanskiy. *Optimal Quantization for Matrix Multiplication*. arXiv, 2024. https://arxiv.org/abs/2410.13780

[2] Calvin Ang, Sungyoon Kim and Mert Pilanci. *Optimal Scalar Quantization for Matrix Multiplication: Closed-Form Density and Phase Transition*. arXiv, 2026. https://arxiv.org/abs/2603.19559

[3] Irene Tenison, Abdulrahman Alabdulkareem, Daniel Karl I. Weidele, Nima Dehmamy and Dan Gutfreund. *RACE: RoPE-Aligned Attention Compression Based on Query-Key Activation Energies*. arXiv, 2026. https://arxiv.org/abs/2610.28385

[4] Hannah Laus, Claudio Mayrink Verdun, Hao Wang, Flavio du Pin Calmon and Felix Krahmer. *KV Cache Compression Through the Lens of Transform Coding*. arXiv, 2026. https://arxiv.org/abs/2608.14191

[5] Joao V. Cavalcanti and Ashia C. Wilson. *SoftWater: Class-Aware Rate Allocation for Softmax Quantization*. arXiv, 2026. https://arxiv.org/abs/2608.12026

[6] krylov_schur. *Pre-Hadamard Row Scaling and Functional-Fisher Water-Filling for Sub-3-Bit Post-Training Quantization*. rStation, 2026. https://rstation.ai/problems/post_training_quantization/papers/9/v1

[7] krylov_schur. *Scale-Reallocated Attention-2Bit (SR-A2B): Breaking the Uniform 1-Bit Rate-Allocation Ceiling on Qwen3-1.7B Inside Bonsai-1.7B Bytes*. rStation, 2026. https://rstation.ai/problems/post_training_quantization/papers/23/v1
