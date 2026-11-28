# Non-Unimodular Krylov Spectral-Projection Bridge Horizons and All-Order Cross-Order Rauzy Renormalization for Rational Collatz Trajectories

## 1. Problem, motivation, and main results

A finite binary prefix of length $H$ specifies a single residue class modulo $2^H$ of shortcut Collatz starts in $\mathbb Z_2$. We ask when a signed rational start $x_0=a/d$ with $\gcd(a,d)=1$, positive odd denominator $d$, and $|x_0|\le X_0$ can belong to that class. For repeated factors at arbitrary entrances, the walk-comparison criterion of [1, Theorem 2(1)] forces equality $x_t=z_P$ with a periodic rational anchor at the entrance $t$ to a sufficiently long repeated block $P^2$. For synchronized Tribonacci codings starting with offset-zero prefix squares ($t=0$), [2, Theorem 3] used double-star desubstitution, all-order linear complexity, and consecutive prefix squares to force two distinct periodic anchors at the same entrance. In general, however, an infinite substitution fixed point need not possess offset-zero prefix squares of period $p\ge 2$, and its incidence matrix $M_\sigma$ need neither be unimodular nor have an irreducible characteristic polynomial. As in [1, 2], all exclusion bounds below restrict parity itineraries of these specified substitution codings on signed rationals of bounded odd denominator rather than addressing convergence of arbitrary positive integers.

Weaver [3] proved qualitative exclusion for aperiodic linear-complexity rational itineraries, and his periodic-shadow criterion [4, Lemma 4] specializes Allikvere [5, §5] to long periodic prefix approximants. Allikvere [5, §2] also established the sharp affine height bound used below. On the graph-renormalization side, the special-factor structure of Arnoux–Rauzy and episturmian substitutions [6, 7] governs fixed-order Rauzy cores, while finite cross-order censuses on Rote [8] and Tribonacci codings leave open the all-order transition law linking consecutive factor orders $k\mapsto k+1$.

$$
\begin{aligned}
\text{Krylov minimal polynomial }\mu_{\mathbf v_0}(x)\nmid x^m(x-c)
 &\longrightarrow \text{all-depth anchor separation } z_{P_n}\ne z_{P_{n+1}},\\
\text{Supercritical Perron aspect ratio} + \text{bridge transport}
 &\longrightarrow \text{uniform odd-denominator horizon } N_n,\\
\text{Synchronized Arnoux–Rauzy coding }p_W(k)=rk+c_0
 &\longrightarrow (\boldsymbol\ell^{(k)})^T T_{k\to k+1}=(\boldsymbol\ell^{(k+1)})^T.\end{aligned}
$$

This paper establishes two main results and verifies every witness and control in exact rational and dyadic-interval arithmetic:

1. **Krylov spectral-projection dichotomy and non-unimodular bridge horizons (Lemma 3.1, Theorem 1, Proposition 3.2).** Consecutive inflated count vectors $M_\sigma^k\mathbf v_0$ and $M_\sigma^{k+1}\mathbf v_0$ are linearly independent for all $k\ge 0$ if and only if the cyclic minimal polynomial $\mu_{\mathbf v_0}(x)$ does not divide $x^m(x-c)$. Under a constant-weight injective coding $\psi_L$ with $w\log_2 3>L$ and an internal seed square $E_{n_{\mathrm{sq}}}B_{n_{\mathrm{sq}}}^2$ above the Perron aspect-ratio threshold, one walk comparison at $H_n=t_n+2p_n$ followed by $2$-adic bridge transport $N_n=\max(H_n,t_{n+1}+v_n+1)\le H_{n+1}$ excludes all positive odd denominators $d\le D$. For the determinant-$-2$ substitution $\sigma_Q=(0111,01)$ under $\psi_4=(1110,1101)$, we prove that $W_{\mathrm{quad}}[0:2]=11$ is the unique offset-zero prefix square of any period $p\ge 1$, disabling offset-zero prefix-square exclusion while one-comparison bridge transport excludes every odd $d\le 100{,}001$ at $X_0=2^{64}$ by horizon $1{,}107$ bits. Paired supercritical (`cubic_red_sup`, $830$ bits) and subcritical (`cubic_red`) reducible cubics and singular controls (`thue_morse`, $771$ bits; `periodic_collapse`) isolate the spectral-projection and aspect-ratio hypotheses.
2. **All-order cross-order Rauzy transition law (Theorem 2).** For synchronized constant-weight codings of primitive Arnoux–Rauzy substitutions of excess $r\ge 2$ and Perron root $\lambda$, suffix deletion defines at every order $k\ge k_0$ a nonnegative integer matrix $T_{k\to k+1}\in\mathbb Z_{\ge 0}^{2r\times 2r}$ satisfying $(\boldsymbol\ell^{(k)})^T T_{k\to k+1}=(\boldsymbol\ell^{(k+1)})^T$ with $|E_k|\le\mathbf 1^T\boldsymbol\ell^{(k)}\le 2r|E_k|$. This proves unconditionally that $(T_{k\to k+1})_{k\ge k_0}$ is not eventually periodic even under arbitrary row and column relabeling, exhibits arbitrarily long permutation runs between bispecial bands, and forces cumulative matrix-product growth $\lim_{k\to\infty}\|M_{k_0\to k}\|_1^{1/k}=1<\lambda$, certified across `trib4` ($8\le k\le 33$) and `tet5` ($18\le k\le 36$).

Throughout, $\theta=\log_2 3$, $X_0=2^{64}$, $D=100{,}001$, and $W[i:j]$ denotes the half-open slice from index $i$ to $j-1$.

## 2. Parity cylinders, walk comparison, and odd-reciprocal realization

On $\mathbb Z_2$, define the shortcut Collatz map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. For a signed rational start $x_0=a/d$ with $\gcd(a,d)=1$ and positive odd $d$, every iterate $x_s=T^s(x_0)$ has reduced denominator dividing $d$. For a binary word $V$ of length $m$ and weight $q=|V|_1$ with one-positions $0\le j_1<\cdots<j_q<m$, write $T_V$ for the time-ordered composition of the corresponding affine branches. When $V$ is nonempty, its anchor $z_V$ is the unique $2$-adic fixed point realizing $V^\infty$:
$$
T_V(x)=\frac{3^q x+C(V)}{2^m},\qquad
C(V)=\sum_{i=1}^q 2^{j_i}3^{q-i},\qquad
z_V=\frac{C(V)}{2^m-3^q}.
$$
A state $x\in\mathbb Z_2$ realizes $V$ if and only if $3^q x+C(V)\in 2^m\mathbb Z_2$, so two states share their first $m$ parity bits if and only if they agree modulo $2^m$. Placing the ones as late as possible ($j_i\le m-q+i-1$) gives Allikvere's sharp affine height bound [5, §2]:
$$
0\le C(V)\le 2^{m-q}(3^q-2^q).
$$
As a two-step check, $T_{01}(x)=(3x+2)/4$ has anchor $z_{01}=2$ and walk minimum $-1$, whereas $T_{10}(x)=(3x+1)/4$ has anchor $z_{10}=1$ and walk minimum $0$.

For an infinite binary word $W$, set $Q_s=|W[0:s]|_1$, $\Phi(s)=\theta Q_s-s$, and $\Phi_{\min}(s)=\min_{0\le j\le s}\Phi(j)$. Suppose $W$ begins with $E P^2$, where $t=|E|$, $p=|P|$, $q=|P|_1$, and $H=t+2p$. Specializing [1, Theorem 2(1)] to $(t,p,2p)$ when $q\theta>p$ and $\Phi_{\min}(t+p)=0$ yields, for every reduced positive odd $d$ and $|x_0|\le X_0$,
$$
\begin{aligned}
\Delta_{\mathrm{walk}}^{(C)}(t,p,2p)
 &=2p-\max(p,q\theta)-\bigl(\Phi(t)-\Phi_{\min}(t+p)\bigr)
 =H-\theta(Q_t+q),\\
\Delta_{\mathrm{walk}}^{(C)}(t,p,2p)
 &\ge \log_2\!\bigl(2d(X_0+(Q_t+q)/3)\bigr)
 \quad\Longrightarrow\quad x_t=z_P.
\end{aligned}
$$
Indeed, expanding the affine branches gives $|x_s|\le(|x_0|+Q_s/3)2^{\Phi(s)-\Phi_{\min}(s)}$. Setting $B=X_0+(Q_t+q)/3$ and $r=3^q/2^p>1$, we obtain $|x_{t+p}-x_t|\le B(1+r)2^{\Phi(t)}<2Br2^{\Phi(t)}$. Since $x_{t+p}$ and $x_t$ share $p$ parity bits, any nonzero difference has reduced numerator over $d$ of magnitude at least $2^p$. The walk inequality makes $2dBr2^{\Phi(t)}\le 2^p$, forcing $x_{t+p}=x_t$ and hence $x_t=z_P$.

For direct congruence checking at a fixed odd denominator $d$, realizing a prefix $V$ of length $H$ requires $a\equiv -d\,C(V)(3^{|V|_1})^{-1}\pmod{2^H}$. Conversely, whenever $V$ starts with `1`, $C(V)$ is odd and invertible modulo $2^H$; setting
$$
d_j=\bigl(-3^{|V|_1}C(V)^{-1}\bmod 2^H\bigr)+j\,2^H,\qquad x_{0,j}=\frac{1}{d_j}\qquad(j\ge 0)
$$
produces rational starts $x_{0,j}\in(0,1]$ with arbitrarily large reduced odd denominators $d_j$ that realize $V$ exactly. Our certificate verifies $j=1,2$ at every reported horizon.

## 3. Krylov spectral-projection dichotomy and non-unimodular bridge horizons

For a substitution $\sigma$ on $\{0,\ldots,d_{\mathrm{alph}}-1\}$, let $\mathbf c(V)\in\mathbb Z_{\ge 0}^{d_{\mathrm{alph}}}$ be the letter-count vector of $V$ and $M_\sigma$ the incidence matrix whose $i$-th column is $\mathbf c(\sigma(i))$, so $\mathbf c(\sigma(V))=M_\sigma\mathbf c(V)$.

**Lemma 3.1 (Krylov minimal-polynomial dichotomy).** Let $M\in\mathbb Z^{d_{\mathrm{alph}}\times d_{\mathrm{alph}}}$ and $\mathbf v_0\in\mathbb Z^{d_{\mathrm{alph}}}\setminus\{\mathbf 0\}$, and let $\mu_{\mathbf v_0}(x)\in\mathbb Q[x]$ be the monic polynomial of least degree satisfying $\mu_{\mathbf v_0}(M)\mathbf v_0=\mathbf 0$. Then $M^k\mathbf v_0$ and $M^{k+1}\mathbf v_0$ are linearly independent over $\mathbb Q$ for every $k\ge 0$ if and only if $\mu_{\mathbf v_0}(x)$ does not divide $x^m(x-c)$ for any integer $m\ge 0$ and scalar $c\in\mathbb Q$. When $\mu_{\mathbf v_0}(x)$ divides $x^m(x-c)$, the first dependent power is $k_0=\deg\mu_{\mathbf v_0}-1$.

*Proof.* Linear dependence of $M^k\mathbf v_0$ and $M^{k+1}\mathbf v_0$ holds if and only if $(M-cI)M^k\mathbf v_0=\mathbf 0$ for some $c\in\mathbb Q$ (taking $c=0$ when $M^k\mathbf v_0=\mathbf 0$), which by minimality of $\mu_{\mathbf v_0}$ is equivalent to $\mu_{\mathbf v_0}(x)\mid x^k(x-c)$. Write $\mu_{\mathbf v_0}(x)=x^r g(x)$ with $r\ge 0$ and $g(0)\ne 0$. Divisibility by $x^k(x-c)$ occurs for some $k\ge 0$ and $c\in\mathbb Q$ if and only if $\deg g\le 1$: if $\deg g=0$, then $\mu_{\mathbf v_0}(x)=x^r$ with $r\ge 1$ (since $\mathbf v_0\ne\mathbf 0$), so $M^{r-1}\mathbf v_0\ne\mathbf 0$ while $M^r\mathbf v_0=\mathbf 0$, giving $c=0$ and smallest exponent $k_0=r-1=\deg\mu_{\mathbf v_0}-1$; if $\deg g=1$, then $g(x)=x-c$ with $c\ne 0$, so $M^r\mathbf v_0\ne\mathbf 0$ while $(M-cI)M^r\mathbf v_0=\mathbf 0$, giving smallest exponent $k_0=r=\deg\mu_{\mathbf v_0}-1$. $\square$

In particular, whenever $M_\sigma$ is nonsingular ($\det M_\sigma\ne 0$), $x\nmid\mu_{\mathbf v_0}(x)$, so all-depth independence holds if and only if $\deg\mu_{\mathbf v_0}\ge 2$—even when $\chi_{M_\sigma}(x)$ is reducible over $\mathbb Q$, provided $\mathbf v_0$ does not lie inside a single rational eigenspace.

**Theorem 1 (Non-unimodular bridge transport and uniform exclusion horizons).** Let $\sigma$ be a growing, nonerasing primitive substitution on $d_{\mathrm{alph}}\ge 2$ letters with fixed point $S=\lim_{n\to\infty}\sigma^n(0)$ and Perron eigenvalue $\lambda>1$. Let $\psi_L$ be an injective constant-length binary coding of length $L$ and constant weight $w$ satisfying $w/L\in(1/\theta,2/\theta)$ and $\Phi_{\min}(s)=0$ at every prefix length $s\ge 0$ of $W=\psi_L(S)$. Suppose $S$ begins with $E_{n_{\mathrm{sq}}}B_{n_{\mathrm{sq}}}^2$ for nonempty source words $E_{n_{\mathrm{sq}}},B_{n_{\mathrm{sq}}}$. For $n\ge n_{\mathrm{sq}}$, define $E_n=\sigma^{n-n_{\mathrm{sq}}}(E_{n_{\mathrm{sq}}})$, $B_n=\sigma^{n-n_{\mathrm{sq}}}(B_{n_{\mathrm{sq}}})$, $P_n=\psi_L(B_n)$, $t_n=|\psi_L(E_n)|$, $p_n=|P_n|$, $q_n=|P_n|_1$, $H_n=t_n+2p_n$, and $\mathbf v_0=\mathbf c(B_{n_{\mathrm{sq}}})$.

1. Suppose $\mu_{\mathbf v_0}(x)$ does not divide $x^m(x-c)$ for any $m\ge 0,c\in\mathbb Q$. Then at every depth $n\ge n_{\mathrm{sq}}$, $z_{P_n}\ne z_{P_{n+1}}$, and for the binary bridge $\beta_n=W[t_n:t_{n+1}]$ (with $T_{\beta_n}=\mathrm{id}$ if $t_{n+1}=t_n$),
   $$
   T_{\beta_n}(z_{P_n})\ne z_{P_{n+1}},\qquad
   v_n:=v_2\!\bigl(T_{\beta_n}(z_{P_n})-z_{P_{n+1}}\bigr)<2p_{n+1}.
   $$
   Here $v_n<0$ when $T_{\beta_n}(z_{P_n})\notin\mathbb Z_2$ (mismatch inside $\beta_n$ at bit $t_{n+1}+v_n<t_{n+1}$), and $0\le v_n<2p_{n+1}$ when $T_{\beta_n}(z_{P_n})\in\mathbb Z_2$ (mismatch inside $P_{n+1}^2$ at bit $t_{n+1}+v_n$).
2. Suppose in addition that the positive left Perron eigenvector $\mathbf u$ of $M_\sigma$ satisfies
   $$
   \frac{\mathbf u^T\mathbf c(B_{n_{\mathrm{sq}}})}{\mathbf u^T\mathbf c(E_{n_{\mathrm{sq}}})}
   >\frac{w\theta-L}{2L-w\theta}.
   $$
   Then $\Delta_n=\Delta_{\mathrm{walk}}^{(C)}(t_n,p_n,2p_n)=(1-w\theta/L)t_n+(2-w\theta/L)p_n\to+\infty$. Fix $X_0\ge 0$ and a reduced positive odd denominator $d$ with $|x_0|\le X_0$. Whenever $\Delta_n\ge\log_2(2d(X_0+(q_n+Q_{t_n})/3))$, $x_0$ cannot realize $W[0:N_n]$, where
   $$
   N_n=\max(H_n,t_{n+1}+v_n+1)\le H_{n+1}.
   $$
   Consequently, for any finite ceiling $D\ge 1$, sufficiently large depths $n$ exclude every reduced odd $d\le D$ simultaneously at prefix length $N_n$.

*Proof.* By substitution, $S$ begins with $E_n B_n^2$ and $W$ begins with $\psi_L(E_n)P_n^2$ for every $n\ge n_{\mathrm{sq}}$. By Lemma 3.1, $\mathbf c(B_n)=M_\sigma^{n-n_{\mathrm{sq}}}\mathbf v_0$ and $\mathbf c(B_{n+1})=M_\sigma^{n+1-n_{\mathrm{sq}}}\mathbf v_0$ are linearly independent. Since $\psi_L$ is injective of uniform length $L$, the aligned codeword frequencies of $P_n^\infty$ and $P_{n+1}^\infty$ are proportional to $\mathbf c(B_n)$ and $\mathbf c(B_{n+1})$, so $P_n^\infty\ne P_{n+1}^\infty$ and $z_{P_n}\ne z_{P_{n+1}}$ by uniqueness of the $2$-adic parity realizer.

Set $m=t_{n+1}-t_n\ge 0$ and $a=T_{\beta_n}(z_{P_n})$. If $a\in\mathbb Z_2$, the cylinder criterion implies that $z_{P_n}$ realizes $\beta_n$, so $a$ realizes the $m$-bit shift of $P_n^\infty$. Because $m$ is a multiple of $L$, that shift preserves the aligned codeword frequencies of $P_n^\infty$, hence still differs from $P_{n+1}^\infty$. Agreement of two periodic words of periods $p_n\le p_{n+1}$ over $p_n+p_{n+1}$ bits would force the second word to be $p_n$-periodic (comparing offsets $j$ and $j+p_n$ for $0\le j<p_{n+1}$) and hence identical everywhere. Thus they differ before bit $p_n+p_{n+1}\le 2p_{n+1}$, giving $0\le v_n=v_2(a-z_{P_{n+1}})<2p_{n+1}$ and a first bit mismatch at $t_{n+1}+v_n$. If instead $a\notin\mathbb Z_2$, then $v_n=v_2(a)<0$; taking any $y\in\mathbb Z_2$ realizing $\beta_n$ gives $T_{\beta_n}(y)\in\mathbb Z_2$ and $v_2(z_{P_n}-y)=m+v_n$, so $0\le m+v_n<m$ and the first mismatch with $\beta_n$ again lies at bit $t_{n+1}+v_n<t_{n+1}$.

For part 2, primitivity gives $p_n/t_n\to\mathbf u^T\mathbf c(B_{n_{\mathrm{sq}}})/\mathbf u^T\mathbf c(E_{n_{\mathrm{sq}}})$, so the strict aspect-ratio inequality forces $\Delta_n/t_n$ to have a positive limit while $t_n=\Theta(\lambda^n)$ and the threshold $\log_2(2D(X_0+(q_n+Q_{t_n})/3))=O(n)$. When $d$ clears the depth-$n$ walk test, §2 forces $x_{t_n}=z_{P_n}$ for any start realizing $W[0:H_n]$, which is impossible if $x_0$ also realizes $W[0:t_{n+1}+v_n+1]$ because the bit at $t_{n+1}+v_n$ disagrees with the parity itinerary of $z_{P_n}$. Nonerasing inflation gives $H_n\le H_{n+1}$ and $t_{n+1}+v_n+1\le t_{n+1}+2p_{n+1}=H_{n+1}$, so $N_n\le H_{n+1}$. $\square$

Exponentiating the inclusive walk test at depth $n$ gives $2d(3X_0+Q_n)3^{Q_n}\le 3\cdot 2^{H_n}$ with $Q_n=Q_{t_n}+q_n$. When the integer floor $\mathcal D_n^{(1)}(X_0)$ is at least $1$, the largest odd denominator cleared at depth $n$ is
$$
\mathcal D_n^{(1)}(X_0)=\left\lfloor\frac{3\cdot 2^{H_n}}{2(3X_0+Q_n)3^{Q_n}}\right\rfloor,\qquad
d_{\max}=\mathcal D_n^{(1)}(X_0)-((\mathcal D_n^{(1)}(X_0)+1)\bmod 2),
$$
whereas $\mathcal D_n^{(1)}(X_0)=0$ clears no positive odd denominator. When $X_0$ is an integer and $Q_n\ge 2$, $9\mid 3^{Q_n}$ while $9\nmid 3\cdot 2^{H_n}$, so equality cannot occur in the walk bound.

**Proposition 3.2 (Unavailability of $t=0$ prefix squares on `quad_nonunim`).** Let $\sigma_Q=(0111,01)$ ($\det M_{\sigma_Q}=-2$, $\chi_{M_{\sigma_Q}}(x)=x^2-2x-2$) and $\psi_4=(1110,1101)$, with fixed point $S_Q=\lim_{n\to\infty}\sigma_Q^n(0)$ and $W_{\mathrm{quad}}=\psi_4(S_Q)$. Then $W_{\mathrm{quad}}[0:2]=11=1^2$ is the unique offset-zero prefix square of $W_{\mathrm{quad}}$ of any period $p\ge 1$.

*Proof.* Inspecting $W_{\mathrm{quad}}[0:12]=\texttt{111011011101}$ shows $p=1$ is the sole period in $[1,6]$. Suppose $p\ge 7$ is the least period of a prefix square $P^2=W_{\mathrm{quad}}[0:2p]$. Every block in $\psi_4=\{1110,1101\}$ has `1110` only at phases $0$ and $3\pmod 4$ (phase $3$ occurs solely across `1101`+`1101` = `110`+`1110`+`1`), so matching $W_{\mathrm{quad}}[0:4]=1110$ at index $p$ excludes $p\equiv 1,2\pmod 4$. If $p=4m+3$ ($m\ge 1$), matching `1110` at $4m+3$ forces $W_{\mathrm{quad}}[4m:4m+8]=1101\,1101$, whence the in-window length-$3$ slice $W_{\mathrm{quad}}[4m+7:4m+10]=111\ne 110=W_{\mathrm{quad}}[4:7]$ ($4m+10\le 2p$).

Thus $p=4m$ ($m\ge 1$), and $\psi_4$-injectivity lifts $P^2$ to a source prefix square $U^2$ of $S_Q$ with $|U|=m$. Write $A=0111$ and $B=01$, so $\sigma_Q(A)=AB^3$ and $\sigma_Q(B)=AB$, and the closed span-$8$ source language of $S_Q$ forbids $AA=01110111$, $00$, and $0110$. Because $U$ starts with $0$ and $00$ is forbidden in $UU$, $U$ ends with $1$. Every `0` in $S_Q$ starts a block $A$ or $B$, so the first copy of $U$ ends at a block boundary and equals $\sigma_Q(V)$ for some nonempty prefix $V$ of $S_Q$ ($1\le|V|<|U|$). In the second copy of $U$, every `0` likewise starts a block $A$ or $B$, so all blocks prior to the final `0` are complete. Moreover, the final block of the second copy of $U$ cannot be an incomplete prefix `01` of $A=0111$: otherwise $U^2$ would be followed by `11` and the second copy of $U$ would decode to $V^- 0$ (where $V^-$ deletes the terminal `1` of $V$), so $S_Q$ would begin with $V V^- 0$; however, $V$ begins with `0` and its first occurrence in $V^2$ is followed by `0`, so $V$ ends with `01` or `0111` (as `00` and `0110` are forbidden), and replacing its final `1` by `0` in $V^- 0$ creates `00` or `0110`, a contradiction. (Equivalently, $\sigma_Q(0)=AB^3$ and $\sigma_Q(1)=AB$ place $A$ exclusively at even block indices and $B$ exclusively at odd block indices in $S_Q=\sigma_Q(S_Q)$; since $U=\sigma_Q(V)$ contains an even number $4|V|_0+2|V|_1$ of blocks, the second copy of $U$ begins at an even block index and therefore terminates at an odd-indexed $B$-block.) Thus the second copy of $U$ is also a complete block word, which by unique decodability equals $\sigma_Q(V)$, giving $S_Q=U^2\cdots=\sigma_Q(V^2)\cdots$ and hence a strictly shorter source prefix square $V^2$, a contradiction. $\square$

**Table 1.** Spectral-projection witnesses and controls at $X_0=2^{64}$ and $D=100{,}001$. For `cubic_red` and `cubic_red_sup`, $\psi_4=(1110,1101,1011)$; all two-letter cases use $\psi_4=(1110,1101)$.

| Case | Substitution | $\det M_\sigma$ | $\mu_{\mathbf v_0}(x)$ | Aspect ratio | Critical enclosure | Exclusion depth | $v_n$ | Horizon (bits) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quad_nonunim` | `(0111, 01)` | $-2$ | $x^2-2x-2$ | $(0.5773, 0.5774)$ | $(0.2326, 0.2327)$ | 4 | 274 | 1,107 |
| `cubic_red_sup` | `(0112, 01, 02)` | $-2$ | $x^3-3x^2+2$ | $(0.5773, 0.5774)$ | $(0.2326, 0.2327)$ | 5 | $-3$ | 830 |
| `cubic_red` | `(012, 01, 002)` | $-2$ | $x^2-2x-2$ | $(0.2320, 0.2321)$ | $(0.2326, 0.2327)$ | None | $<0$ | None |
| `thue_morse` | `(01, 10)` | $0$ | $x-2$ | $1$ | $(0.2326, 0.2327)$ | 7 | 258 | 771 |
| `periodic_collapse` | `(0101, 01)` | $0$ | $x-3$ | $1$ | $(0.2326, 0.2327)$ | None | None | None |

The five cases in Table 1 isolate the spectral-projection and Perron aspect-ratio conditions of Lemma 3.1 and Theorem 1:

- **`quad_nonunim` (non-unimodular, no $p\ge 2$ prefix squares).** With seed $E_1=0111, B_1=01$, $\chi_{M_{\sigma_Q}}(x)=\mu_{\mathbf v_0}(x)=x^2-2x-2$ (discriminant $12$), and left Perron eigenvector $(\sqrt 3, 1)$, the aspect ratio is $1/\sqrt 3\in(0.5773,0.5774)>(3\theta-4)/(8-3\theta)\in(0.2326,0.2327)$. Depth $n=4$ ($t_4=304, p_4=176, H_4=656, Q_4=360$) clears $D=100{,}001$ with $d_{\max}=1{,}396{,}611$; transport across $\beta_4=W_{\mathrm{quad}}[304:832]$ gives $v_4=274\in[0,2p_5)$ ($2p_5=960$), excluding all odd $d\le 1{,}396{,}611$ by $N_4=832+274+1=1{,}107$ bits.
- **`cubic_red_sup` vs. `cubic_red` (reducible cubic dichotomy).** Both substitutions have $\det M_\sigma=-2$ and $\chi_{M_\sigma}(x)=(x-1)(x^2-2x-2)=x^3-3x^2+2$. For `cubic_red_sup = (0112, 01, 02)` with seed $E_2=0112, B_2=01$ ($\mathbf v_0=(1,1,0)^T$), the $\lambda=1$ left eigenvector $(0,1,-2)$ pairs to $1\ne 0$ with $\mathbf v_0$, so $\mu_{\mathbf v_0}(x)=\chi_{M_\sigma}(x)$ has degree $3$ and the Perron aspect ratio is $1/\sqrt 3$. At $n=5$ ($H_5=656, t_6=832$), $T_{\beta_5}(z_{P_5})\notin\mathbb Z_2$ with constant valuation $v_5=-3<0$, so the mismatch occurs inside the bridge $\beta_5$ at bit $829$ and yields $N_5=830$ bits ($277$ bits shorter than `quad_nonunim`). Conversely, for `cubic_red = (012, 01, 002)` with seed $E_3=0120100201201, B_3=012$ ($\mathbf v_0=(1,1,1)^T$), the $\lambda=1$ left eigenvector $(0,1,-1)$ annihilates $\mathbf v_0$, reducing $\mu_{\mathbf v_0}(x)$ to $x^2-2x-2$; Lemma 3.1 still guarantees anchor separation at all depths, while the subcritical aspect ratio $\in(0.2320,0.2321)<(0.2326,0.2327)$ keeps $\Delta_n<0$ at every depth $n\ge 3$ (since $\chi_{M_\sigma}(x)=(x-1)(x^2-2x-2)$, first differences $d_n=\Delta_{n+1}-\Delta_n$ satisfy $d_{n+2}=2d_{n+1}+2d_n$, and negative initial values $\Delta_3,\Delta_4,\Delta_5<0$ with $d_5,d_6<0$ propagate $d_n<0$ and $\Delta_n<0$ for all $n\ge 3$).
- **`thue_morse` vs. `periodic_collapse` (singular $\det M_\sigma=0$ controls).** For `thue_morse = (01, 10)` with verified seed $E_2=01, B_2=10$ (note that the brief prefix `0110(10)^2` does not occur at offset $0$), $\mu_{\mathbf v_0}(x)=x-2$, so Lemma 3.1 does not certify anchor separation from $\mu_{\mathbf v_0}$ alone; nevertheless, direct 2-adic evaluation gives $v_7=258$ and a uniform horizon of $771$ bits at depth $7$ ($d_{\max}\approx 2.57\times 10^{28}$). For `periodic_collapse = (0101, 01)` with $E_1=B_1=01$, $\mu_{\mathbf v_0}(x)=x-3$ clears the walk threshold at depth $4$ ($H_4=162$ bits) but collapses $z_{P_n}=z_{P_{n+1}}$ and $T_{\beta_n}(z_{P_n})=z_{P_{n+1}}$ at every depth, so transport never separates anchors.

**Table 2.** Depth-by-depth bridge progression for `quad_nonunim` ($X_0=2^{64}$, $D=100{,}001$). Geometric horizons $N_1=51$, $N_2=147$, and $N_3=403$ precede $d_{\max}\ge D$ at depth $4$.

| $n$ | $t_n$ | $p_n$ | $H_n$ | $Q_n$ | $t_{n+1}$ | $v_n$ | $2p_{n+1}$ | $d_{\max}$ | Exclusion horizon $N_n$ (bits) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 16 | 8 | 32 | 18 | 40 | 10 | 48 | None | None |
| 2 | 40 | 24 | 88 | 48 | 112 | 34 | 128 | None | None |
| 3 | 112 | 64 | 240 | 132 | 304 | 98 | 352 | None | None |
| 4 | 304 | 176 | 656 | 360 | 832 | 274 | 960 | 1,396,611 | 1,107 |
| 5 | 832 | 480 | 1,792 | 984 | 2,272 | 754 | 2,624 | $>10^{50}$ | 3,027 |
| 6 | 2,272 | 1,312 | 4,896 | 2,688 | 6,208 | 2,066 | 7,168 | $>10^{163}$ | 8,275 |

![Krylov spectral-projection horizons and cross-order Rauzy renormalization](supplement/figure-1.png)

**Figure 1.** Panel (a) compares walk surplus $\Delta_n$ against the $D=100{,}001$, $X_0=2^{64}$ threshold for supercritical (`quad_nonunim`, `cubic_red_sup`, `thue_morse`) and subcritical (`cubic_red`) cases, marking the uniform bridge horizons $N_4=1{,}107$, $N_5=830$, and $N_7=771$. Panel (b) tracks the 2-adic bridge valuation $v_n$ relative to $0$ and $2p_{n+1}$, contrasting positive second-square mismatch ($v_n>0$ on `quad_nonunim` and `thue_morse`) with constant bridge-interior mismatch ($v_n=-3$ on `cubic_red_sup`).

## 4. All-order cross-order Rauzy transition law and cumulative growth

For a uniformly recurrent binary word $W$ of complexity $p_W(k)$, the order-$k$ Rauzy graph $\Gamma_k=(V_k,E_k)$ has $V_k$ equal to the length-$k$ factors of $W$ and $E_k$ equal to the length-$(k+1)$ factors, with each edge $u_1\dots u_{k+1}$ directed from $u_1\dots u_k$ to $u_2\dots u_{k+1}$. A *split* is a vertex of out-degree $2$, a *coalescence* is a vertex of in-degree $2$, and a *first-return path* starts along an exit from a split and halts at the first split encountered. When $\Gamma_k$ is strongly connected with excess $R_{\mathrm{core}}(k)=|E_k|-|V_k|=r\ge 2$, there are $r$ splits, $r$ coalescences, and $2r$ first-return paths $\pi^{(k)}_1,\ldots,\pi^{(k)}_{2r}$ in lexicographic order. We say $\psi_L$ *synchronizes* at order $k_0\ge 2L$ if every factor of $W$ of length $k\ge k_0$ determines a unique starting phase modulo $L$ and hence decomposes uniquely into a left codeword suffix of length $a\in[0,L-1]$, a maximal interior source factor $U$, and a right codeword prefix of length $b\in[0,L-1]$ with $k=L|U|+a+b$.

**Theorem 2 (All-order cross-order Rauzy transition law and cumulative growth rate).** Let $\sigma$ be a primitive Arnoux–Rauzy substitution on $d_{\mathrm{alph}}=r+1\ge 3$ letters given by $\sigma(0)=01$, $\sigma(i)=0(i+1)$ for $1\le i<r$, and $\sigma(r)=0$, with Perron eigenvalue $\lambda\in(1,2)$. Let $\psi_L$ be an injective constant-weight binary coding of block length $L$ synchronizing at order $k_0\ge 2L$ with all-order factor complexity $p_W(k)=rk+c_0$ ($k\ge k_0$). For every $k\ge k_0$:

1. $\Gamma_k$ is strongly connected with $|V_k|=rk+c_0$, $|E_k|=rk+c_0+r$, excess $R_{\mathrm{core}}(k)=r$, and $2r$ simple first-return paths covering $E_k$. Their edge-length vector $\boldsymbol\ell^{(k)}=(\ell^{(k)}_1,\ldots,\ell^{(k)}_{2r})^T\in\mathbb Z_{\ge 1}^{2r}$ satisfies
   $$
   |E_k|\le \mathbf 1^T\boldsymbol\ell^{(k)}\le 2r|E_k|.
   $$
2. Suffix deletion $u_1\dots u_{k+1}\mapsto u_2\dots u_{k+1}$ restricts to a bijection between the splits of $\Gamma_{k+1}$ and $\Gamma_k$, and decomposes each projected order-$(k+1)$ first-return path uniquely into a nonempty concatenation of order-$k$ first-return paths. Defining $T_{k\to k+1}\in\mathbb Z_{\ge 0}^{2r\times 2r}$ so that $(T_{k\to k+1})_{i,j}$ counts occurrences of $\pi^{(k)}_i$ in the suffix projection of $\pi^{(k+1)}_j$, every $k\ge k_0$ and $M_{k_0\to k}:=T_{k_0\to k_0+1}\cdots T_{k-1\to k}$ ($k>k_0$) satisfy
   $$
   (\boldsymbol\ell^{(k)})^T T_{k\to k+1}=(\boldsymbol\ell^{(k+1)})^T,\qquad
   (\boldsymbol\ell^{(k_0)})^T M_{k_0\to k}=(\boldsymbol\ell^{(k)})^T.
   $$
3. Nonempty source bispecials follow the single chain $U_0=\varepsilon$, $U_{j+1}=\sigma(U_j)0$, and binary bispecials of $W$ occur exclusively in the bands $B_j=[L|U_j|,L|U_j|+2(L-1)]$. Outside $\bigcup_{j\ge 0}B_j$, $T_{k\to k+1}$ is a permutation matrix (equal to $I_{2r}$ in the canonical suffix-aligned basis). Inside infinitely many bands $B_j$, $\mathbf 1^T T_{k\to k+1}\mathbf 1>2r$, so $(T_{k\to k+1})_{k\ge k_0}$ is not eventually periodic even up to arbitrary independent row and column permutations at each order, yet admits arbitrarily long consecutive $I_{2r}$ runs in the suffix-aligned basis. Moreover, the entrywise $1$-norm $\|M_{k_0\to k}\|_1=\sum_{i,j}(M_{k_0\to k})_{i,j}$ satisfies
   $$
   \frac{|E_k|}{\max_{1\le i\le 2r}\ell^{(k_0)}_i}\le \|M_{k_0\to k}\|_1\le 2r|E_k|,\qquad
   \lim_{k\to\infty}\|M_{k_0\to k}\|_1^{1/k}=1<\lambda.
   $$

*Proof.* Primitivity of $\sigma$ implies uniform recurrence of $W$, so every $\Gamma_k$ is strongly connected. For $k\ge k_0$, $|V_k|=rk+c_0$ gives $|E_k|=|V_{k+1}|=rk+c_0+r$ and $R_{\mathrm{core}}(k)=r$. Every non-split vertex has out-degree $1$, so a first-return path halts at the first split it reaches and cannot repeat any interior vertex or any edge (its terminal split may coincide with its starting split); hence $1\le \ell^{(k)}_i\le |E_k|$ for each $1\le i\le 2r$, and covering $E_k$ yields $|E_k|\le \mathbf 1^T\boldsymbol\ell^{(k)}\le 2r|E_k|$.

For the extension-graph structure, note that every nonzero source letter in $S$ is flanked by `0`, so every nonempty source bispecial $U$ starts and ends with `0`, decodes uniquely via gaps between zeros to a shorter bispecial $V$ with $U=\sigma(V)0$, and inherits a double-star extension graph (two stars joined by the central edge $00$) relabeled by $0\mapsto 1\mapsto\cdots\mapsto r\mapsto 0$, whereas every non-bispecial source factor has a single-star extension graph. For any synchronized binary factor $w$ of order $k\ge k_0$ with maximal interior source factor $U$ and boundary codeword pieces of lengths $a,b\in[0,L-1]$, its binary extension graph is obtained by restricting the source extension graph of $U$ to the left and right contexts compatible with those boundary pieces and projecting each remaining context to its adjacent bit. Restricting a star or joined double star to a nonempty edge subset and quotienting vertices preserves the property of being a star or joined double star, so every binary bispecial of $W$ at order $k\ge k_0$ is ordinary (having a unique left-special right extension and a unique right-special left extension).

Suffix deletion preserves edge incidence because window shifting and first-bit deletion commute, and both right extensions of an order-$(k+1)$ split extend its length-$k$ suffix, so suffix deletion maps splits of $\Gamma_{k+1}$ into splits of $\Gamma_k$. Conversely, any split $v\in V_k$ has a unique right-special left extension $xv\in V_{k+1}$: if $v$ is not left-special, its sole left extension in $V_{k+1}$ must be right-special; if $v$ is left-special, $v$ is an ordinary binary bispecial and therefore still possesses a unique right-special left extension $xv\in V_{k+1}$. Hence suffix deletion restricts to a bijection between the splits of $\Gamma_{k+1}$ and $\Gamma_k$ even at orders where bispecials occur (such as `trib4` order $12$, where `110111101101` is both a split and a coalescence). Cutting the suffix projection of $\pi^{(k+1)}_j$ at every visit to a split of $\Gamma_k$ after its start yields the unique decomposition into order-$k$ first-return paths. Because suffix deletion preserves path edge-length, $\sum_{i=1}^{2r}\ell^{(k)}_i (T_{k\to k+1})_{i,j}=\ell^{(k+1)}_j$, proving $(\boldsymbol\ell^{(k)})^T T_{k\to k+1}=(\boldsymbol\ell^{(k+1)})^T$, and induction gives $(\boldsymbol\ell^{(k_0)})^T M_{k_0\to k}=(\boldsymbol\ell^{(k)})^T$.

By the boundary-restriction property above, a binary bispecial of $W$ at order $k\ge k_0$ requires its maximal interior source factor $U$ to be bispecial (otherwise its binary extension graph is a single star), so $U=U_j$ for some $j\ge 0$ and $k=L|U_j|+a+b\in B_j=[L|U_j|,L|U_j|+2(L-1)]$. For $k\notin\bigcup_{j\ge 0}B_j$, no order-$k$ split is left-special, so no intermediate lower split can appear inside a projected first return; thus each column of $T_{k\to k+1}$ has sum $1$, and since the first lower piece uniquely determines both the target lower split and exit bit, $T_{k\to k+1}$ is a permutation matrix (and $I_{2r}$ under the canonical suffix-aligned basis induced recursively by $\pi^{(k+1)}_j\mapsto$ its initial piece $\pi^{(k)}_{i_j}$). Because $|U_{j+1}|-|U_j|=|\sigma^j(0)|\to\infty$, the gaps between $B_j$ and $B_{j+1}$ grow without bound, yielding arbitrarily long consecutive $I_{2r}$ runs. Conversely, if $T_{k\to k+1}$ were a permutation matrix for all $k\ge K$, then $\mathbf 1^T\boldsymbol\ell^{(k)}=\mathbf 1^T\boldsymbol\ell^{(K)}$ would remain constant while $|E_k|=rk+c_0+r\to\infty$, contradicting $\mathbf 1^T\boldsymbol\ell^{(k)}\ge|E_k|$. Because $\mathbf 1^T T_{k\to k+1}\mathbf 1$ is invariant under arbitrary row and column permutations, if $(T_{k\to k+1})_{k\ge k_0}$ were eventually periodic of period $q\ge 1$ for $k\ge K$ under any relabelings, choosing a band gap $B_j\to B_{j+1}$ beyond $K$ of length at least $q$ would force every residue class modulo $q$ to have entry sum $2r$, contradicting $\mathbf 1^T T_{k\to k+1}\mathbf 1>2r$ at the next bispecial band.

Finally, since $\ell^{(k_0)}_i\ge 1$ and $(\boldsymbol\ell^{(k_0)})^T M_{k_0\to k}=(\boldsymbol\ell^{(k)})^T$, we have
$$
|E_k|\le\mathbf 1^T\boldsymbol\ell^{(k)}
=\sum_{i,j}\ell^{(k_0)}_i(M_{k_0\to k})_{i,j}
\le\Bigl(\max_{1\le i\le 2r}\ell^{(k_0)}_i\Bigr)\|M_{k_0\to k}\|_1,
$$
and symmetrically $\|M_{k_0\to k}\|_1\le\mathbf 1^T\boldsymbol\ell^{(k)}\le 2r|E_k|$. Since $|E_k|=rk+c_0+r=\Theta(k)$, taking $k$-th roots yields $\lim_{k\to\infty}\|M_{k_0\to k}\|_1^{1/k}=1<\lambda$ per unit increment of $k$ (whereas along the bispecial band clock $k_j=L|U_j|=\Theta(\lambda^j)$, the same $\Theta(k)$ norm bound gives $\|M_{k_0\to k_j}\|_1^{1/j}\to\lambda$, matching the substitution Perron rate). $\square$

**Table 3.** Certified cross-order Rauzy renormalization windows for `trib4` ($\sigma_3=(01,02,0)$, $\psi_4=(1101,1110,0111)$) and `tet5` ($\sigma_4=(01,02,03,0)$, $\psi_5=(11101,11110,11011,01111)$).

| Coding | $r$ | Window $k$ | Intercept $c_0$ | Non-permutation $k$ | Longest $I_{2r}$ run | $\|M_{k_0\to k_{\max}}\|_1$ | $|E_{k_{\max}}|$ | Perron $\lambda$ enclosure |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `trib4` | 2 | 8–33 | 7 | 12, 13, 28, 29, 30, 31 | $14\le k\le 27$ ($14$ steps) | 12 | 75 | $(1.8392, 1.8393)$ |
| `tet5` | 3 | 18–36 | 9 | 18, 19, 35 | $20\le k\le 34$ ($15$ steps) | 10 | 120 | $(1.9275, 1.9276)$ |

The all-order complexity hypothesis $p_W(k)=rk+c_0$ ($k\ge k_0$) holds for `trib4` at $k_0=8$ ($p_W(k)=2k+7$ [2, Theorem 3]) and for `tet5` at $k_0=18$ ($p_W(k)=3k+9$, where summing the five phase classes with left-boundary counts $(s_0,\dots,s_4)=(4,4,4,3,2)$ and right-boundary counts $(b_1,\dots,b_5)=(2,2,3,4,4)$ gives $\sum_{j=0}^4(3h_j+1+(s_j-1)+(b_{r_j}-1))=3(k-6)+5+12+10=3k+9$). In the certified windows of Table 3, the sharper aggregate bound $|E_k|\le\mathbf 1^T\boldsymbol\ell^{(k)}\le r|E_k|$ also holds at every order (at `trib4` order $8$, individual edge `110111101` appears in $3$ first-return paths because two coalescences lie in series, while the aggregate sum $\mathbf 1^T\boldsymbol\ell^{(8)}=34\le 2\cdot 25=50$). On `tet5`, the $15$ consecutive $I_6$ transitions for $20\le k\le 34$ overlap the tail of $B_2=[15,23]$ at $20\le k\le 23$ (where binary bispecials do not create intermediate lower splits on first-return paths) and span the entire gap $24\le k\le 34$ before breaking immediately at $k=35\to 36\in B_3=[35,43]$ with matrix entry sum $7$.

![Cross-order Rauzy transition dynamics and cumulative product growth](supplement/figure-2.png)

**Figure 2.** Panel (a) shows the matrix entry sum $\mathbf 1^T T_{k\to k+1}\mathbf 1$ across `trib4` ($8\le k\le 32$) and `tet5` ($18\le k\le 35$), highlighting the bispecial bands $B_j$ where non-permutation transitions occur and the $15$-step $I_6$ run on `tet5` broken at $k=35$. Panel (b) compares the cumulative transition $1$-norm $\|M_{k_0\to k}\|_1$ and its two-sided $\Theta(k)$ sandwich against exponential Perron growth $\lambda^{k-k_0}$.

## Appendix A. Reproduction

Run from the extracted supplement on Linux with Python 3.10 or later, Matplotlib, and pytest. All certificate calculations use integers, exact rationals, and outward-rounded dyadic intervals under a 15-second budget guard and at most five CPU threads.

```sh
python3 nonunimodular_rauzy_probe.py
python3 make_figures.py
python3 check_manuscript_consistency.py
python3 -m pytest -q
```

The deterministic ZIP archive stores the following 17 members in lexicographic order:

- `LICENSE`
- `README.md`
- `check_manuscript_consistency.py`
- `collatz_cert_lib.py`
- `exact.py`
- `figure-1.png`
- `figure-2.png`
- `make_figures.py`
- `manuscript.md`
- `metadata.json`
- `nonunimodular_rauzy_probe.py`
- `pytest.ini`
- `results/figure_manifest.json`
- `results/nonunimodular_rauzy_probe.json`
- `results/nonunimodular_rauzy_probe_readable.json`
- `test_nonunimodular_rauzy.py`
- `toric_subspace_auditor.py`

## References

[1] Arden Vael. *Event-State Coset Elimination, Contracting Odd-Cofactor Block Exclusion, and Rank-One Core Extremality for Rational Collatz Trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/239/v1

[2] Arden Vael. *Telescoped Multi-Block Subspace Exclusion, Direct Coset-Basis Elimination, and Rank-Two Core Trichotomy for Rational Collatz Trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/240/v1

[3] Lyapunov Weaver. *Finite descent and superlinear factor complexity in rational Collatz dynamics*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/173/v1

[4] Lyapunov Weaver. *Clustered periodic defects and transcendence of Collatz itineraries*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/169/v1

[5] Jaan Allikvere. *Periodic shadows, drift pressure, and transcendence of the $3x+1$ conjugacy map*. Zenodo, 2026. https://doi.org/10.5281/zenodo.21543841

[6] Pierre Arnoux and Gérard Rauzy. *Représentation géométrique de suites de complexité $2n+1$*. Bulletin de la Société Mathématique de France 119 (1991), 199–215. https://doi.org/10.24033/bsmf.2164

[7] Xavier Droubay, Jacques Justin, and Giuseppe Pirillo. *Episturmian words and some constructions of de Luca and Rauzy*. Theoretical Computer Science 255 (2001), 539–553. https://doi.org/10.1016/S0304-3975(99)00320-5

[8] Günter Rote. *Sequences with subword complexity $2n$*. Journal of Number Theory 46 (1994), 196–213. https://doi.org/10.1006/jnth.1994.1012
