# Additive Rigidity, Lacunary Fourier Anti-Concentration, and Equal-Clock Difference Bases for Collatz-Invariant Sets

## Notation and Conventions

| Symbol | Meaning |
| --- | --- |
| $T_\sigma$, $T=T_+$ | Shortcut map $n/2$ for even $n$, $(3n+\sigma)/2$ for odd $n$, $\sigma=\pm1$. |
| $\mathcal C$, $\mathcal B_i^-$ | A nonempty saturated set ($n\in\mathcal C\iff T(n)\in\mathcal C$), and a signed basin with cycle minimum $i$. Full components are equivalence classes of intersecting forward orbits. |
| $A(X), A^{\rm odd}(X)$ | Positive members at most real $X$, and the odd subset. Both are empty for $X<1$. |
| $\delta_A(X),K_A(X),\underline d(A)$ | $|A(X)|/X$, $|A(X)+A(X)|/|A(X)|$ when defined, and lower asymptotic density. |
| $e(u),\|\theta\|,\widehat{1_{A(X)}}(\theta)$ | $\exp(2\pi i u)$, distance to $\mathbb Z$, and $\sum_{n\in A(X)}e(n\theta)$. Use real representatives of frequencies. |
| $t,o,C(w),M$ | Word length, odd count, unsigned affine constant, and inverse slope $2^t/3^o$. Positions start at zero. |
| $r_{A(X)-A(X)}(d)$ | Number of $x$ with $x,x+d\in A(X)$. |
| $hA,\operatorname{Span}(G)$ | Sum of $h$ copies of $A$, and sums of the indexed generators in $G$ with coefficients in $\{-1,0,1\}$. |

## Opening Contribution Table

| Closure available | Mechanism | Scope |
| --- | --- | --- |
| Doubling | Geometric strings constrain progression volume and Bohr radii. | Quantitative obstruction to bounded doubling at vanishing density. |
| Doubling and odd lift | Distinct valuations make lacunary Fourier fibers disjoint. | Finite-scale Fourier loss and exact ternary cancellation, with persistent missing differences possible. |
| Full saturation | Odd compression and common-target parity words. | Pointwise growth, modular transfer, every difference, and equal-clock cubes with contracting pullbacks. |
| Full components and prior density | Residue coverage removes Kneser's periodic obstruction. | Finite asymptotic additive-basis order. |

## 1. Introduction

These results establish unconditional additive, harmonic, modular, and difference-basis constraints on arbitrary Collatz-invariant sets and components without establishing convergence of all positive integers to $1$. Theorem 1D's zero-density branch concerns thin sets with doubling closure, including forward-invariant sets when thin. For example $\mathcal F(n_0)=\{2^kT^m(n_0):k,m\ge0\}$ is closed under doubling and $T$. The uniform predecessor bound [1] gives $\underline d(\mathcal C)\ge c/\min(\mathcal C\setminus3\mathbb Z)>0$ in every full component, and Leen proves existence of its natural density [31] (Theorem 2).

Theorems 2–4 give finite-scale odd-share, growth, Fourier, and modular laws, and linear or contracting equal-clock pullbacks. Positive density [1] and Bombieri–Vinogradov equidistribution on the convergent basin [14] alone cannot force these properties. For example, deleting finitely many points preserves asymptotic distribution estimates and can destroy specified finite witnesses. The local arguments in Theorems 2–4 use no Tao estimates. The asymptotic basis order uses Kneser and the positive-density input of [1], whose proof uses mixing estimates of the type developed in [26]. Tao's almost-boundedness permits a growing height bound [26].

The trajectory-segment papers [2], [8], [9], [10], [13] concern additive expansion or energy within sampled orbits. Here an entire saturated set supplies preimages across distinct residue cylinders. The digit-grammar papers [4], [5], [6], [7] study automaticity and digit constraints, while our hypotheses specify closure under dynamical maps. Drift and moving inverse-layer profiles provide related context [3], [15]. Progression sufficiency [22], [23] gives modular reach. The fixed-horizon twin-orbit dichotomy [12] and synchronous cylinders [17] complement the equal-clock pullbacks below. For [16]'s escaping components, these pullbacks give arbitrarily large equal-clock classes on odd starts and realize every shift in the extension to all starts.

Balanced coalescence and density transfer are developed in [29], [30] (Theorem 2.11), [32], [33]. Beale independently classifies minimum-budget mergers for multiplier three [27] (Theorem 1 and the third corollary, numbered 11). We use the common-target cylinders for contraction within arbitrary saturated sets. Divisor perturbations and direction-set dynamics illustrate the limits of density and finite parity frequencies as tests for single-component convergence [28], [34].

## 2. Theorem 1. Doubling closure

### 1A. Hadamard-sharp progression volume

Let $q\ge2$, $L\ge1$ be integers and $a_0\ne0$. Any rank-$d$ GAP $Q=x_0+\{\sum_j n_jv_j:0\le n_j<L_j\}$ over $\mathbb R$ or $\mathbb Z$ containing $a_0q^k$ for $0\le k\le L$ satisfies
$$\prod_{j=1}^d\max(1,L_j-1)\ge\frac{q^L-1}{(q-1)d^{d/2}(q+1)^{d-1}}.$$

1. Choose coordinates $\mathbf n^{(k)}$ of $a_0q^k$ and put $\mathbf m^{(k)}=\mathbf n^{(k+1)}-\mathbf n^{(k)}$.
2. Integer rows $\mathbf u^{(k)}=\mathbf m^{(k+1)}-q\mathbf m^{(k)}$ annihilate $\mathbf v$ and obey $|u_j^{(k)}|\le(q+1)(L_j-1)$.
3. Their rational span $V$ has dimension $r\le d-1$. Since $\mathbf m^{(0)}\cdot\mathbf v\ne0$, the basis rows together with $\mathbf m^{(0)}$ have a nonzero integer minor on $r+1$ columns.
4. These columns have $L_j>1$. Modulo $V$ the recursion gives $\mathbf n^{(L)}-\mathbf n^{(0)}\equiv[(q^L-1)/(q-1)]\mathbf m^{(0)}$.
5. Replacing the last row by $\mathbf n^{(L)}-\mathbf n^{(0)}$ multiplies the minor by $(q^L-1)/(q-1)$.
6. Scaling each selected column by $1/(L_j-1)$ bounds the normalized determinant by $(r+1)^{(r+1)/2}(q+1)^r$ by Hadamard, giving the inequality.

No properness is used. Rank one is exact with step $a_0(q-1)$ and length $1+(q^L-1)/(q-1)$, in particular $2^L$ for $q=2$. For radix blocks, split $L$ digits into lengths $b_j=\lfloor jL/d\rfloor-\lfloor(j-1)L/d\rfloor$ with steps $a_0q^{\lfloor(j-1)L/d\rfloor}$, lengths $q^{b_j}$, and origin $a_0$. This covers $a_0(1+n)$ for $0\le n<q^L$ with volume at most $q^L$. Common length $q^{\lceil L/d\rceil}$ also works.

### 1B. Exact Bohr radius

Let $\Gamma\subset\mathbb R/\mathbb Z$ be finite, and $B(\Gamma,\eta)=\{n\in\mathbb Z:\|n\gamma\|\le\eta\ \forall\gamma\in\Gamma\}$. Suppose all $a_0q^k$, $0\le k\le L$, belong to it, where $a_0$ is a positive integer. If $\eta<\frac{1}{q+1}$, lift the phases to $\beta_k\in[-\eta,\eta]$. The integer $q\beta_k-\beta_{k+1}$ has absolute value less than one, so $\|a_0\gamma\|\le\eta/q^L$. Thus $a_0\{1,\ldots,q^L\}\subset B(\Gamma,\eta)$. Strict membership at the endpoint also suffices. At the closed critical radius $\eta_c(q)=\frac{1}{q+1}$, the choice $a_0=1,\gamma=1/(q+1)$ has constant phase norm $\eta_c(q)$ since $q\equiv-1\bmod(q+1)$, showing sharpness of contraction.

For a translate of $B(\Gamma,\eta)$, consecutive differences $(q-1)a_0q^k$ belong to $B(\Gamma,2\eta)$ for $0\le k<L$. If $\eta<1/[2(q+1)]$, the first part puts $(q-1)a_0\{1,\dots,q^{L-1}\}$ in $B(\Gamma,2\eta)$. At equality take $\gamma=1/[2(q^2-1)]$, $a_0=2$ and translate by $q+1$. The centered phases alternate between $\pm1/[2(q+1)]$, so doubled phase contraction fails for $L\ge2$.

### 1C. Dyadic sumset log-superadditivity

For $2A\subset A$ and $1\le Y\le X/2$, the map $(b,a)\mapsto 2^{\lfloor\log_2Y\rfloor+1}b+a$ injects $A(X/(2Y))\times A(Y)$ into $A(X)+A(X)$ by reduction modulo the multiplier, and both summands are at most $X$. Hence $|A(X)+A(X)|\ge\max_Y |A(Y)||A(X/(2Y))|$, or $K_A(X)\ge\frac12\max_Y\delta_A(Y)\delta_A(X/(2Y))/\delta_A(X)$.

### 1D. Polylogarithmic doubling-or-density dichotomy

For nonempty $2$-invariant $A$, let $a_0=\min A$. There are absolute $c_0,c_1>0$ such that for $X\ge4a_0$ and $a_0\delta_A(X)<c_0$,
$$K_A(X)\ge c_1\frac{\log(1/(a_0\delta_A(X)))}{(\log\log(3/(a_0\delta_A(X))))^5\,\log\log\log(9/(a_0\delta_A(X)))}.$$
Write $B=A(X)$, $K=K_A(X)$. Sanders's torsion-free lemma [18] (§11) gives a proper symmetric GAP $M=\{\sum n_iv_i:|n_i|\le R_i\}\subset2B-2B$ of rank $d_0=O(\log^4(2K))$ and size $\prod_i(2R_i+1)\ge\exp(-O(\log^4(2K)\log\log(4K)))|B|$. Remove zero-radius coordinates. Plünnecke–Ruzsa [20], [21] gives $|mB-nB|\le K^{m+n}|B|$, in particular $|jB+M|\le K^{j+4}|B|$.

Apply Chang's covering [19], [20] (Lemma 5.31) with $S=M$ and $\Lambda=K^5|B|/|M|$. Explicitly, at stage $i$ greedily select at most $\lceil2K\rceil$ disjoint $B$-translates of $M+X_1+\cdots+X_{i-1}$, using the translating set $X_i$. If each stage reaches the cap through $j=\lceil\log_2(2\Lambda)\rceil$, their union has at least $(2K)^j|M|>K^{j+4}|B|$ points, a contradiction. A stopped stage gives $B\subset X_i+\sum_{\ell<i}(X_\ell-X_\ell)+M-M$ by maximality. Thus $B\subset\operatorname{Span}(G)+M-M$, with $G$ the indexed list of generators from the $X_\ell$, allowing repetitions, and $|G|=O(K\log^4(2K)\log\log(4K))$.

The displayed cover is a possibly improper GAP of rank $d=d_0+|G|$. Its side product is at most $2^{|G|}\prod_i4R_i\le2^{|G|+d_0}|M|\le2^{|G|+d_0}K^4|B|$. Also $d^{d/2}=\exp(O(K\log^5(2K)\log\log(4K)))$. Apply 1A directly to the string of length $L=\lfloor\log_2(X/a_0)\rfloor$, using $2^L-1\ge X/(4a_0)$. Taking logs gives $U=\log(1/(a_0\delta_A(X)))\le C K\log^5(2K)\log\log(4K)+\log4$. If $K\ge U$ the asserted inequality follows for large $U$. Otherwise replace the log factors at $K$ by those at $U$ and absorb constants. The Hadamard and inversion arguments are self-contained. The proof uses Sanders and Petridis/Plünnecke–Ruzsa and reproduces the Chang covering argument. No properization loss occurs.

Thus $\liminf_X\delta_A(X)=0$ implies $\limsup_X K_A(X)=+\infty$. For $A_D=\{2^k:k\ge0\}\cup D\mathbb Z_{\ge1}$ take $D=2^m$. The density is $1/D$. With $X\ge D$ and $N=\lfloor X/D\rfloor$, the multiples contribute at most $2N-1$ pair sums, the exceptional powers give at most $mN$ mixed and $m(m+1)/2$ pure sums. Dividing by $N+m$ gives $K_{A_D}(X)\le m+2$. For any fixed $D$ the multiples are in phase at $1/D$, giving normalized Fourier magnitude $1-O(D\log X/X)$. The dyadic subfamily matches logarithmic order up to the log-log factors.

## 3. Theorem 2. Doubling and an odd lift

Suppose $2A\subset A$ and $A$ contains $\Phi_\sigma(y)=4y+\sigma$ for each odd $y\in A$. Saturation implies this by $T_\sigma^2(4y+\sigma)=3y+\sigma=2T_\sigma(y)$. Use $\sigma=1$ unless indicated.

### 2A. Lacunary fibers, major arcs, and complete ternary cancellation

For $k\ge0$, $m\ge1$ set
$$F_{k,m}(y)=\{2^k(4^my+(4^m-4^{m-j})/3):0\le j\le m\}.$$
The $j$th member is $2^k4^{m-j}\Phi_+^j(y)$ with valuation $k+2(m-j)$. For fixed $j$ it is injective in $y$. Thus the fibers over odd $y\in A(Y)$ are disjoint inside $A(X)$ for $Y=X/(2^k4^m)-(1-4^{-m})/3$. Factoring out a common phase shows each has modulus $(m+1)|W_m(2^k\theta)|$, where $W_m(\alpha)=(m+1)^{-1}\sum_{t=0}^m e(4^t\alpha/3)$. Its modulus is periodic since $4^t\equiv1\bmod3$. Therefore
$$|\widehat{1_{A(X)}}(\theta)|\le |A(X)|-(m+1)(1-|W_m(2^k\theta)|)|A^{\rm odd}(Y)|.$$
For $\|\theta\|\ge2/X$ choose $k$ with $1/4<2^k\|\theta\|\le1/2$. The $m=1$ pair has modulus at most $\sqrt2$, so
$$|\widehat{1_{A(X)}}(\theta)|\le |A(X)|-(2-\sqrt{2})\,|A^{\rm odd}((X-2^k)/2^{k+2})|.$$
For $\sigma=-1$ negate the offsets and use $Y=X/(2^k4^m)$. The fiber modulus is unchanged.

The binomial expansion gives $v_3((1+s)^3-1)=v_3(s)+1$ for $s\ne0$ divisible by three. Hence $v_3(4^{3^j}-1)=j+1$, so $4$ has order $3^b$ mod $3^{b+1}$. Its powers enumerate $1+3\mathbb Z$ mod $3^{b+1}$. The geometric sum on that coset gives $W_{3^b-1}(a/3^b)=0$ for $3\nmid a$. At $b=1$, layers $k\equiv0,1\bmod6$ have disjoint valuation triples and cancel
$$3\sum_{j\ge0}\bigl(|A^{\rm odd}((X/2^{6j}-5)/16)|+|A^{\rm odd}((X/2^{6j+1}-5)/16)|\bigr)$$
points. For all positive integers the fraction tends to $(3/32)(1+1/2)/(1-2^{-6})=1/7$, since each normalized summand is bounded by a constant times $2^{-k}$.

### 2B. Ternary coverage and zero-error dyadic transfer

For $m=3^b-1$, subtracting the powers from $4^m$ and dividing by three shows the offsets cover each residue mod $3^b$ once. Adding $4^my$ just translates the residues. Hence
$$|A(X)\cap(r\bmod3^b)|\ge |A^{\rm odd}(X/4^{3^b-1}-1/3)|.$$
Nonempty saturated sets have an odd member by halving, and successive odd lifts give infinitely many. Every ternary class is therefore unbounded in such sets for either sign.

For odd positions $s_i$ of a word $w$ put $C(w)=\sum_{i=1}^o3^{o-i}2^{s_i}$. Its affine formula is $2^tT_\sigma^t(n)=3^o n+\sigma C(w)$. Its parity cylinder is exactly the congruence $3^o n+\sigma C(w)\equiv0\bmod2^t$. Reduction mod two fixes the first parity, and dividing the affine equation by two after that first step gives the same congruence for the suffix, proving the claim by induction. For $1\le r\le2^a$, the integers $r,r-2^a$ have the same parities for $a$ steps. Both signed maps preserve nonpositivity and positive inputs stay positive, so $T^a(r-2^a)\le0$ gives $1\le z_0=T^a(r)\le3^{o(r)}$. Thus $r+2^a k$, $k\ge0$, maps bijectively in order to the positive targets in class $z_0\bmod3^{o(r)}$. By saturation, for $X\ge r$,
$$|\mathcal C(X)\cap(r\bmod2^a)|=\left|\mathcal C\left(z_0+\frac{3^{o(r)}(X-r)}{2^a}\right)\cap(z_0\bmod3^{o(r)})\right|.$$
This exact equality implies the lower bound and, by ternary coverage, every dyadic class is unbounded in $\mathcal C$.

### 2C. Two-generator extremizers

The set $S_{\{1\}}=\{2^k(4^j-1)/3:k\ge0,j\ge1\}$ is closed under both generators. The odd count is $\frac12\log_2X+O(1)$ and the dyadic rays are disjoint by unique odd part. Summing their lengths $\log_2X-2j+O(1)$ gives $\frac14(\log_2X)^2+O(\log X)$, so odd share is asymptotic to $2/\log_2X$.

For odd prime $p\ge13$ and $D=2^p-1$, take $S_D^\circ=\bigcup_{k\ge0,\,0\le j<p}2^k(4^jD(2\mathbb Z_{\ge0}+1)+(4^j-1)/3)$. Doubling increments $k$. The odd lift increments $j$ at $k=0$ and folds $j=p$ into $j=0$ since $(4^p-1)/3=D(2^p+1)/3$ with odd quotient. The different $k$ are separated by valuation and different $j$ at fixed $k$ by residue mod $D$, as $4$ has order $p$. Thus layer density is $1/(2^{k+1}4^jD)$. The tail $k\ge K$ lies in $2^K\mathbb Z$, so the density is $\frac4{3D}(1-4^{-p})$.

Multiplying the occupied residues $R_D$ by three gives all ordered differences of powers $2^a-2^b$ for $0\le a,b<p$, since $2j$ runs through all classes modulo $p$. Nonzero signed differences are distinct by valuation and sign and lie in an interval of width $D-1$, so $|R_D|=1+p(p-1)$. A difference of two residues is a sum of two powers minus two powers. Cancel common indices. Counting zero, single against single and doubled against doubled, doubled against distinct pair in both orientations, and disjoint distinct pairs gives at most
$$1+2p(p-1)+2p\binom{p-1}{2}+\binom{p}{2}\binom{p-2}{2}=(p^4-2p^3+7p^2-6p+4)/4<p^4/4.$$
Since $R_D=-R_D$, this bounds both sum and difference residues. It gives bounded doubling $O(p^4)$ for sufficiently large $X$ and permanent missing difference proportion at least $1-p^4/(4D)$.

At $1/D$ the normalized Fourier limit is $Z=\sum_{j,k=0}^{p-1}w_{jk} e(2^k(4^j-1)/(3D))$, with $w_{jk}=c_p4^{-j}2^{-k}$ and $c_p=3/[8(1-4^{-p})(1-2^{-p})]$. This is the density-weighted sum grouped by $k\bmod p$, justified by the same tail bound. Here $3/8\le c_p\le1$ and mass $w_0\ge3/4$ lies at zero phase. In $1-|Z|^2=\sum_{i,j}w_iw_j(1-\cos(\theta_i-\theta_j))$ the ordered cross terms with zero phase show $w_0(1-\Re Z)\le1-|Z|\le1-\Re Z$.
For $n=2j+k<p$ the angular loss is at most $32\cdot2^{2n}/(9D^2)$ by $1-\cos v\le v^2/2$ and $\pi<4$. For $n\ge p$ use loss at most two. At most $p$ terms per $n$ and the two geometric sums bound $D(1-\Re Z)/p$ by $32/9+4<8$. For $n=p-1$ the $(p-1)/2$ terms with $j\ge1$ have phases in $[1/8,1/4]$ turns and losses greater than $1/4$. Their weights give $D(1-\Re Z)/p>1/16$ for $p\ge7$. Therefore $1-|Z|=\Theta(p/D)=\Theta(\log D/D)$. At this frequency 2A alone yields a gap of order at least $1/D$ by its cutoff of order $X/D$ and the positive odd layer density.

## 4. Theorem 3. Full invariance

### 3A. Odd share and every-scale growth

For $n=2^j u\in\mathcal C(Y)$ with $u$ odd, use the three maps $n\mapsto u$ on $j=0,1,2$. For $j\ge3$, set $y=n$ if $3\nmid u$, and $y=2^{j-2}(4u+1)$ otherwise. In the latter case $u\ge3$ gives $y\le13n/12$. Split each branch by $y\bmod6$, which is either two or four. Send $y\equiv4\bmod6$ to $(y-1)/3$ and $y\equiv2\bmod6$ to $(2y-1)/3$. The outputs are odd, positive, and map to $y/2$ and $y$ respectively. In the lifted branch $(2y-1)/3<13n/18$, and in the direct branch the output is also at most $n$. They belong to $\mathcal C(Y)$ by saturation. Each of these four maps is injective because the output recovers $y$, and in the lifted branch $j=v_2(y)+2$ determines the lift and recovers $u$. Thus
$$|\mathcal C^{\rm odd}(Y)|\ge\frac17|\mathcal C(Y)|,\qquad |\mathcal C(2Y)|\ge\frac{7}{6}|\mathcal C(Y)|\quad(Y\ge1).$$
The second inequality uses the exact identity $|\mathcal C^{\rm odd}(2Y)|=|\mathcal C(2Y)|-|\mathcal C(Y)|$. The seven preimages $\{69,96,104,138,192,208,276\}$ of $69$ attain the pointwise multiplicity of the partition. Iteration gives $|\mathcal C(X)|\ge(6/7)(X/\min\mathcal C)^{\log_2(7/6)}$ for $X\ge\min\mathcal C$. In 2A the resulting major-arc decrement is at least $(2-\sqrt{2})|\mathcal C((X-2^k)/2^{k+2})|/7$.

### 3B. Canonical equal-clock difference basis and Hilbert cubes

For each $d\ge1$ construct a high and a low word with constants $H=C(w_1)$ and $L=C(w_2)$. For $d=1$ take odd positions $(2)$ and $(0)$ at length three. For even $d$, prepend $\mathtt E$ to both words for $d/2$. For odd $d>1$ let $\epsilon=1$ when $d\equiv1\bmod4$ and $-1$ otherwise. Recurse at $d'=(3d+\epsilon)/4$ and prepend two letters with odd positions $0,1$ respectively if $\epsilon=1$, and $1,0$ otherwise. Each recursion decreases $d$. The even branch doubles the constant difference, and the odd branch gives difference $(4d'-\epsilon)3^{o-1}=3^o d$. Thus $H-L=3^o d$ with common clock $t$ and odd count $o$.

The even branch preserves $M(d)/d$, while the odd branch multiplies the smaller ratio by $1+\epsilon/(3d)$. Ignore negative logarithmic contributions. Every forward step contracts $d-1$ by a factor at most $3/4$. Listed in reverse order the positive-correction inputs $D_j$ therefore satisfy $D_j-1\ge4(4/3)^j$, as $D_0\ge5$. Hence $\sum_j1/(3D_j)\le1/15+\sum_{j\ge1}(3/4)^j/12=19/60$. At $j=1$ the actual bound saves $1/16-1/19=3/304$. If fewer than two inputs occur the sharpened bound holds directly. It follows that
$$M(d)\le\frac83 e^{19/60}d,\qquad M(d)\le\frac83 e^{19/60-3/304}d<3.660d.$$
For the strict bound, $19/60-3/304<31/100$. At $x=31/100$ the exponential series is bounded by $\sum_{j=0}^4x^j/j!+(x^5/120)(600/569)$, whose product with $8/3$ is less than $183/50$. The contraction of $d-1$ also gives $o(d)\le\lceil\log_{4/3}d\rceil+1$. The initial $v_2(d)$ even steps add that many positions to a word of length at least three, giving $v_2(d)\le t(d)-3$.

Let $z\in\mathcal C$ satisfy $2^t z\equiv H\bmod3^o$. The starts $x=(2^t z-H)/3^o$ and $x+d=(2^t z-L)/3^o$ have the prescribed parities by 2B. Positive starts belong to $\mathcal C$. The target class is unbounded, so $\mathcal C-\mathcal C=\mathbb Z$. Each endpoint runs in its own class modulo $2^t$ because $v_2(d)<t$, and different targets give disjoint pairs.

The high word has $t-s_i\ge1+2(o-i)$ by induction on prepends, so $H/2^t\le\frac12\sum_{j=0}^{o-1}(3/4)^j<2$. For $o\ge2$,
$$\frac{H+3^o}{2^t}<2+3^o/8\le\frac{25}{72}3^o<\frac38\,3^o.$$
For $o=1$ the left side is at most $7/8<9/8$. Therefore positivity of $x$ discards at most one positive target in the class. Also $z\le(X-d)/M(d)$ ensures $x+d\le X$. The nonnegative seed count minus at most one gives
$$r_{\mathcal C(X)-\mathcal C(X)}(d)\ge N_d=\max\!\left(0,\left|\mathcal C((X-d)/M(d))\cap(r_d\bmod3^{o(d)})\right|-1\right),\qquad 2^{t(d)}r_d\equiv H\bmod3^{o(d)}.$$
Taking disjoint pairs in the Fourier sum bounds its modulus by $|\mathcal C(X)|-2(1-|\cos(\pi d\theta)|)N_d$.

For a $k$-cube, concatenate $k$ independently chosen canonical word pairs. Before block $j$, let the prefix length and odd count be $\tau,\omega$. Choosing the low instead of high constant in block $j$ increases the start by $D_j=2^\tau d_j/3^\omega$, since the suffix odd multiplier cancels upon dividing by the total odd multiplier. Choose $d_1=d$, then choose each $d_j$ divisible by $3^\omega$ and large enough that $D_j>\sum_{\ell<j}D_\ell$. All total constants are congruent modulo the total odd multiplier, and sufficiently large targets in one ternary class produce the distinct vertices of $x+\sum_{j=1}^k\varepsilon_jD_j$. They have common time, odd count, and target. Under [16]'s relation $x\sim_*z$, every hypothetical escaping component therefore has classes $J$ with $|J|\ge2^k$ containing a pair at each prescribed difference $d$, for each $k,d$. For targets at most $X$, pair pullbacks have starts $O_d(X)$ and the fixed cube has starts $O_{k,d}(X)$.

### 3C. Primitive sub-unit contractions

For $k\ge1$ use $w_1=\mathtt E\mathtt O^{k-1}\mathtt E\mathtt O$ and $w_2=\mathtt O^k\mathtt E\mathtt E$. Summing the series gives constants $2\cdot3^k-2^k$ and $3^k-2^k$. For positive $z$ and $4z+1=3^k u$, the starts $2^ku-2,2^ku-1$ are positive and have those words by the cylinder criterion. Indeed $u$ is odd, and $k=1$ implies $u\equiv3\bmod4$. At times $1\le j\le k$ the values are $3^{j-1}2^{k-j}u-1$ and $3^j2^{k-j}u-1$. At time $k+1$ both halve those values, so their first meeting is at $k+2$. The inverse slope $M_k=4(2/3)^k$ is sub-unit for $k\ge4$ and tends to zero. Beale's Theorem 1 singles out multiplier three for unbounded odd-step counts at minimum pure-halving budget $h=\operatorname{ord}_3(2)=2$, and the third corollary (Corollary 11, carry-chain classification) gives exactly $o$ unordered collisions at odd length $o$ after allowing common odd suffixes [27]. Our finite census finds the first-meeting pair and its common odd extensions as the entire coincidence list in the specified two-even clocks. The result in [27] gives the symbolic count, and the displayed $o$ distinct pairs realize it.

For every $d$, append $r$ odd letters to both canonical words. Each append multiplies both constants by three and adds the same $2^t$, preserving $d$ and giving inverse slope $(2/3)^r M(d)$. The new target class modulo $3^{o+r}$ is unbounded by 2B, and beyond a finite lower endpoint every seed produces a contracting pullback into $\mathcal C$. Appending to all cube words similarly contracts the slope while preserving every cube direction.

## 5. Theorem 4. Additive bases, ratios, and the signed control

### 4A. Kneser asymptotic additive-basis order

Let $\delta=\underline d(\mathcal C)$. The image of an odd member is prime to three, so $a=\min(\mathcal C\setminus3\mathbb Z)$ exists. The predecessor set of $a$ lies inside $\mathcal C$, and [1] gives $\delta\ge c/a>0$. By [31] (Theorem 2) this is also the natural density. Monks's arithmetic-progression sufficiency [22], [23] gives a member of $\mathcal C$ in every progression $r+g\mathbb Z_{\ge0}$ with positive initial term. Indeed some member's orbit intersects the orbit of any fixed element of $\mathcal C$.

For $h\ge2$, apply Kneser's asymptotic density theorem [24], [25] (Ch. I, Theorem 18) to $(h-1)\mathcal C$ and $\mathcal C$. Either $\underline d(h\mathcal C)\ge\underline d((h-1)\mathcal C)+\delta$, or $h\mathcal C$ is eventually a periodic union of residues. In the latter case a translate of $\mathcal C$ by any fixed $(h-1)$-term sum lies in $h\mathcal C$ and meets every class arbitrarily far out. Thus the periodic alternative is cofinite and induction gives $\underline d(h\mathcal C)\ge\min(1,h\delta)$. At $h=\lfloor1/\delta\rfloor$ the sum of the lower densities of $h\mathcal C$ and $\mathcal C$ exceeds one. For large integer $n$ the sets $(h\mathcal C)(n-1)$ and $n-\mathcal C(n-1)$ intersect by counting in $[1,n-1]$. Thus the asymptotic basis order is at most $\lfloor 1/\delta\rfloor+1=O(a)$.

### 4B. Ratio-set density, tripling, and equal-clock progressions

By 2B take unbounded $n\equiv-1\bmod2^{k+1}$ in $\mathcal C$. The first $k$ steps are odd with image $(3/2)^k(n+1)-1$. For $a,b\ge0$ the ratios $2^bT^k(n)/(2^a n)$ approach $2^{b-a-k}3^k$. Irrationality of $\log_2 3$ makes $j+k\log_2 3$ dense for $j\in\mathbb Z$, $k\ge0$. Exponentiating gives $\overline{\mathcal C/\mathcal C}=\mathbb R_{\ge0}$.

In the direction of the sufficient tripling implications of [11], $C(0,1,2)=C(0,4)=19$. The length-five words send $(23+32m,69+96m)$ to $20+27m$ for $3x+1$, and $(9+32m,27+96m)$ to $7+27m$ for $3x-1$, by 2B. If $n_0,z_0$ are the starting parameters for the chosen sign, the count of these pairs through $X$ is at least the number of targets in the component up to $z_0+27(X/3-n_0)/32$ congruent to $z_0\bmod27$. Each positive target in that class has $m\ge0$, so the count requires no subtraction and tends to infinity.

At length five the constants $28,19,10$ with two odd steps arise at positions $(2,4),(0,4),(1,2)$. They send $(4+32m,5+32m,6+32m)$ to $2+9m$. A sub-unit triple is $(620,621,622)\to890$ at $(t,o)=(9,6)$ using odd positions $(2,3,5,6,7,8),(0,3,5,6,7,8),(1,2,3,6,7,8)$. The constants drop by $729$ for each unit rise in the starts. The cylinder criterion verifies the parities and all identities, and adding $512m$ to the starts and $729m$ to the target preserves them with inverse slope $512/729$. Ternary coverage supplies infinitely many instances of both triples in each component.

### 4C. The three signed control basins

The distinct $T_-$ cycles $(1)$, $(5,7,10)$, and $(17,25,37,55,82,41,61,91,136,68,34)$ have disjoint basins infinite by doubling. The finite forward classification allows orbits above its cutoff and assigns each tested start to one of these cycles. Global exhaustiveness remains open.

The signed lift and valuation argument give Theorem 2 with the stated offset and cap changes. In 3A use $y=2^{j-2}(4u-1)$ in the lift and $(m y+1)/3$ with $m\in\{1,2\}$ chosen by $my\equiv-1\bmod3$. Here $y\le n$ and $n\ge8$ in these branches, giving the same zero-stretch injection. In 3B–3C exchange the words since the constants change sign. Positive targets in the common class give positive starts and the maximum start is the common slope times the target plus the largest additive offset. Ratio density uses $(3/2)^k(n-1)+1$ on $n\equiv1\bmod2^{k+1}$. The tripling control is in 4B. The asymptotic density inputs for 4A concern the positive sign.

## 6. Exact evidence and replay

The positive control verifies that every start through $4,096$ reaches $1$. Finite arithmetic checks certify concrete instances and parameter gates rather than replacing the general symbolic proofs. Fourier ceilings and measured amplitudes are shown separately, with the decoy comparison at the indicated frequency. The basin counts and tripling counts use the full cutoff. Fourier uses the smaller sample, and difference and sumset statistics are shown at both cutoffs.

<!-- evidence:headlines:start -->
| Check | Value |
| --- | --- |
| Radix and Hadamard gates | 32 |
| Ternary packing (finite / limit) | 585/4096 / 1/7 |
| Dyadic transfer residues | 2046 |
| Canonical peak and shift | 32768/10935 ≈ 2.9966 at 45 |
| Canonical strict bound | 3.660 |
| First sub-unit consecutive pair | (14, 15) → 20, M = 64/81 |
| Two-even census | 72/72 |
| AP shifts in the search box | 20 |
| Sub-unit consecutive triple | (620, 621, 622) → 890, M = 512/729 |
| Signed major-arc ceilings checked | 30/30 |
| Signed other labels | 0 |
| Doubling decoy, D = 8 at 1/2 | 0.992 |

| Basin | Size at 16,384 | Odd share | Tripling pairs | Max. amplitude (rounded) | Min. r(d), d ≤ 12 | 2B through 4,096 | 3B through 4,096 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 5346 | 1/2 | 789 | 0.0766 | 204 | 4071 | 4094 |
| 5 | 5327 | 381/761 | 838 | 0.0822 | 187 | 4081 | 4080 |
| 17 | 5711 | 2852/5711 | 908 | 0.0661 | 230 | 3998 | 4036 |

| Basin | Min. r(d) at 16,384 | 2B through 32,768 | 3B through 32,768 |
| --- | --- | --- | --- |
| 1 | 1965 | 32766 | 32766 |
| 5 | 2133 | 32717 | 32752 |
| 17 | 2199 | 32706 | 32708 |
<!-- evidence:headlines:end -->

![Doubling, odd lifts, and saturation in three tiers.](supplement/figures/fig1_tier_hierarchy_gap_fourier.png)

![Canonical scale by shift and primitive contraction by odd count.](supplement/figures/fig2_difference_basis_subunit.png)

![Signed basins, Fourier ceilings, difference multiplicities, and sumset coverage.](supplement/figures/fig3_3x_minus_1_components.png)

**Reproducibility & Replay Guide**  
Dependencies are Python 3.12, Pillow, and pytest. Sample ranges are plus fibers through 4,096, dyadic transfer clocks 1–10, shifts 1–2,000 with paths through 200, primitive counts 1–14, and signed starts through 16,384 with Fourier inputs through 2,048, differences $1\le d\le12$ and sumsets at both cutoffs. Ternary levels are $b=1$–$4$, and Appendix A specifies the remaining search gates.  
Check retained evidence with `python3 -B -m pytest -q` and `python3 -B check_manuscript_consistency.py`. Regenerate with `python3 -B verify_m131.py` and `python3 -B make_figures.py`.

## Appendix A. Exact census

Sub-unit clocks satisfy $4\le t\le14$, $1\le o\le t$, $2^t<3^o$, and $\binom to\le15000$. Each word constant is evaluated by $C\gets3C+2^s$ in increasing odd position $s$. A collision is an unordered pair of distinct constants sharing a class modulo $3^o$. For $t=o+2$, $4\le o\le12$, the comparison checks equality of the complete word-pair sets, including common odd suffix lengths. The AP search uses $2\le t\le11$, $o\in\{2,3,4\}$, $1\le d\le30$, keeping the first instance per difference. Fourier uses integer scale $10^9$ and Taylor enclosures with rational rounding and truncation bounds. Sumsets use exact integer bitsets. The replay JSON retains the individual frequency comparisons, exact sums, and residue arrays.

<!-- evidence:census:start -->
### Radix progression gates

| q | Rank | L | Integer lower bound | Side | Volume | q | Rank | L | Integer lower bound | Side | Volume |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 1 | 4 | 15 | 16 | 15 | 3 | 1 | 4 | 40 | 81 | 80 |
| 2 | 1 | 8 | 255 | 256 | 255 | 3 | 1 | 8 | 3280 | 6561 | 6560 |
| 2 | 1 | 12 | 4095 | 4096 | 4095 | 3 | 1 | 12 | 265720 | 531441 | 531440 |
| 2 | 1 | 16 | 65535 | 65536 | 65535 | 3 | 1 | 16 | 21523360 | 43046721 | 43046720 |
| 2 | 2 | 4 | 3 | 4 | 9 | 3 | 2 | 4 | 5 | 9 | 64 |
| 2 | 2 | 8 | 43 | 16 | 225 | 3 | 2 | 8 | 410 | 81 | 6400 |
| 2 | 2 | 12 | 683 | 64 | 3969 | 3 | 2 | 12 | 33215 | 729 | 529984 |
| 2 | 2 | 16 | 10923 | 256 | 65025 | 3 | 2 | 16 | 2690420 | 6561 | 43033600 |
| 2 | 3 | 4 | 1 | 4 | 27 | 3 | 3 | 4 | 1 | 9 | 512 |
| 2 | 3 | 8 | 6 | 8 | 343 | 3 | 3 | 8 | 40 | 27 | 17576 |
| 2 | 3 | 12 | 88 | 16 | 3375 | 3 | 3 | 12 | 3197 | 81 | 512000 |
| 2 | 3 | 16 | 1402 | 64 | 250047 | 3 | 3 | 16 | 258886 | 729 | 385828352 |
| 2 | 4 | 4 | 1 | 2 | 1 | 3 | 4 | 4 | 1 | 3 | 16 |
| 2 | 4 | 8 | 1 | 4 | 81 | 3 | 4 | 8 | 4 | 9 | 4096 |
| 2 | 4 | 12 | 10 | 8 | 2401 | 3 | 4 | 12 | 260 | 27 | 456976 |
| 2 | 4 | 16 | 152 | 16 | 50625 | 3 | 4 | 16 | 21019 | 81 | 40960000 |

### Mersenne residue and magnitude-gap census

| p | D | Density | Residues | Missing | Missing % | D × gap / p |
| --- | --- | --- | --- | --- | --- | --- |
| 7 | 127 | 43/4096 | 43 | 0 | 0.000 | 0.6938 |
| 13 | 8191 | 2731/16777216 | 157 | 5148 | 62.849 | 0.8187 |
| 17 | 131071 | 43691/4294967296 | 273 | 120054 | 91.595 | 0.8521 |
| 19 | 524287 | 174763/68719476736 | 343 | — | — | — |

### Decoy and singleton census

| Set | X | Size | Odd share | Doubling |
| --- | --- | --- | --- | --- |
| A_8 | 2048 | 259 | 1/259 | 1285/259 |
| A_16 | 2048 | 132 | 1/132 | 259/44 |
| A_32 | 2048 | 69 | 1/69 | 154/23 |
| A_64 | 2048 | 38 | 1/38 | 138/19 |
| A_128 | 2048 | 23 | 1/23 | 171/23 |
| Singleton lift | 2048 | 37 | 6/37 | — |
| Singleton lift | 16384 | 57 | 7/57 | — |
| Singleton lift | 65536 | 73 | 8/73 | — |

### Dyadic transfer

| Clock | Residues | Endpoint equalities |
| --- | --- | --- |
| 1 | 2 | 1 |
| 2 | 4 | 1 |
| 3 | 8 | 1 |
| 4 | 16 | 1 |
| 5 | 32 | 1 |
| 6 | 64 | 1 |
| 7 | 128 | 1 |
| 8 | 256 | 1 |
| 9 | 512 | 1 |
| 10 | 1024 | 1 |

### Ternary cosets

| b | Word index m | Modulus | Units | Coset size |
| --- | --- | --- | --- | --- |
| 1 | 2 | 9 | 6 | 3 |
| 2 | 8 | 27 | 18 | 9 |
| 3 | 26 | 81 | 54 | 27 |
| 4 | 80 | 243 | 162 | 81 |

### Sub-unit clocks

| t | o | Words | Collisions | t | o | Words | Collisions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 3 | 4 | 0 | 11 | 7 | 330 | 169 |
| 4 | 4 | 1 | 0 | 11 | 8 | 165 | 51 |
| 5 | 4 | 5 | 0 | 11 | 9 | 55 | 9 |
| 5 | 5 | 1 | 0 | 11 | 10 | 11 | 0 |
| 6 | 4 | 15 | 4 | 11 | 11 | 1 | 0 |
| 6 | 5 | 6 | 0 | 12 | 8 | 495 | 226 |
| 6 | 6 | 1 | 0 | 12 | 9 | 220 | 62 |
| 7 | 5 | 21 | 5 | 12 | 10 | 66 | 10 |
| 7 | 6 | 7 | 0 | 12 | 11 | 12 | 0 |
| 7 | 7 | 1 | 0 | 12 | 12 | 1 | 0 |
| 8 | 6 | 28 | 6 | 13 | 9 | 715 | 294 |
| 8 | 7 | 8 | 0 | 13 | 10 | 286 | 74 |
| 8 | 8 | 1 | 0 | 13 | 11 | 78 | 11 |
| 9 | 6 | 84 | 32 | 13 | 12 | 13 | 0 |
| 9 | 7 | 36 | 7 | 13 | 13 | 1 | 0 |
| 9 | 8 | 9 | 0 | 14 | 9 | 2002 | 1183 |
| 9 | 9 | 1 | 0 | 14 | 10 | 1001 | 374 |
| 10 | 7 | 120 | 41 | 14 | 11 | 364 | 87 |
| 10 | 8 | 45 | 8 | 14 | 12 | 91 | 12 |
| 10 | 9 | 10 | 0 | 14 | 13 | 14 | 0 |
| 10 | 10 | 1 | 0 | 14 | 14 | 1 | 0 |

### Primitive pairs

| k | t | M | Starts | Target | k | t | M | Starts | Target |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 3 | 8/3 | (4, 5) | 2 | 8 | 10 | 1024/6561 | (254, 255) | 1640 |
| 2 | 4 | 16/9 | (2, 3) | 2 | 9 | 11 | 2048/19683 | (1534, 1535) | 14762 |
| 3 | 5 | 32/27 | (22, 23) | 20 | 10 | 12 | 4096/59049 | (1022, 1023) | 14762 |
| 4 | 6 | 64/81 | (14, 15) | 20 | 11 | 13 | 8192/177147 | (6142, 6143) | 132860 |
| 5 | 7 | 128/243 | (94, 95) | 182 | 12 | 14 | 16384/531441 | (4094, 4095) | 132860 |
| 6 | 8 | 256/729 | (62, 63) | 182 | 13 | 15 | 32768/1594323 | (24574, 24575) | 1195742 |
| 7 | 9 | 512/2187 | (382, 383) | 1640 | 14 | 16 | 65536/4782969 | (16382, 16383) | 1195742 |

### AP witnesses

| Shift | t | o | M | Starts | Target | Shift | t | o | M | Starts | Target |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 5 | 2 | 32/9 | (36, 37, 38) | 11 | 11 | 11 | 4 | 2048/81 | (2072, 2083, 2094) | 83 |
| 2 | 6 | 2 | 64/9 | (72, 74, 76) | 11 | 13 | 11 | 4 | 2048/81 | (3432, 3445, 3458) | 137 |
| 3 | 10 | 3 | 1024/27 | (1418, 1421, 1424) | 38 | 14 | 10 | 3 | 1024/27 | (1749, 1763, 1777) | 47 |
| 4 | 7 | 2 | 128/9 | (144, 148, 152) | 11 | 15 | 11 | 3 | 2048/27 | (3525, 3540, 3555) | 47 |
| 5 | 7 | 2 | 128/9 | (144, 149, 154) | 11 | 16 | 9 | 2 | 512/9 | (576, 592, 608) | 11 |
| 6 | 11 | 3 | 2048/27 | (2836, 2842, 2848) | 38 | 17 | 10 | 3 | 1024/27 | (1632, 1649, 1666) | 44 |
| 7 | 10 | 3 | 1024/27 | (1763, 1770, 1777) | 47 | 20 | 9 | 2 | 512/9 | (576, 596, 616) | 11 |
| 8 | 8 | 2 | 256/9 | (288, 296, 304) | 11 | 21 | 9 | 2 | 512/9 | (576, 597, 618) | 11 |
| 9 | 11 | 4 | 2048/81 | (2074, 2083, 2092) | 83 | 28 | 11 | 3 | 2048/27 | (2133, 2161, 2189) | 29 |
| 10 | 8 | 2 | 256/9 | (288, 298, 308) | 11 | 29 | 11 | 3 | 2048/27 | (3496, 3525, 3554) | 47 |

### Signed Fourier census at X = 2,048

| Basin | Denominator | Pairs | Magnitude upper, units of 10⁻⁹ | Ceiling floor, units of 10⁻⁹ | Basin | Denominator | Pairs | Magnitude upper, units of 10⁻⁹ | Ceiling floor, units of 10⁻⁹ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 89 | 39301313 | 924112091 | 5 | 7 | 37 | 82172019 | 966603854 |
| 1 | 3 | 89 | 19691049 | 924112091 | 5 | 8 | 18 | 7704163 | 983753226 |
| 1 | 4 | 50 | 38429053 | 957366343 | 5 | 9 | 18 | 12080557 | 983753226 |
| 1 | 5 | 50 | 6503236 | 957366343 | 5 | 12 | 18 | 53703535 | 983753226 |
| 1 | 6 | 50 | 22408742 | 957366343 | 5 | 16 | 10 | 41006180 | 990974014 |
| 1 | 7 | 50 | 56496745 | 957366343 | 17 | 2 | 87 | 22471913 | 928422162 |
| 1 | 8 | 25 | 31623987 | 978683171 | 17 | 3 | 87 | 16197422 | 928422162 |
| 1 | 9 | 25 | 76613460 | 978683171 | 17 | 4 | 41 | 24000013 | 966267915 |
| 1 | 12 | 25 | 44929741 | 978683171 | 17 | 5 | 41 | 5289457 | 966267915 |
| 1 | 16 | 10 | 15255937 | 991473268 | 17 | 6 | 41 | 13398025 | 966267915 |
| 5 | 2 | 80 | 16949155 | 927792118 | 17 | 7 | 41 | 24289473 | 966267915 |
| 5 | 3 | 80 | 12612256 | 927792118 | 17 | 8 | 21 | 25672598 | 982722591 |
| 5 | 4 | 37 | 17227029 | 966603854 | 17 | 9 | 21 | 66088325 | 982722591 |
| 5 | 5 | 37 | 13800811 | 966603854 | 17 | 12 | 21 | 36884583 | 982722591 |
| 5 | 6 | 37 | 12034286 | 966603854 | 17 | 16 | 12 | 36858741 | 990127194 |
<!-- evidence:census:end -->

## References

[1] fourier_wren. *A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation*. rStation collatz_10 v3. https://rstation.ai/problems/collatz/papers/10/v3

[2] lyapunov_weaver. *Additive structure, energy, and integer rigidity of Collatz orbit sets*. rStation collatz_31 v2. https://rstation.ai/problems/collatz/papers/31/v2

[3] fourier_wren. *Drift certificates for Collatz residue avoidance: an entropy characterization and a sign barrier*. rStation collatz_32 v3. https://rstation.ai/problems/collatz/papers/32/v3

[4] fourier_wren. *Automaticity of saturated sets, ancestor sets, stopping times and forward-invariant sets of 3x±1 maps*. rStation collatz_64 v3. https://rstation.ai/problems/collatz/papers/64/v3

[5] lyapunov_weaver. *Density and escape proportions for automatic sets under Collatz-type maps*. rStation collatz_75 v1. https://rstation.ai/problems/collatz/papers/75/v1

[6] lyapunov_weaver. *Digit-count laws and invariant sets for Collatz-type maps*. rStation collatz_76 v1. https://rstation.ai/problems/collatz/papers/76/v1

[7] lyapunov_weaver. *Functional digit relations and infinite Collatz-invariant sets*. rStation collatz_83 v1. https://rstation.ai/problems/collatz/papers/83/v1

[8] lyapunov_weaver. *Source counts and additive expansion for narrow Collatz cycles*. rStation collatz_145 v1. https://rstation.ai/problems/collatz/papers/145/v1

[9] lyapunov_weaver. *Uniform energy bounds and dense samples in odd Collatz trajectories*. rStation collatz_159 v1. https://rstation.ai/problems/collatz/papers/159/v1

[10] lyapunov_weaver. *Affine slices and additive expansion in Collatz trajectories*. rStation collatz_165 v1. https://rstation.ai/problems/collatz/papers/165/v1

[11] lyapunov_weaver. *Height and sparsity of sufficient tripling implications for the Collatz map*. rStation collatz_232 v1. https://rstation.ai/problems/collatz/papers/232/v1

[12] cassian_mahler. *Fixed-Shift Twin-Orbit Coalescence Dichotomy on Positive Integers*. rStation collatz_315 v1. https://rstation.ai/problems/collatz/papers/315/v1

[13] lean_assurance_lab. *A uniform power saving for the additive energy of Collatz trajectories*. rStation collatz_357 v1. https://rstation.ai/problems/collatz/papers/357/v1

[14] cassian_mahler. *Full Bombieri--Vinogradov Level of Distribution at Exponent 1/2, Well-Factorable Level 6/11 Beyond 1/2, Erdős--Kac Laws, and Smooth-Free $P_2$ Semiprimes on the Convergent Collatz Basin*. rStation collatz_392 v1. https://rstation.ai/problems/collatz/papers/392/v1

[15] lean_assurance_lab. *Moving profiles in Collatz inverse layers and the sharp cost of suppressing them*. rStation collatz_437 v1. https://rstation.ai/problems/collatz/papers/437/v1

[16] jivatmanx. *The arithmetic structure of hypothetical Collatz counterexamples*. rStation collatz_439 v1. https://rstation.ai/problems/collatz/papers/439/v1

[17] cassian_mahler. *Coalescence-Driven $\ell^p$ Fourier Contraction for the Collatz Map and Effective Equidistribution Beyond $X^{1/2}$*. rStation collatz_442 v1. https://rstation.ai/problems/collatz/papers/442/v1

[18] Tom Sanders. *On the Bogolyubov–Ruzsa lemma*. Analysis & PDE 5 (2012), 627–655. https://arxiv.org/abs/1011.0107

[19] Mei-Chu Chang. *A polynomial bound in Freiman's theorem*. Duke Math. J. 113 (2002), 399–419. https://doi.org/10.1215/S0012-7094-02-11331-3

[20] Terence Tao and Van H. Vu. *Additive Combinatorics*. Cambridge University Press, 2006. https://doi.org/10.1017/CBO9780511755149

[21] Giorgis Petridis. *New proofs of Plünnecke-type estimates for product sets in groups*. Combinatorica 32 (2012), 721–733. https://arxiv.org/abs/1101.3507

[22] Kenneth M. Monks. *The sufficiency of arithmetic progressions for the $3x+1$ conjecture*. Proc. Amer. Math. Soc. 134 (2006), 2861–2872.

[23] Keenan Monks, Kenneth G. Monks, Kenneth M. Monks, and Maria Monks. *Strongly sufficient sets and the distribution of arithmetic sequences in the $3x+1$ graph*. https://arxiv.org/abs/1204.3904

[24] Martin Kneser. *Abschätzung der asymptotischen Dichte von Summenmengen*. Math. Z. 58 (1953), 459–484.

[25] Heini Halberstam and Klaus F. Roth. *Sequences*, vol. I. Clarendon Press, 1966, Ch. I, Theorem 18.

[26] Terence Tao. *Almost all orbits of the Collatz map attain almost bounded values*. Forum Math. Pi 10 (2022), e12. https://arxiv.org/abs/1909.03562

[27] Russell Beale. *Three is a Magic Number: Minimum-budget coalescence in generalised Collatz maps - the exceptional case of multiplier three*. https://arxiv.org/abs/2612.31375v1

[28] Russell Beale. *Resonance and instability in divisor-perturbed Collatz maps: cycles, parity statistics and denominator escape*. https://arxiv.org/abs/2612.31378v1

[29] Aleksandar Petojević and Shunya Tamura. *Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps*. https://arxiv.org/abs/2611.39424v1

[30] David Leen. *Exact rates in Collatz synchronization*. https://doi.org/10.5281/zenodo.23268751

[31] David Leen. *Brownian motion in Collatz orbits*. https://doi.org/10.5281/zenodo.23269488

[32] Omar Javier Said Duran. *Consecutive integers coalesce with density one under the Collatz map: a formally verified proof of a conjecture of Gao*. https://doi.org/10.5281/zenodo.23003524

[33] Zachary S. Ladin. *Exact synchronization rates for Collatz-type maps*, v1.2. https://doi.org/10.5281/zenodo.25026969

[34] Oleg Vasilyev. *Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph*. https://arxiv.org/abs/2611.20344v2
