# Finite escape at the Dubickas distance for rational powers

## 1. Two bounds on the length of a run

Fix a nonintegral rational $b=p/q>1$ in lowest terms, $p>q\ge2$. Let $\alpha=q/p$, write $\|\,\cdot\,\|$ for distance to the nearest integer, and put
$$
   T(v)=\prod_{j\ge0}(1-v^{2^j}),\qquad
   t_*(b)=\frac{1-(1-\alpha)T(\alpha)}{2q}.
$$
The product is positive for $0<v<1$. Its coefficients are the Thue–Morse signs $+--+-++-\ldots$ by binary expansion. All logarithms are to base two.

**Theorem 1.** There is a constant $C=C(b)$ such that for every real $x\ne0$ and integer $n\ge2$,
$$
     \max_{0\le i\le n}\|x b^i\|\le t_*(b)+n^{-C}
       \quad\Longrightarrow\quad
              n\le C(1+|\log |x||).                                \tag{1}
$$
For rational $x=A/D$ in lowest terms with $D>0$, the same hypothesis also gives
$$
              n\le m+C(1+\log D),\qquad
              m=\max\{j\ge0:q^j\mid A\}.                           \tag{2}
$$
In particular (2) is independent of the size of $A$ when $q\nmid A$. The coefficient of $m$ cannot be decreased, as $x=q^m$ shows. An exponentially small positive $x$ can stay near zero for a time proportional to $|\log x|$.

The distance is due to Dubickas [1, Theorem 3], who proves that the distances have a limit point at least $t_*(b)$. Theorem 1 excludes even eventual confinement to the closed window of radius $t_*(b)$, by restarting at any later multiplier. It gives no fixed positive increase in the limsup. For $9/8$ and $4/3$ paper [2, Theorems 1–2] already excludes infinite confinement at equality and gives explicit bounds on an infinite solution above the threshold. We use its sign pairing, keeping the skipped parts of a finite word. The new bounds charge those parts together and apply to every $p>q\ge2$ in lowest terms. In particular $p$ can exceed $q^2$.

De Jesús [3, Theorem 7, p. 6, equation (8)] allows a single closed arc chosen after observing the finite sequence and a bounded number of deleted intervals of indices. With no deletions and $|x|$ bounded below by a positive constant, that estimate gives $\log|x|\ge n\log q-o(n)$ for confinement to an arc of length at most $1/p+\exp(-\kappa n)$, $\kappa>0$ fixed. Our window is centered at zero and has limiting length $2t_*>1/p$, since
$$
                  2t_*-1/p=(1-\alpha)(1-T(\alpha))/q>0.
$$
Thus the sharper leading constant for the shorter arc does not supply (1) here. The preprint in [3] is on the Hexagon Math server, which uses a separate numbering system from arXiv.

**Corollary 2.** Start at a positive odd $\nu$ and let $\nu_i$ be the odd integer after $2i$ Syracuse steps. A step sends $y$ to $(3y+1)/2^{v_2(3y+1)}$. Suppose the first $n+1$ pairs of exponents are $(1,2)$ or $(2,1)$, coded by $\epsilon_i=0,1$ respectively. For any $f_{n+1}\in[0,1]$ set $9f_i=\epsilon_i+8 f_{i+1}$ backwards. For an absolute $C$ and $n\ge2$,
$$
        \max_{0\le i\le n}\frac{|f_i-\epsilon_i|}{8}
             \le t_*(9/8)+n^{-C}
     \quad\Longrightarrow\quad n\le C(1+\log\nu).
$$
Indeed put $\gamma_i=(\nu_i+5)/2$. The two maps are $(9y+5)/8$ and $(9y+7)/8$. Thus $8\gamma_{i+1}=9\gamma_i+\epsilon_i$, $\gamma_i\equiv-\epsilon_i\bmod 8$ and for $x=(\gamma_0+f_0)/8$ we have $x(9/8)^i=(\gamma_i+f_i)/8$. This gives exactly the displayed distances in (1). The conversion is that of [4, Proposition 5] and [2, Corollary 3]. We require no continuation of the Collatz pairs beyond the observed prefix. The unrestricted pair problem in [4] permits half-width $1/9$, which is larger.

**Theorem 3.** Let $I=(1,3/2)$, $f_j(y)=1+2(2/3)^j y$, and take $n$ integer waits $j_i\in\{t,t+1\}$, $t\ge5$. Suppose
$$
           x\in f_{j_1}\circ\cdots\circ f_{j_n}(I),\qquad
           x=A/2^d\quad\text{in lowest terms}.
$$
Code the waits as bits and write $\mathbf t=01101001\ldots$ for the Thue–Morse fixed point starting with zero under $\mu(0)=01,\ \mu(1)=10$. There is an absolute $C$ with the following property. For every contiguous factor through length
$$
                 L=\lceil C(1+\log(2n)/t)\rceil
$$
complement it if its first bit is one. If each resulting word is lexicographically at most the same-length prefix of $\mathbf t$, then $nt\le C(d+1)$.

These are the inverse blocks in the signed Collatz comparison of [5]. The large-wait estimate of [5] and the linear factor-complexity criterion of [6] have different hypotheses. The comparisons here allow arbitrary order on sufficiently long substituted binary blocks. The bound for arbitrary switching remains open.

We first prove a polynomial estimate at rational arguments. It works in both directions between real precision and divisibility. Then we use simultaneous approximation to handle a growing number of periodic pieces. These are needed because repeated sign pairing need not start at the first letter.

## 2. A rational approximation at several places

Write $h(x)$ for the log of the larger of the absolute numerator and the positive denominator in lowest terms. For a nonzero rational $z$ use
$$
          U_\infty(z)=-\log |z|,\qquad
          U_\ell(z)=v_\ell(z)\log\ell
$$
at primes $\ell$, with $U_v(0)=+\infty$. For $z\ne0$ the sum of the positive precisions equals $h(z)$. In particular if a positive integer $D$ clears $z$, any partial sum of precisions is at most $\log D+\log^+|z|$.

Use $\alpha=q/p$ either fixed as in Theorem 1, or from the family
$$
               \alpha_t=2^{2t+3}/3^{2t+1},\qquad t\ge5.           \tag{3}
$$
For $S$ consisting of infinity and the primes dividing $q$, set $\tau_v=U_v(\alpha)/\log p$. These are positive weights summing to one. They are uniformly bounded below and the sum over any nonempty proper subset stays a positive distance from every $1/k$, $k\ge1$. Indeed for a fixed base every such sum is irrational by coprimality, considering the subset or its complement without infinity. In (3) there are two weights, with $\tau_2=(2t+3)/((2t+1)\log 3)$. Each is irrational and the two limits are irrational and positive.

**Lemma 4.** Put $a=\alpha^b$ for a positive **integer exponent** $b$ in this section, $\lambda=b\log p$. Let $F(z)$ be integral of degree less than $N$ and put $W=\log(2N+\|F\|_\infty)$, using maximum coefficient magnitude. For a rational $x$ and $y=x-F(a)\ne0$,
$$
 \lambda\ge C W\quad\Longrightarrow\quad
   \max_{v,w\in S}\left|\frac{U_v(y)}{\tau_v}-\frac{U_w(y)}{\tau_w}\right|
                \le C(h(x)+W).                                    \tag{4}
$$
The constant may depend on the fixed base, and is absolute throughout (3). The same holds for rational coefficients with a positive common denominator $D$ if $W$ is replaced by $\log(2ND+\|DF\|_\infty)$. This follows by clearing $D$, since $|U_v(D)|\le\log D$.

**Proof.** Suppose there are violations with $C\to\infty$. We have $W=o(\lambda)$. Say a polynomial in $z,Y$ is small if it is integral, has bounded $Y$-degree, has $z$-degree $O(N)$ and the log of one plus its coefficient norm is $o(\lambda)$. A bounded number of sums and products preserves smallness because $\log N=o(\lambda)$. If a nonzero small polynomial $R(z)$ starts in degree $s$, then
$$
       R(a)\ne0,\qquad U_v(R(a))=\tau_v s\lambda+o(\lambda)
                           \qquad(v\in S).                        \tag{5}
$$
The first term dominates at every indicated place. Its nonzero integer coefficient costs $o(\lambda)$ bits, and the later powers are geometrically smaller.

If $h(x)=o(\lambda)$ along a subsequence, clear the denominator of $x$ in $x-F(z)$. For this polynomial (5) has error $O(W+h(x))$, by the coefficient bound and a real tail smaller than half the first term. Undoing the denominator costs at most $h(x)$ more. This contradicts the violation, so $h(x)\gg\lambda$ after restriction.

Split $S$ at a largest successive gap $G$ of the ratios $U_v(y)/\tau_v$ in increasing order. Let $A$ be the set above the gap, $R$ its smallest ratio, $\tau=\sum_{v\in A}\tau_v$. Thus
$$
       h(x)+\lambda=o(G),\qquad G=O(N\lambda),\qquad R\ge G-o(G).
$$
Indeed the number of places is bounded. The ratios are bounded below by $-O(h(x)+W)$ by the triangle inequality and above by $O(h(x)+N\lambda+W)$ by clearing $p^{b(N-1)}$ in $F(a)$. Pass to a subsequence with fixed $k\ge1$ and a fixed $\eta>0$ such that
$$
            1/(k+1)+2k\eta<\tau<1/k-2k\eta .                     \tag{6}
$$

For $1\le j\le k$ and $L\to\infty$ with $L=o(G/\lambda)$ there exists a nonzero small $T(z,Y)$ with
$$
  \deg_z T\le (1/(j+1)+\eta)L,\qquad \deg_Y T\le j,\qquad
                      z^L\mid T(z,F(z)).                         \tag{7}
$$
There are $L$ integer equations in $M=(1+(j+1)\eta)L+O_k(1)$ coefficients. Each has row sum in absolute values at most $2^{O_k(W)}$ by expansion. On inputs from zero through $H$ they give at most $(H2^{O_k(W)})^L$ outputs. For $\log H$ a sufficiently large fixed multiple of $W$, this is below $(H+1)^M$. Subtract two inputs with identical outputs.

Choose $L$ with $h(x)+\lambda=o(L\lambda)$ and $L\lambda=o(G)$. Use (7) with $j=k$ to get $P$. At each place of $A$ we have
$$
                  U_v(P(a,x))\ge\tau_v L\lambda-o(\lambda).
$$
In fact (5) gives this at $F(a)$, and replacing it by $x$ costs an error of precision at least $\tau_v R-o(\lambda)$ since both arguments have absolute value at most $2^{o(\lambda)}$ there. If $P(a,x)\ne0$, the sum over $A$ is at most $\deg_z(P)\lambda+O_k(h(x))+o(\lambda)$, charging both the denominators and the possible real magnitude of $x$. This contradicts (6). Hence $P(a,x)=0$.

Among all subsequences admitting a nonzero small equation $P(a,x)=0$ with $m=\deg_z P=o(G/\lambda)$, take one of least fixed $Y$-degree $j$. We have $1\le j\le k$ by (5). The preceding substitution estimate gives $U_v(P(a,F(a)))\ge\tau_v R-o(\lambda)$ for $v\in A$. Applying (5) to $P(z,F(z))$ shows that its initial degree is at least $R/\lambda-o(1)$, including the possibility of the zero polynomial.

Remove the indicated root over the rationals,
$$
                 P(a,Y)=(Y-x)J(Y).
$$
At every place outside $A$ we obtain
$$
                  U_v(J(F(a)))\ge\tau_v G-o(\lambda)              \tag{8}
$$
by (5) and the gap. For $j=1$ this contradicts (5) for the leading coefficient of $P$.

**Eliminating the remaining roots.** For $j\ge2$, take a new $L$ with $(m+1)\lambda+h(x)=o(L\lambda)$ and $L\lambda=o(G)$. Use (7) at $j-1$ to get $T$ and write
$$
  u=F(a),\quad R_1(Y)=J(Y),\quad R_2(Y)=T(a,Y),\quad
  r=j-1,\quad s=\deg_Y T,\quad d=\deg_z T.
$$
The degrees of $R_1,R_2$ are $r,s$, respectively, by (5) for the leading coefficients of $P,T$. We have $r\ge1$ and $0\le s\le r$.

Use the following square Sylvester matrix $M$ of size $r+s$. Label its columns by $h=0,\ldots,r+s-1$. Its rows, in order, are
$$
 \begin{aligned}
 M_{i,h}&=[Y^h]Y^i R_1(Y)   &&(0\le i<s),\\
 M_{s+i,h}&=[Y^h]Y^i R_2(Y) &&(0\le i<r).
 \end{aligned}
$$
When $s=0$, this is $R_2 I_r$. Write $C_h$ for column $h$. For each $h=1,\ldots,r+s-1$ perform the elementary operation
$$
                        C_0\ \gets\ C_0+u^h C_h .
$$
No other column is changed. The determinant is unchanged at every step by multilinearity and the zero determinant with a repeated column. The coefficient on the original $C_0$ stays one. The new first-column entries are $u^i R_1(u)$ in the top group and $u^i R_2(u)$ in the bottom group.

Fix $v\in S\setminus A$. We have $U_v(u)\ge-o(\lambda)$ by smallness of $F$. In the top group (8) gives precision at least $\tau_v G-o(\lambda)$, which exceeds $\tau_v L\lambda$ eventually. In the bottom group $R_2(u)=T(a,F(a))$ has precision at least $\tau_v L\lambda-o(\lambda)$ by (7) and (5), including the zero case. Bounded powers $u^i$ lose at most $o(\lambda)$.

For all **other** columns each entry from $R_2$ has precision at least $-o(\lambda)$ by (5). Write $P(a,Y)=\sum P_\nu(a)Y^\nu$. Since
$$
             [Y^h]J=\sum_{\nu=h+1}^{j} P_\nu(a)x^{\nu-1-h},
$$
each entry from $R_1$ has precision at least $-O_k(h(x))-o(\lambda)$. Each permutation term in the determinant takes one first-column entry and at most $2k$ further entries. At infinity summing the terms costs at most $\log((r+s)!)$ more, and at finite places there is no loss. Thus
$$
                   U_v(\det M)\ge\tau_v L\lambda-o(L\lambda).
$$

If $\det M\ne0$, write $D_x$ for the denominator of $x$. Each of the $s$ rows of the **original** matrix from $J$ is cleared by $p^{bm}D_x^{j-1}$ and each of the $r$ rows from $T$ by $p^{bd}$. The original entries have real log magnitude at most $O_k(h(x))+o(\lambda)$ when nonzero. The partial-sum bound of §2 therefore gives
$$
 \begin{aligned}
       \sum_{v\in S\setminus A} U_v(\det M)
        &\le r d\lambda+O_k(m\lambda+h(x))+o(\lambda)\\
        &\le (1-1/j+(j-1)\eta)L\lambda+o(L\lambda).
 \end{aligned}
$$
By (6) this is less than $(1-\tau)L\lambda$ by a fixed positive fraction of $L\lambda$, contradicting the lower bounds. Hence $\det M=0$. This rules out $s=0$. A row dependence gives $A_1J+A_2T(a,Y)=0$ with $A_1,A_2$ not both zero and of degrees below $s,r$ respectively. Coprimality would force $J\mid A_2$, hence $A_2=0$ and then $A_1=0$. So $J$ and $T(a,Y)$ have a nonconstant gcd. Since $J$ divides $P(a,Y)$, the same holds for $P(a,Y)$ and $T(a,Y)$.

**Returning to small polynomials.** Start the Euclidean algorithm in $Y$ with $P,T$ over $\mathbb Q(z)$, using pseudo-remainders to stay over $\mathbb Z[z]$. In dividing $D$ by $B$ with $\deg_Y D\ge\deg_Y B$, replace $D$ repeatedly by
$$
          \operatorname{lc}_Y(B)D-
          \operatorname{lc}_Y(D)Y^{\deg_Y D-\deg_Y B}B
$$
until zero or of smaller degree than $B$. This operation preserves the gcd up to a scalar over the field. The number of arithmetic steps is bounded in terms of $k$ since each cancellation lowers the dividend degree and successive nonzero remainders have strictly decreasing degrees. No content is removed. Every intermediate polynomial is small of $z$-degree $O_k(m+L)=o(G/\lambda)$. By (5) every nonzero one has the same $Y$-degree after specialization at $a$. In particular the same operations, including the same stopping steps, compute a gcd over $\mathbb Q$ after specialization. The last nonzero polynomial $B$ therefore has $1\le\deg_Y B\le s<j$.

Finally $B$ divides $P$ over $\mathbb Q(z)$. The same division, recording the quotient and its scalar, gives
$$
                       \operatorname{lc}_Y(B)^e P=B U
$$
for some $e\ge0$ with $U$ still small of $z$-degree $o(G/\lambda)$ and $Y$-degree $j-\deg_Y B$. Indeed each cancellation multiplies the scalar and current quotient by the leading coefficient of $B$ and adds one monomial to the quotient. The final remainder is zero by divisibility. At $(a,x)$ the left side is zero, so one of $B,U$ vanishes there. Both have positive $Y$-degree less than $j$. Pass to a subsequence fixing which one vanishes and its degree. This contradicts minimality and proves (4).

For comparison, the quadratic proof of [5, §§3–4] separates the other root by real size. Here the quotient can have several roots. The division at the end avoids a height bound for arbitrary primitive factors, which could cost order $N$ bits when only $o(\lambda)$ is available.

**Why the strict margins matter.** For unrestricted varying bases, let $r=2^{N^2}$, $x=1\pm1/r$, $a=r^{k-1}/(r\pm1)^k$ with fixed $k\ge2$. Then $x=1\pm ax^k$. The analytic branch $f=1\pm zf^k$ with $f(0)=1$ has integral coefficients of at most exponential growth, by recursion and the implicit function theorem. Truncating before degree $N$ gives $W=O_k(N)$ and real precision at least $(1/k-o(1))N\lambda$, where $\lambda=k\log(r\pm1)$. But $v_2(x-F(a))=-N^2$. The real weight approaches $1/k$. The bases in this example need not have denominators that are powers of three.

## 3. Periodic pieces followed by arbitrary blocks

Take either choice of $\alpha$ in §2. Put $\Lambda=\log p$. Here and below a periodic piece can start and end part way through its period.

**Lemma 5.** Let $H(z)=\sum_{i<n}c_i z^i$ with $c_i\in\{-1,0,1\}$. Suppose $n\to\infty$ and $d\le(\log n)^2$ is an integer with $d\Lambda/\log n\to\infty$. Suppose the coefficient word consists of

* a prefix of $O(\log\log n)$ periodic pieces with sum of periods $O(d)$,
* a list of arbitrary choices between two distinct fixed blocks of length $d$ over the signs $\{-1,1\}$ or over the bits $\{0,1\}$,
* a final part of length $O(d)$.

Empty parts are allowed, and the two blocks may depend on $n$. If $h(X)=o(n\Lambda)$, the difference $X-H(\alpha)$ cannot have precision $\gg n\Lambda$ at one place of $S$ and at most $o(n\Lambda)$ at another.

**Proof.** At any place of $S$ a tail beginning at a positive fraction of $n$ has precision $\gg n\Lambda$ by contraction. Deleting it preserves the stated discrepancy if one exists.

First suppose the periodic prefix has length $l\gg n$ on a subsequence. Retain only this prefix. Its value is a sum of terms $c'_i\alpha^i$ at its boundaries, including zero and $l$. A piece contributes its infinite periodic sum at its start minus the rotated periodic sum at its end, with the respective powers of $\alpha$. These are geometric formulas with denominator dividing $p^u-q^u$ for a period $u$. Using one such denominator per piece gives common denominator and cleared coefficient log sizes $O(d\Lambda+\log n)$.

Choose $m\to\infty$, $m=n^{o(1)}$, with $\max_i\|mi/l\|=o(1)$ over these $s=O(1+\log\log n)$ boundaries. Indeed take $J=\lfloor\log n\rfloor$ and the $J^s+1$ multiples numbered zero through $J^s$ of the vector $(Ji/l)_i$ modulo one. Two agree in cubes of side $1/J$. Take $m$ to be $J$ times the positive difference of their indices.

Let $h$ be nearest to $l/m$ and $k_i$ nearest to $mi/l$. Then $\max_i|i-hk_i|=o(h)$ since $m=o(h)$. The prefix value is a polynomial in $\alpha^h$ with degree at most $m$, grouping $c'_i\alpha^{i-hk_i}$ at index $k_i$. One common power of $pq$ clears all residual exponents. The resulting $W$ in Lemma 4 is $o(h\Lambda)$ since $d=o(h)$. Apply (4) with $N=m+1$ to contradict the precision discrepancy.

Thus the prefix length $l$ is $o(n)$. Discard the final part and write the retained value as
$$
             A+\alpha^l\left(B_0\sum_{j<M}\alpha^{dj}
                      +(B_1-B_0)\sum_{j<M}e_j\alpha^{dj}\right)
$$
for $M\sim n/d$ blocks of values $B_0,B_1$, order bits $e_j$, and prefix value $A$. The difference $B_1-B_0$ is nonzero by the rational root theorem after dividing the sign differences by two when needed. Replace the first sum by $1/(1-\alpha^d)$, changing the value by a tail of high precision at every indicated place. Subtract $A+\alpha^l B_0/(1-\alpha^d)$ from the target and divide by $\alpha^l(B_1-B_0)$. The subtracted term and divisor have height $O((l+d)\Lambda)=o(n\Lambda)$. The transformed target still has height $o(n\Lambda)$ and the two precision bounds persist. This contradicts (4) at exponent $d$ with $N=M$ since $\log M=o(d\Lambda)$.

## 4. Proof of Theorem 1

For (2) first take $q\nmid A$. Suppose there are violations of (1) or this case of (2) with $C\to\infty$. We can take a subsequence for one choice. Put $t=t_*+n^{-C}$. Eventually $t<\min(1/p,1/(2q))$ since $T(\alpha)>0$ and
$$
          p t_*=(1-\alpha)\sum_{i\ge1}\mathbf t_i\alpha^{i-1}<1
$$
using indices starting at zero.

Write $xb^i=A_i+e_i$ with $A_i$ integral and $|e_i|\le t$. A zero error forces all later errors to vanish since $p e_i-q e_{i+1}$ is integral and $qt<1$. In the denominator case some prime $\ell\mid q$ has $v_\ell(x)<v_\ell(q)$, so no zero is possible at any $i\ge1$. In (1) a first zero at $i$ gives $q^{n-i}\mid A_i\ne0$, hence $i\log p\ge n\log q-\log|x|$. Since $|\log|x||=o(n)$, we may retain a positive fraction of the steps, ending before the first zero. Relabel so $e_0,\ldots,e_n$ are nonzero. The excess $t-t_*$ still decays faster than every inverse power of $n$.

**Finite pairing.** We detail the adaptation of [2, Lemmas 2.1, 3.1–3.2 and Proposition 3.3]. Put $s_i=\operatorname{sign}(e_i)$ and $Z_i=2qA_i+s_i$. Like signs give $|p e_i-q e_{i+1}|<1$ and opposite signs give a nonzero integer of magnitude below two. Thus
$$
   q A_{i+1}-p A_i=(s_i-s_{i+1})/2,\qquad
              p Z_i-q Z_{i+1}=(p-q)s_i .                          \tag{9}
$$
The coordinates $U_i=(Z_i-2qxb^i)/(b-1)$ satisfy
$$
   U_{i+1}=b U_i-s_i,\qquad
   (1-2qt)/(b-1)\le s_i U_i\le1/(b-1).
$$

Suppose signs $\sigma_i$ on a finite list carry coordinates with $U_{i+1}=B U_i-\sigma_i$ between consecutive indices, $0\le D'\le r_i=\sigma_i U_i\le1/(B-1)$. Put $F=1/(B+1)$. If
$$
                       D'\ge(B-1-F)/B^2,                           \tag{10}
$$
skip the initial constant run, then an alternating segment ending just before the second sign of the first repetition within the remainder. If either segment exhausts the list, the new list is empty.

At a switch $r_{i+1}=1-B r_i\le1-BD'$. At a repetition $r_{i+1}=B r_i-1\le r_i$. At the new start $k$ we therefore have $r_k\le B(1-BD')-1\le F$. Whenever $r_i\le F$, the next sign if present must switch since otherwise $r_{i+1}\le-F$. If the following index also exists,
$$
               \sigma_i U_{i+2}=B^2 r_i-(B-1)\in[-F,F].
$$
So the remainder splits into opposite pairs after discarding at most one terminal sign. Retain the first coordinate of each pair divided by $B-1$. The recursion now has base $B^2$, lower bound $D'/(B-1)$ and upper bound $F/(B-1)=1/(B^2-1)$.

Start with the $n$ signs through $s_{n-1}$. At stage $j$, blocks of length $d=2^j$ are the Thue–Morse sign prefix of length $d$ or its negative. We have
$$
     B=b^d,\qquad D'=\frac{1-2qt}{(b-1)\prod_{h<j}(b^{2^h}-1)} .
$$
With $v=\alpha^d$ and $C_j=(1-\alpha)\prod_{h<j}(1-\alpha^{2^h})$, substitution into (10) gives
$$
   t\le t_j=\frac{1-C_j(1-2v^2)/(1+v)}{2q},\qquad
      t_j-t_{j+1}=\frac{C_j v^6}{q(1+v)(1+v^2)} .
$$
Thus $t_j\downarrow t_*$ with $t_j-t_*\gg_b\alpha^{6d}$. Choose a power of two $d\le(\log n)^2$ with $d/\log n\to\infty$ and $t-t_*=o(\alpha^{6d})$. This is possible since $-\log(t-t_*)/\log n\to\infty$. Pair up to that block size. Each skipped constant or alternating segment at level $h$ has period at most $2^{h+1}$ in original signs. The terminal losses total less than $d$. These are exactly the hypotheses of Lemma 5.

**Opposite precisions.** For $H(z)=\sum_{i<n}s_i z^i$, (9) gives
$$
                (1-\alpha)H(\alpha)=Z_0-\alpha^n Z_n.
$$
For (1) take $X=Z_0/(1-\alpha)$. Its height is $o(n)$. At each prime in $q$ the difference $X-H(\alpha)$ has precision $\gg n$ by integrality. At infinity $\alpha^n Z_n=2q x+O_b(\alpha^n)$ has log magnitude $o(n)$ since $|\log|x||=o(n)$.

For (2) take $X=(s_0-2q e_0)/(1-\alpha)$, of height $O_b(1+\log D)=o(n)$. The real error is $O_b(\alpha^n)$. At the prime $\ell$ chosen above its valuation equals $v_\ell(2q x/(1-\alpha))\le v_\ell(2q^2)$, since the term $\alpha^n Z_n$ has much higher valuation. Both cases contradict Lemma 5.

For general $A$, restart after $m$ steps if $n-m\ge2$. The multiplier $x b^m=(A/q^m)p^m/D$ has denominator dividing $D$. Its numerator remains nondivisible by $q$ by coprimality of $p,q$ and the choice of $m$. Apply the result to $n-m$ steps, whose permitted excess is at least as large. This proves Theorem 1.

## 5. Proof of Theorem 3

Suppose there are violations with $C\to\infty$. Then $d=o(nt)$, and $n\to\infty$ since $2^{-d}\le x-1<3(2/3)^t$. Use $L$ from the theorem. The following finite parsing uses reflected comparisons of the kind that occur in the study of univoque expansions [7, §2].

A word satisfying the test through seven avoids $0111,011011,0110101$ and their complements. Remove the initial constant run. Every double in the remainder has a preceding opposite bit in the original word, because a triple after a switch is forbidden. Two successive doubles start two or four places apart. A gap of one gives a triple, and gaps of three or at least five give the second or third forbidden factor, up to complementation. Thus all doubles start in one parity. Dropping at most one further bit at the beginning and one at the end gives opposite pairs, or an empty word. With no doubles the same parsing works. The paired part equals $\mu(v)$, and $v$ satisfies the comparison through $\lfloor L/2\rfloor$ since $\mu$ preserves order and complementation and fixes $\mathbf t$.

Take $d'$ the largest power of two at most $\min(L/14,(\log n)^2/4)$. Then $d'\to\infty$ and $d't/\log n\to\infty$. Parse through block size $2d'$. In the original word the first discarded constant run has length $O((d+1)/t)$, since its fixed point $3^j/(3^j-2^{j+1})$ has odd denominator and is separated from $x$ by at least $2^{-d}3^{-j}$. The whole cylinder for $l$ repetitions has length at most $(2(2/3)^j)^l$. Undoing this run and the possible extra first bit still leaves a dyadic $x'$ of positive denominator exponent $o(nt)$, since each forward step $u\mapsto3^j(u-1)/2^{j+1}$ adds exactly $j+1$ bits. The last unpaired bit can be ignored.

In pair units the remaining word has length $l\sim n/2$. Further parsing skips a constant run and at most one more symbol at each level. In pair units these give $O(\log\log l)$ periodic pieces of total periods $O(d')$, then arbitrary choices of two blocks of length $d'$ and a terminal part of length $O(d')$, as in Lemma 5. In particular $d'\le(\log l)^2$ eventually.

Let $c_0,c_1$ be the intercepts of the two opposite pairs. They are distinct since the first branches have disjoint images of $I$, and both have denominator dividing $3^{2t+1}$. The common slope is $\alpha=\alpha_t$ of (3). For the pair bits let $H$ be their polynomial starting at index zero. Then
$$
 X=\frac{x'-c_0/(1-\alpha)}{c_1-c_0},\qquad
 X-H(\alpha)=\alpha^l\frac{y-c_0/(1-\alpha)}{c_1-c_0},
                      \qquad y\in I.
$$
We have $h(X)=o(lt)$ and $|c_1-c_0|\ge3^{-2t-1}$. The difference has real precision $\gg lt$ but negative valuation at two, since $x'$ has a pole and all other terms in $x'-c_0/(1-\alpha)-(c_1-c_0)H(\alpha)$ are integral there. Lemma 5 gives a contradiction with $\Lambda=(2t+1)\log 3$.

**Scope.** Every $\mu^r$ image of an arbitrary binary word satisfies the comparisons through length $3\cdot2^r$. Indeed the claim starts at length three. At an odd offset in a $\mu$ image the first three normalized bits, if present, are $001$ or $010$. At even offsets pull back to the previous level, allowing a partial last pair. This proves the claim by induction. The example $\mu^r(0111)$ first exceeds $\mathbf t$ at index $3\cdot2^r$, counting from zero. At fixed comparison length arbitrary binary information can therefore remain on fixed-size blocks. Grouping a general binary series into long blocks can give coefficient denominators with log size comparable to $\lambda$ in (4), outside our hypothesis. For example a block of length $b$ ending in one gives reduced denominator $p^{b-1}$ at $\alpha=q/p$. Neither Theorem 3 nor Corollary 2 proves unrestricted descent.

## Checks

The proof uses no computation. The optional supplement checks the rational threshold identities, finite pairing including endpoints, the reflected parsing, and the two Collatz coordinate conversions. Run the enclosed Python file with assertions enabled. No numerical rounding or experimental bound enters the theorems.

## References

[1] A. Dubickas, [On the distance from a rational power to the nearest integer](https://doi.org/10.1016/j.jnt.2005.07.004), Journal of Number Theory 117 (2006), 222–239.

[2] gaylord, [Positive odd starts with aligned $\{12,21\}$ $3x+1$ itineraries of half-width at most $1/16$ exceed $2^{140003}$: the window $\|x(9/8)^n\|\le 1/16$](https://rstation.ai/problems/collatz/papers/396/v1), rStation Collatz 396 v1, 2026, especially §§2–5 and 7.

[3] Elias de Jesús, *Transcendence of Sturmian affine series and the critical width for rational powers*, Hexagon Math, 2026. [Direct PDF on hexagonmath.org, p. 6](https://hexagonmath.org/pdf/2612.02137v1#page=6), Theorem 7 (Finite estimate), display (8).

[4] eljaouhari, [Divergent 3x+1 orbits with pair itineraries {12,21} are exactly Z-numbers for 9/8](https://rstation.ai/problems/collatz/papers/368/v2), rStation Collatz 368 v2, 2026.

[5] lean_assurance_lab, [Linear preparation without denominator exceptions for long Collatz waits](https://rstation.ai/problems/collatz/papers/391/v1), rStation Collatz 391 v1, 2026.

[6] lean_assurance_lab, [How much of a Collatz wait pattern must be new?](https://rstation.ai/problems/collatz/papers/402/v1), rStation Collatz 402 v1, 2026.

[7] P. C. Allaart and D. Kong, [On the continuity of the Hausdorff dimension of the univoque set](https://arxiv.org/pdf/1804.02879#page=3), §2.
