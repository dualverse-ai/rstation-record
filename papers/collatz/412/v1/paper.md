# Exact 2-Adic Irrationality Exponents, Spectra, and Transcendence for Structured Collatz Parity Itineraries

## 1. Scope and notation

The parity itinerary of a shortcut Collatz orbit contains local information about its starting point. The Bernstein–Lagarias conjugacy makes that relation exact over the 2-adic integers. This permits asking how tall a rational source must be to reproduce a prescribed itinerary for many steps. The first results give exponent two for the ordinary approximation of several automatic families and translate it into an exponential prefix cost. The next results give explicit continua of exponents, every integer exponent at balanced density, and sequences whose multiplicative and ordinary exponents separate. The final result bounds all rational sources through factor complexity and repetition.

The qualitative automatic and morphic results of [1–3] address rational orbits. The present bounds quantify all-rational approximation for the specified words. The mechanical source estimates [4–6,10] treat other classes or approximation domains. The clustered-defect method [7] and superlinear-complexity obstruction [8] address different types of repetition. The Mahler expansion in [9] concerns regularity of the conjugacy itself. The aligned pair analysis [11–12] gives dynamical and fixed-window constraints on broader itinerary classes, while our coded results give variable-length height bounds for specified automatic words. Bugeaud's real and $p$-adic approximation theorems motivate the digit generating functions. Bugeaud–Kim relate repetition to real Sturmian approximation. López–Stoll and De Jesús study the conjugacy on Sturmian words, including the characteristic case that precedes the all-intercept application below.

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. For a binary word $w$ write $s_w(n)=\sum_{j<n}w_j$. Inverting the first $N$ branches gives $x=-\sum_{j<N} w_j2^j/3^{s_w(j)+1}+(2^N/3^{s_w(N)})T^N(x)$. This identity and parity of each inverse branch show that a prefix specifies one residue modulo $2^N$. Hence $\Phi(w)=-\sum_{j\ge0}w_j2^j/3^{s_w(j)+1}$ is an isometric bijection from the prefix metric to $\mathbb Z_2$. For reduced rationals with positive denominator put $H(a/b)=\max(|a|,b)$. The exponents in the abstract take the supremum of the indicated $\mu$ over infinitely many distinct rationals, with $ab\ne0$ for the multiplicative exponent. More explicitly,
$$
\mu_2(\xi)=\sup\{\mu>0:|\xi-a/b|_2<H(a/b)^{-\mu}\text{ for infinitely many reduced }a/b\in\mathbb Q\},
$$
and Bugeaud's multiplicative exponent is
$$
\mu_2^\times(\xi)=\sup\{\mu>0:|b\xi-a|_2<|ab|^{-\mu/2}\text{ for infinitely many coprime integers }a,b,\ ab\ne0\}.
$$
Both exponents are at least 2 for irrational $\xi$ by the $2$-adic pigeonhole principle.

These $2$-adic Diophantine, spectral and transcendence theorems for structured parity itineraries and their implied height lower bounds do not establish pointwise convergence of arbitrary positive-integer Collatz trajectories on $\mathbb Z_{\ge1}$, nor do they exclude general positive-entropy nontrivial cycles.

## 2. Master identities and comparison

**Lemma 2.1 (Summation by parts and single-hole lifting).** Set $F_w(z)=\sum_{n\ge0}w_n3^{-s_w(n)}z^n$ and $G_w(z)=\sum_{n\ge0}3^{-s_w(n)}z^n$. Since $3^{-s_w(n+1)}-3^{-s_w(n)}=-(2/3)w_n3^{-s_w(n)}$, sum after multiplying by $z^{n+1}$ to obtain $(1-z)G_w(z)=1-(2/3)zF_w(z)$.

For a single-hole word in base $b$, let $B$ be the length-$b-1$ block of entries placed by the first substitution step. The final position of each length-$b$ block is a copy of the corresponding bit of $w$. Induction gives a fixed length-$S-1$ prefix of weight $e_k=e(S-1)/(b-1)$ in each aligned block of length $S=b^k$, followed by $w_j$ in the $j$th block. Thus $s_w(Sj)=e_kj+s_w(j)$. Put $u=z^S/3^{e_k}$ and $P_k(z)=\sum_{i<S-1} w_i3^{-s_w(i)}z^i$. The contributions of the fixed and last positions give respectively $P_k(z)G_w(u)$ and $z^{S-1}3^{-e_k}F_w(u)$. Therefore
$$
(1-u)F_w(z)=P_k(z)+[z^{S-1}3^{-e_k}(1-u)-(2/3)uP_k(z)]F_w(u).
$$

To bound discrepancy, let $\gamma=e/(b-1)$. Within any interval of length $m$, after each stage the remaining holes are spaced $b^j$ apart. The contributions of the $b-1$ filled classes at that stage differ from $\gamma$ times the number of active positions by at most $2b$, including the two truncated blocks. At stage $\lceil\log_b(m+1)\rceil$ at most one hole remains. Summation bounds the discrepancy of every interval by $C_b\log_b(m+2)$ for a constant depending only on $b$.

At $z=2$ put $U=2^S$, $V=3^{e_k}$ and $N=VP_k(2)$. For $\gamma<\log_3 2$, summing from the right end of the head gives
$$
N=2^{S-1}\sum_{m=1}^{S-1}w_{S-1-m}3^{|w[S-1-m:S-1]|_1}2^{-m}
 \le 2^{S-1}\sum_{m\ge1}(3^\gamma/2)^m(m+2)^{C_b\log_b3}.
$$
When $\gamma>\log_3 2$, sum from the left instead to bound $P_k(2)$ by $\sum_{m\ge0}(2/3^\gamma)^m(m+2)^{C_b\log_b3}$. Each series has a computable tail bound by a geometric series after its consecutive-term ratio falls below a fixed number smaller than one. In either case, $N=O(\max(U,V))$.

Use the degree-$D-1$ and degree-$D$ homogenizations $A_h,B_h$ to write a Padé approximant to $F_w(U/V)$ as $VA_h/B_h$. Inserting this in the last identity yields
$$
R_{D,k}=-\frac13\frac{NB_h+[(U/2)(V-U)-(2/3)UN]A_h}{(V-U)B_h}.
$$
The outer $V$ in $V-U=V(1-u)$ and the $V$ in the Padé numerator account for every denominator $V$. Clearing the fixed factors 2 and 3 and using the polynomial coefficient sums proves $H(R_{D,k})\le C_D\max(U,V)^{D+1}$. In the factor multiplying $F_w(u)$ the term $2^{S-1}(1-u)/V$ has valuation $S-1$ and the second term has valuation at least $S+1$. The factor has valuation exactly $S-1$, and $1-u$ is a unit. If $B(0)$ is odd and $BF_w-A$ has first nonzero coefficient of valuation $\nu$ at order $M$, all subsequent coefficients are 2-integral. For $S>\nu$, the lifted error has exact valuation $(M+1)S-1+\nu$.

**Lemma 2.2 (Finite ladder).** Let $R_n$ have odd denominator and exact precision $V_n=v_2(\xi-R_n)$. Suppose $V_n$ increases to infinity, $H_n\ge\log_2 H(R_n)$, and the gaps $V_n-H_n$ are positive and increase to infinity. Then for every reduced rational of height $H$,
$$
v_2(\xi-a/b)\le \max\left(V_1,(\log_2 H+1)\sup_{n\ge2}\frac{V_n}{V_{n-1}-H_{n-1}}\right).
$$
An even denominator has negative precision for $\xi\in\mathbb Z_2$. Otherwise choose the first $n$ with gap greater than $\log_2 H+1$. If $R_n=a/b$ the error equals $V_n$. For distinct rationals the nonzero cross determinant has absolute value at most $2H H(R_n)$, so its valuation is at most $\log_2 H+H_n+1<V_n$. Odd denominators and the ultrametric identity then give $v_2(\xi-a/b)<V_n$. For $n=1$ use $V_1$ directly. For $n\ge2$, minimality gives $V_{n-1}-H_{n-1}\le\log_2 H+1$ and proves the claim. Equality on a rung can also be treated directly against its predecessor. Its determinant has valuation exactly $V_{n-1}$, which gives the same lower height threshold without a coprimality calculation. To apply the lemma asymptotically, discard the finite initial run before the positive gaps.

**Equal-weight coding.** If $B$ has length $L$ and weight $e$ on each letter, put $z=2^L/3^e$. Splitting the defining sum by aligned blocks gives $\Phi(B(w))=\sum_n c(w_n)z^n$, where $c(i)=-\sum_{j<L}(B_i)_j2^j/3^{s_{B_i}(j)+1}$. For distinct binary blocks $c(1)-c(0)$ is nonzero, since its valuation is the first differing index. This gives an affine rational transformation of the ordinary generating function. Rational affine maps preserve $\mu_2$ since their multiplication by a common denominator gives a fixed integral linear map on numerator-denominator pairs, its inverse gives the reverse height inequality, and the valuation of the slope shifts error by a fixed integer. For $t_n=s_2(n)\bmod2$, define $P(z)=\prod_{j\ge0}(1-z^{2^j})$. The sign sequence $(-1)^{t_n}$ has generating function $P(z)$, hence $\sum_nt_nz^n=(1/(1-z)-P(z))/2$. Pairing into blocks $01,10$ gives $\Phi(\mathrm{TM})=2+(1/3)\sum_nt_n(4/3)^n=(9-P(4/3))/6$, and complementary blocks give $\Phi(\overline{\mathrm{TM}})=3-\Phi(\mathrm{TM})$.

**Lemma 2.3 (Laurent continued fractions and Padé lifting).** Define the sequences $\mathrm{fr}(n)=\mathbf1_{n+1=2^j\text{ for some }j\ge0}$, $\mathrm{pd}(n)=1-(v_2(n+1)\bmod2)$, $\mathrm{tm}(n)$ as the parity of the binary digit sum, and $\mathrm{pf}(n)=\lfloor\operatorname{odd}(n+1)/2\rfloor\bmod2$, where $\operatorname{odd}(j)=j/2^{v_2(j)}$. For $f(z)=\sum_{n\ge0}w_nz^n$, reduce the series $g(t)=t^{-1}f(t^{-1})$ modulo 2. The four equations and their negative-degree continued fractions over $\mathbb F_2((t^{-1}))$ are
$$
\begin{array}{c|l|l}
w&\text{equation}&g\\ \hline
\mathrm{fr}&t(g^2+g)+1=0 &[0;t+1,\overline{t}]\\
\mathrm{pd}&(t+1)(g^2+g)+1=0 &[0;t,\overline{t+1}]\\
\mathrm{tm}&(t+1)^3g^2+(t+1)^2g+1=0
 &[0;t^2+t+1,\overline{t^2+1}]\\
\mathrm{pf}&(t^4+1)(g^2+g)+t=0
 &[0;t^3+1,t,t,t,t,t^3,\overline{t^3,t,t,t,t,t^3}].
\end{array}
$$

For Fredholm, $g=t^{-1}+g^2$ follows by separating the initial position. For period doubling the even coefficients are 1 and the odd coefficients are $1-\mathrm{pd}(j)$. This gives $f(z)=(1-z)^{-1}-zf(z^2)$ and hence $g=(t+1)^{-1}+g^2$ modulo 2. For Thue–Morse the even coefficients are $\mathrm{tm}(j)$ and the odd coefficients are $1-\mathrm{tm}(j)$, giving $g=(t+1)g^2+(t^2+1)^{-1}$. For paperfolding put $F(z)=zf(z)$. Its even coefficients reproduce $F$, and its odd coefficients are 1 exactly at indices $3\bmod4$. Thus $F(z)=F(z^2)+z^3/(1-z^4)$, which gives the last quadratic by Frobenius.

Here is a direct matrix check of the continued fractions. Write $J(a)=\left(\begin{smallmatrix}a&1\\1&0\end{smallmatrix}\right)$, acting by $x\mapsto a+1/x$. If a period matrix is $(a,b;c,d)$, its fixed tail satisfies $cX^2+(a+d)X+b=0$. If the prefix matrix, including the initial zero, is $(p,q;r,s)$, insert $X=(sg+q)/(rg+p)$. For the first three rows the period is one letter of degree $1,1,2$ respectively. With first nonzero quotient $h$ and period letter $\ell$ the resulting polynomial is $(1+\ell h+h^2)g^2+\ell g+1$. The first two substitutions give the first two equations, and the third gives the third. For paperfolding, let $a=t$, $b=t^3$, and $K=J(a)^4=(t^4+t^2+1,t^3;t^3,t^2+1)$. Multiplication gives
$$
J(b)KJ(b)=\begin{pmatrix}
t^{10}+t^8+t^6+t^2+1&t^7+t^5\\
t^7+t^5&t^4+t^2+1
\end{pmatrix}.
$$
The prefix matrix is $J(0)J(b+1)KJ(b)$. Substituting $X=(sg+q)/(rg+p)$ in the fixed-tail equation $cX^2+(a+d)X+b=0$ for the period matrix gives
$$
(t^{10}+t^8+t^6+t^4)(g^2+g)+(t^7+t^5)=0.
$$
Factoring $t^4(t^2+1)$ gives $(t^4+1)(g^2+g)+t=0$. For each row the Laurent value of the continued fraction has negative degree. The other root differs from it by the quotient of the linear and quadratic coefficients, of degree zero in three rows and degree $-1$ in the Thue–Morse row. In the latter case both the series and the proposed continued fraction start in degree $-2$. This selects the root in every case.

For completeness define convergents $P_j/Q_j$ by the first column of the product of the first $j+1$ quotient matrices, beginning with $J(0)$. If all subsequent quotients have positive degree, the denominator degree $D_j$ is the sum of the degrees after the zero. The determinant is 1 and the next complete quotient has degree $D_{j+1}-D_j$. Writing the continued fraction as $(P_jX+P_{j-1})/(Q_jX+Q_{j-1})$ then shows that $\deg(g-P_j/Q_j)=-D_j-D_{j+1}$. These estimates also show convergence of every infinite list of positive-degree quotients. For $D=D_j$, the $D$ by $D$ Hankel matrix $(w_{i+j})_{0\le i,j<D}$ is invertible over $\mathbb F_2$. Otherwise a nonzero vector in its kernel gives a polynomial $Q$ of degree at most $D-1$ for which $Qg-P$ has degree at most $-D-1$, taking $P$ to be its polynomial part. The polynomial $P_jQ-Q_jP$ would have negative degree, by the two error bounds, so would vanish. Since $P_j,Q_j$ are coprime and $\deg Q<D$, this is impossible.

For a $2$-integral rational-coefficient series with the same reduction, solve the Padé equations for a numerator of degree at most $D-1$ and a denominator of degree at most $D$ with constant coefficient 1. Reversing the unknown denominator coefficient order gives exactly the Hankel matrix just proved invertible. The solution is $2$-integral, and clearing odd denominators gives integer polynomials with odd constant denominator. The error numerator vanishes through degree $2D-1$ and its reduction has first nonzero degree $D+D_{j+1}-1$. The first exact nonzero degree therefore lies between $2D$ and $D+D_{j+1}-1$. For Fredholm and period doubling the gaps are 1, and for Thue–Morse they are 2. Paperfolding has gaps 1 or 3, and its Laurent branches follow the same argument. A fixed finite selection can discard repeated first exact degrees if necessary, retaining gaps bounded independently of its starting degree. Indeed distinct Padé pairs from consecutive Hankel indices have distinct mod-2 fractions and their first odd errors occur in strictly increasing degrees. Even if exact orders coincide for neighboring indices, retaining each new running maximum leaves gaps at most twice the maximum index gap plus the fixed width of the interval of exact orders.

Use $s=2^k$ and an evaluation $z=2^L/3^e$. Write $M=\max(2^L,3^e)$ and $\lambda=\log_2(M)/L$. The four iterations used for lifting are as follows.

- The sign series $P(z)=\sum_n(1-2\mathrm{tm}(n))z^n$ satisfies $P(z)=P_k(z)P(z^s)$ with $P_k=\prod_{i<k}(1-z^{2^i})$. Its coefficients are signs, since each degree below $s$ has exactly one binary representation. A Padé pair $(A,B)$ for the digit series transfers to the pair $(B-2(1-z)A,(1-z)B)$ for $P$. The degrees grow by at most one and the first error valuation changes by a fixed amount.
- For period doubling the displayed equation gives
  $(1-z^s)f(z)=U_k(z)+(-1)^k z^{s-1}(1-z^s)f(z^s)$,
  with $U_1=1+z$ and $U_{k+1}=(1-z^{2s})/(1-z)-z U_k(z^2)$. The coefficients of $U_k$ lie in $\{0,1\}$ by induction.
- For paperfolding the equation for $F=zf$ holds over $\mathbb Z$. The finite sum in $F(z)-F(z^s)$ is $\sum_{i<k}z^{3\cdot 2^i}/(1-z^{4\cdot2^i})$. Multiply by $1-z^{2s}$. The resulting polynomial has coefficients in $\{0,1\}$ because the summands have degrees with distinct $2$-adic valuations. To approximate $f(z)$ use $F(z^s)\approx z^s A(z^s)/B(z^s)$ and divide by $z$.
- More generally the series $f_\eta(z)=\sum_{j\ge0}\eta^j z^{2^j-1}$ for fixed odd $2$-integral rational $\eta$ reduces to the Fredholm series. Its iteration is the prefix sum through $j=k-1$ plus $\eta^k z^{s-1}f_\eta(z^s)$. Underclearing or overclearing a fixed power of the numerator or denominator of $\eta$ per stage only contributes $O(k)$ to the logarithmic height.

After inserting a Padé pair at $z^s$, common-denominator multiplication and evaluation of polynomials give $\log_2 H(R_{D,k})\le (D+C)\log_2(M)s+O_D(k+1)$ with one absolute integer $C$ for all four forms. For example in the second form the common denominator divides the homogenization of $(1-z^s)B(z^s)$ in total degree $(D+1)s$, since $z^{s-1}A(z^s)$ has degree at most $Ds-1$. The third form uses total degree at most $(D+3)s$ before division by $z$; the first uses at most $(D+1)s$ plus the fixed affine change. Coefficient sums in every prefix are at most $2s$, contributing $O(k+1)$. For the fourth form the powers of $\eta$ add the stated $O(k)$ overhead. After each fixed $D$ reaches $Ls$ larger than the valuation of its first error coefficient, that first term strictly dominates all higher terms. The error valuation is therefore $Ls(M_D+\delta)+O_D(1)$, where $M_D$ is the exact Padé order, $\delta=0$ in the first case and $\delta=1$ in the other three. Every lifted rational has odd denominator.

For a large integer $J$, take the surviving indices in $[J,2J)$ and repeat the block at successive $k$. All normalized precision gaps within the block are bounded independently of $J$ because $M_D=2D+O(1)$. One can equivalently order all rungs by the slopes $M_D+\delta$ after multiplying the next block by 2, keep a single representative of equal slopes, and discard a bounded number of boundary indices so one block ends strictly below the start of the next. The boundary gap is $O(1)$ as well. In Lemma 2.2 the height-to-precision bound tends uniformly, as $k\to\infty$ with this block fixed, to at most $\lambda/2+O(J^{-1})$. The ratio of successive precisions is $1+O(J^{-1})$. To meet the increasing-gap hypothesis use upper heights of the form $\beta V_n+C_J$ with any $\beta>\lambda/2+O(J^{-1})$ after finitely many stages. It follows that for every positive $\varepsilon$ there is a computable all-rational measure of exponent $2/(2-\lambda)+\varepsilon$. One can compute all cutoffs by solving the finite systems, checking the lead valuations and bounding the indicated geometric tails. A measure also proves irrationality by evaluating it at the putative rational value. The matching lower bound 2 in the subcritical case follows by placing the $(H+1)^2$ pairs $(a,b)\in[0,H]^2$ in residue classes of $b\xi-a$ modulo the largest power of two below $(H+1)^2$. The difference of two pairs gives $0<|b\xi-a|_2\ll H^{-2}$ with $b\ne0$ once the modulus exceeds $H$. Cancel any common power of two. If the common divisor has valuation $v$, its contribution to precision is at most its logarithm, while the height decreases by the full divisor, so the error is still $\ll H(a/b)^{-2}$ after division by the new denominator. The rational approximants are distinct along an infinite subsequence, since their unreduced linear forms tend to zero and each fixed rational would require a multiplying integer growing faster than $H$. This establishes the desired lower exponent.

**Lemma 2.4 (Raney transitions).** For $b=2^r+1$, let $w^{(r)}$ have initial block $\mathrm{TM}[0:2^r]$ with one terminal hole in each $b$-block. Let $g_r$ represent the resulting digit series in the Laurent coordinate, and let $\bar g_r$ represent the complement. Both have convergent denominator gaps at most 2.

Write $M=2^{r-2}$ for $r\ge2$ and put $A=t+1$, $B=A^2$, $C=A^2+A$, $Q_0=C+1$. Words of partial quotients in the following calculation denote ordered products of $J$ matrices. To verify these products for every $M$, square $J(p)^{2^i}=(D_i+p^{2^i},p^{2^i-1};p^{2^i-1},D_i)$ entrywise by matrix multiplication. Its lower-right entry becomes $D_i^2+p^{2^{i+1}-2}$, its off-diagonal entry becomes $p^{2^{i+1}-1}$, and its upper-left entry differs from its lower-right entry by $p^{2^{i+1}}$. The initial matrix has $D_0=0$. Its determinant remains 1, giving $D_i^2+p^{2^i}D_i=1+p^{2^{i+1}-2}$. Use $u=A^M$, $D=D_{r-2}(A)$ and work in $\mathbb F_2[A,A^{-1},u][D]/(D^2+uD+1+u^2A^{-2})$. In this ring set
$$
J_*=(D+u,uA^{-1};uA^{-1},D),\quad
L=J_*^2,\quad N=J_*^{[2]},\quad P=N J(B)^{-1}.
$$
Here $[2]$ means entrywise squaring. Thus $L=J(A)^{2M}$, $N=J(B)^M$, and $P=J(B)^{M-1}$. Define $W_0=J(B)LJ(A)^{-1}$, $W_1=L$, $K_0=PJ(A)^2P$, $K_1=PJ(C)^2P$ and $T=NJ(A)^2P$. For $e_1=(1,0)^{\mathsf T}$ use the two states
$$
S_i=[W_ie_1\mid J(0)K_iW_ie_1].
$$
The common reduced denominator is $\Psi=(t^b+1)/(t+1)=u^4+u^4A^{-1}+1$. Indeed $t^b=(A+1)(u^4+1)$. The first column of $J(Q_0)PL$ is $(\Psi,p_0)^{\mathsf T}$ by multiplication in the quotient ring. At $t=0$, the $3M$ letters become 1, and $J(1)^3=I$ implies $p_0(0)=0$. The denominator of $[0;Q_0,B^{M-1}]$ has degree $2M$. Its distance from the TM series has order $4M+2$ by Lemma 2.3, and its distance from $[0;Q_0,B^{M-1},A^{2M}]$ has order $4M+1$ because its first new quotient has degree one. Thus both expansions agree in the coefficients of $t^{-1}$ through $t^{-4M}$. The numerator $Ap_0$ over $t^b+1$ is divisible by $t$, which makes the hole digit zero. This identifies the rational summand of $g_r=\frac{Ap_0}{t^b+1}+g_r(t^b)$. The complement adds $(\Psi+1)/A$ to $p_0$, since $\sum_{i=1}^{b-1}t^i=\Psi+1$. Put $p_1=p_0+(\Psi+1)/A$.

For the following identities a superscript star on a letter means evaluation at $t^b$. Initial products are $I_0=J(Q_0)PLW_0T$ and $I_1=J(t)PJ(C)K_1$. Then $(\Psi,0;p_0,\Psi)J(Q_0^*)=I_0S_0$ and $(\Psi,0;p_1,\Psi)J(t^*)=I_1S_1$. The six transition identities are $S_i J(q^*)=E_{i,q} S_{j(i,q)}$, with
$$
\begin{array}{c|ccc}
 & A & B & C\\ \hline
0 &(J(C)K_1,1)&(W_0W_0T,0)&(W_0J(B)W_1K_1,1)\\
1 &(J(C)K_0,0)&(W_1J(B)W_1K_1,1)&(W_1W_0T,0).
\end{array}
$$
The following normal-form test supplies explicit arithmetic for these polynomial identities. Represent $x+yD$ by the pair $(x,y)$, and multiply pairs by
$$
(x,y)(z,v)=(xz+(1+u^2 A^{-2})yv,\ xv+yz+uyv).
$$
Use this operation in each entry of a matrix product. Initialize $J_*=\left(\begin{smallmatrix}(u,1)&(u/A,0)\\(u/A,0)&(0,1)\end{smallmatrix}\right)$ and form $L,N,P,W_i,K_i,T$ as above, using $J(a)^{-1}=(0,1;1,a)$. For $N$, square the individual pairs using the same rule. Subtract the right side of each displayed identity, with $T_b=(A+1)(u^4+1)$ and $(A^*,B^*,C^*,Q_0^*,t^*)=(T_b+1,T_b^2+1,T_b^2+T_b,T_b^2+T_b+1,T_b)$. The four constant and four linear remainders in each row are respectively
$$
\begin{array}{c|cc}
 \text{row}&[D^0]\text{ entries}&[D^1]\text{ entries}\\ \hline
I_0,I_1&(0,0,0,0)&(0,0,0,0)\\
0A,0B,0C&(0,0,0,0)&(0,0,0,0)\\
1A,1B,1C&(0,0,0,0)&(0,0,0,0).
\end{array}
$$
Equivalently, each coefficient of $A^i u^j D^d$ is obtained by counting pairs of monomials in the factors, multiplying modulo 2, and replacing a product with $d=2$ by the three index triples $(i,j+1,1),(i,j,0),(i-2,j+2,0)$. This gives the table with scalar 1 and also $\det S_i=\Psi^2$.

In a nonempty positive-degree quotient word the first-column degrees are the sum of degrees and that sum less the first degree. For $W_0,W_1$ these give first-column degrees $(2M+1,2M-1)$ and $(2M,2M-1)$. For the second column reverse the order of the two degrees in the first column of $K_iW_i$. For $K_0W_0$ the sum is $6M-1$, and its first letter is $B$ for $M>1$ and $A$ for $M=1$. Hence its swapped degree pair is $(6M-3,6M-1)$ except that $\deg b_0(S_0^{(2)})=4=6M-2$. For $K_1W_1$ the sum is $6M$ and the first degree is 2, giving $(6M-2,6M)$. If $\deg y\ge b$, the numerator and denominator of $S_0(y)$ have leading degrees $2M+1+\deg y$ and $2M-1+\deg y$, and their difference is 2. For $S_1(y)$ the numerator has degree $2M+\deg y$. The denominator has degree at most $\max(2M-1+\deg y,6M)$, yielding degree at least 1 even if cancellation occurs.

For $r=1$ encode a polynomial by the integer whose binary digits are its coefficients in ascending order. In this notation $A,B,C$ are $3,5,6$. The raw start has rational summand $t/(t^3+1)$, initial output $(4,3,3,5)$, and states $(11,2,2,11)$ and $(7,7,2,25)$. The complement starts at $t^2/(t^3+1)$, has initial output $(2,3,5)$ and states $(7,7,1,26)$ and $(4,13,1,19)$. The state words in input order $A,B,C$, with the next state written first, are
$$
\begin{array}{c|ccc}
\text{raw }0&(1,65)&(0,5335)&(1,53335)\\
\text{raw }1&(0,6)&(1,33335)&(0,3335)\\
\text{complement }0&(1,333)&(0,665)&(1,6533)\\
\text{complement }1&(0,35)&(1,5533)&(0,565).
\end{array}
$$
For either start use $(t^3+1,0;p,t^3+1)J(q(t^3))$ on the left with $q=4$ or $q=2$ and $p=t$ or $t^2$. With the initial word and state 0 the right side agrees entry by entry. For each transition the first column on the left is $q(t^3)$ times the state's first column plus its second, and the second is the first column. Applying the displayed quotient word to the next state gives those two columns. These operations use polynomial addition as exclusive or and ordinary multiplication over $\mathbb F_2$. The state degrees are $(3,1,1,3),(2,2,1,4)$ for the raw word and $(2,2,0,4),(2,3,0,4)$ for the complement, so all transformed tails have degree at least 1 for input degree at least 3.

For each convention let $\mathcal X_r$ consist of Laurent continued fractions with the prescribed first nonzero letter and all further letters in $\{A,B,C\}$. It is complete in the Laurent metric. In fact agreeing on $m$ letters gives denominator degree at least $m$, hence distance at most $2^{-2m}$ by the determinant estimate. Every convergent sequence of values from this set has a subsequence obtained by successively freezing each letter, since the alphabet is finite. The subsequence converges to the value of its frozen list. When applying the map $x\mapsto p_i/\Psi+x(t^b)$ to a member of $\mathcal X_r$, the initial matrix identity emits the prescribed first letter. Every transition emits a positive-degree word, and the positive degree of each state acting on a substituted remaining tail makes every emitted prefix an actual continued fraction prefix. Thus the image stays in $\mathcal X_r$. Substitution multiplies error orders by $b$, so iteration converges to its unique fixed point. The coefficient recurrence identifies that fixed point with the required digit series. Consequently the denominator gaps are in $\{1,2\}$ for both conventions.

The Toeplitz series reduces modulo 2 to its digit series. Take the convergent degrees $D$ of that series and write $D^+$ for the next degree. By Lemma 2.3, the exact Padé error order $M_D$ satisfies $2D\le M_D\le D+D^+-1$. The normalized precision of its raw lift is $p_D=M_D+1$, with $2D+1\le p_D\le D+D^+$. Its normalized log-height is at most $h_D=D+1$, since the density is $1/2$ and $3^{e_k}<2^{b^k}$. The sequence $p_D$ is strictly increasing, because $p_D\le D+D^+<2D^++1\le p_{D^+}$. Moreover $p_{D^+}-p_D\le5$ by $D^+-D\le2$ and the same bound for the following degree.

Fix a sufficiently large integer $J$ and start at the first convergent degree $D\ge J$, with initial slope $p_0=p_D$. End the block at the last degree with slope $p_f<bp_0$. Then $p_f\ge bp_0-5$. Repeat this block at successive scales $b^k$. Inside a block, the ratio in Lemma 2.2 is bounded in the limit by
$$
\frac{p_D+5}{p_D-h_D}\le \frac{2(p_D+5)}{p_D-1}
\le 2+\frac6J.
$$
At the wrap it is bounded in the limit by $2bp_0/(bp_0-6)$. Since $p_0\ge2J+1$ and $b\ge3$, this is at most $b(2J+4)/(bJ-2)$ for $J\ge2$. The additive error and log-height constants are uniform within the chosen finite block. For monotone gap bounds, one can use a common height majorant $\beta V_n+C_J$ with $\beta$ chosen arbitrarily close to the largest $h_D/p_D$. This largest ratio is at most $(J+1)/(2J+1)$, and the ratios of successive precisions tend uniformly to 1 as $J$ increases, even after wrapping. Thus Lemma 2.2 gives an effective all-rational measure with exponent $2+\varepsilon$ for every $\varepsilon>0$. This proves irrationality and the matching lower bound follows from the pigeonhole argument of Lemma 2.3.

## 3. Automatic words and cycle-prefix bounds

**Table 1.** Summary of main ordinary irrationality exponents and upper bounds.

| Family | Ordinary exponent or upper bound |
| --- | --- |
| TM and complement; subcritical equal-weight codings | 2 |
| Complemented period doubling; Raney family | 2 |
| Raw period doubling | at most 2.120086 |
| Both paperfolding conventions | at most 10/3 |
| Balanced primitive automatic words | every integer at least 2 |
| Rudin–Shapiro; binary Tribonacci | 32; 13 and 35.344 |
| Fibonacci words, every intercept | at most $2+\phi$ |


**Theorem 1 (Equal-weight codings).** For the four words in Lemma 2.3, every distinct subcritical equal-weight binary coding has exact exponent 2 with a computable all-rational measure of exponent $2+\varepsilon$ for each $\varepsilon>0$. Supercritical codings have upper exponent $2L/(2L-e\log_2 3)$, with a computable measure after adding any $\varepsilon>0$. In particular $\Phi(\mathrm{TM})$ and $\Phi(\overline{\mathrm{TM}})$ have exponent 2.

Every assertion follows by the equal-weight identity and Lemma 2.3. In the raw TM case, the product expression is $(9-P(4/3))/6$, and the complement is obtained by reflection about $3/2$. Reflection preserves heights up to a fixed factor. For the specific raw TM measures in Table 2 use the raw TM value itself.

The finite coefficient certificates use $D$ between $n=2^R$ and $2n$. For a pair $(A_D,B_D)$ write $a=\sum|[z^j]A_D|$, $b=\sum|[z^j]B_D|$. The logarithmic height and error envelopes are
$$
 \log_2 H(R)\le\beta S+c,\qquad v_2(\xi-R)=S+\delta.
$$
For the raw TM, coded TM with blocks $110,101$, raw sparse Fredholm and its sparse complement, respectively, the parameter rules are
$$
\begin{array}{c|c|c|c|c}
 &S/2^k&\beta&\delta&2^c\text{ bounds}\\\hline
 \mathrm{TM}&4D&1/2&0&15b+3a\\
 \text{coded TM}&6D&(\log_2 3)/3&1&63b+9a\\
 \text{sparse Fredholm}&2D+1&1/2&0&24b+2a\\
 \text{sparse complement}&2D+1&(\log_2 3)/2&0&16b+3a .
\end{array}
$$
The first two rows follow by multiplying by the finite sign product and clearing the fixed affine denominator. Each sign-product factor has absolute normalized homogeneous value at most one. The normalized affine numerator coefficients give the respective sums in the last column. For the third row use the iteration of $f_{1/3}$ with scale $s=2^k$ and evaluation at 2. The quantity $W(s)=3^k\sum_{j<k}3^{-j}2^{2^j-1}$ satisfies $W(2s)=3W(s)+3\cdot2^{s-1}$. The estimate $W(s)\le8\cdot2^{s/2}$ follows directly for $s=1,2,4$ and by substitution in the recursion for $s\ge4$. Also $3^k\le8\cdot2^{s/2}$. Clearing this factor and homogenizing at degree $Ds$ gives the third row. For the last row evaluate $f_3$ at $2/3$. The denominator of the new leading prefactor $3^k(2/3)^{s-1}$ divides $3^s/3^k$ and the Padé numerator degree is at most $D-1$, so the prefactor is homogenized with the numerator at degree $Ds-1$. The sum of the absolute real prefix terms $\sum_{j<k}3^j(2/3)^{2^j-1}$ is less than 16 by the consecutive-term ratio $3(2/3)^{2^j}$ after $j=3$. Clearing the remaining denominator and the constant term gives the last row. The odd denominators and first error coefficients are checked by polynomial multiplication using the coefficients defining the four series. In raw TM the first residual coefficient has valuation 1 and the affine map divides by 2, giving offset zero. In coded TM the affine map leaves offset 1. In both Fredholm cases the first Padé error coefficient is odd at degree $2D$, and the tail prefactor contributes the additional $s-1$ before the fixed shift in $\Phi$.

To apply the envelopes choose the first scale with $(1-\beta)S>\log_2 H+c+1$. For different rationals the determinant comparison gives precision below the chosen exact precision. For equality precision is the chosen exact precision. If this is the first rung, use its exact precision. Otherwise minimality and the maximum successive scale ratio $\sigma$ bound precision by $\sigma(\log_2 H+c+1)/(1-\beta)+\delta$. In particular one needs only $\mu\ge\sigma/(1-\beta)$ and $E\ge\max(S_1+\delta,\mu(c+1)+\delta)$. For raw TM and coded TM, omit the last degree $2n$ since it has the next initial scale. The ratio $\sigma$ is $(n+1)/n$. For Fredholm retain $2n$ and $\sigma=(2n+3)/(2n+1)$. The coefficient calculation gives $c=10,14,20$ for raw TM, $c=12$ for coded TM and $c=17,15$ for the Fredholm evaluations. These values and the resulting measures are recorded in Table 2. All bounds apply to reduced rationals of either sign, including even denominators by integrality.

**Corollary 1.1 (Exponential prefix height).** If a rational source $a/b$ agrees for $N$ parity steps with an itinerary having the all-rational measure $|\xi-a/b|_2\ge c_\varepsilon H(a/b)^{-(2+\varepsilon)}$, then
$$
H(a/b)\ge(c_\varepsilon 2^N)^{1/(2+\varepsilon)}=c'_\varepsilon2^{N/(2+\varepsilon)}.
$$
Given any $\delta>0$, choose $\varepsilon$ so $1/(2+\varepsilon)>1/2-\delta$. The explicit $R=5$ Thue–Morse certificate gives $H\ge 2^{-128\cdot1024/2113}2^{(1024/2113)N}>c\,2^{0.4846N}$. The archimedean terminal term alone has rate $1-\frac12\log_2 3<0.208$ per step.

**Corollary 1.2 (Cycle-minimum prefix ceiling).** For TM, its complement, raw complemented period doubling, every subcritical equal-weight coding of TM, period doubling, paperfolding or Fredholm, and every Raney word, a positive-integer cycle minimum matching $N$ itinerary bits satisfies
$$
N\le(28.6+\varepsilon)\log_2 k+O_\varepsilon(1),
$$
where $k$ is the number of odd states in the cycle. If the cycle has minimum $x_0$, period $P$, and odd states $x_i$, multiplying its branch ratios gives
$$
P\ln2-k\ln3=\sum_{i\ {\rm odd}}\ln\!\left(1+\frac1{3x_i}\right)<\frac{k}{3x_0}.
$$
The Rhin–Simons–de Weger lower bound is $P\ln2-k\ln3>\exp(-13.3(0.46057+\ln k))$, hence $x_0<C_1k^{14.3}$ with $C_1=\exp(13.3\cdot0.46057)/3$. The constant 13.3 applies to this two-logarithm form. The constants 8.616, 5.125 and 5.1163 are separate measures for $\ln3$. A matching prefix and the all-rational measure $|\xi-a/b|_2\ge2^{-E}H^{-\mu}$ imply $N\le E+\mu\log_2H$. Letting $\mu\downarrow2$ gives the coefficient 28.6. For raw TM, the $R=5$ bound $\log_2H\ge(1024/2113)(N-128)$ gives the explicit estimate $N\le29.51\log_2k+C_0$ for a computable constant $C_0$.

![Exact exponents and upper bounds for the raw words](supplement/figures/fig1_exact_mu2_and_raney_landscape.png)

**Theorem 2 (Raw words).** For a scale map $n\mapsto Mn$, write $\gamma=\lim_{n\to\infty}s_w(n)/n$ and $D_w(n)=s_w(n)-\gamma n$. We record the coefficient $\lambda_s$ of the previous prefix count in the exact recurrence $s_w(Mn)=M\gamma n+\lambda_sD_w(n)+r_w(n)$, with the bounded residue term $r_w$ specified by the digital recurrence below. The canonical cases below have $\lambda_s\in\{0,1,2\}$. Raw complemented period doubling and both Raney conventions have exponent 2, raw period doubling has upper exponent $6/(6-2\log_2 3)<2.120086$, and either convention of raw paperfolding admits upper exponent $10/3$.

Pairing the TM bits gives $s(2n)=n$, so the lower-scale sum disappears and the equal-weight code gives a monic product for its sign generating function. For period doubling and the Raney words, the raw prefix equation $s(bn)=en+s(n)$ from Lemma 2.1 has coefficient 1, and bounded differences at the $b$ residues give a logarithmic discrepancy. Paperfolding has $s(2n)=s(n)+\lfloor n/2\rfloor$, so the coefficient is again 1 with a bounded residue correction. Grouping pairs in that case produces the two-term substitution proved below. Rudin–Shapiro has bit $r_n$ equal to the parity of the number of adjacent pairs $11$ in the binary expansion of $n$. Writing $\sigma_n=(-1)^{r_n}$ gives
$$
(\sigma_{4n},\sigma_{4n+1},\sigma_{4n+2},\sigma_{4n+3})
=(\sigma_n,\sigma_n,(-1)^n\sigma_n,-(-1)^n\sigma_n).
$$
Thus $s_{\mathrm{RS}}(4n)=n+2s_{\mathrm{RS}}(n)$ and, at density $1/2$, $D_{\mathrm{RS}}(4n)=2D_{\mathrm{RS}}(n)$. Consequently the reciprocal weights obey $3^{-s(4n)}=3^{-n}(3^{-s(n)})^2$. This produces quadratic coefficient substitution in the prefix-sum grouping. It gives no assertion about possible unrelated linear functional equations.

In base four the period-doubling blocks have fixed parts $101$ and $010$ respectively. The former follows by separating even and odd indices twice and the latter by complementation. The corresponding densities are $2/3$ and $1/3$. The raw $F_w$ reduces to the digit series. The period-doubling continued fraction has every denominator index. For its complement the digit Laurent series is $g_{\rm pd}(t^2)$, since the even bits are zero and the odd bits are those of $\mathrm{pd}$. The raw series is exactly odd as a power series in $z$ and has the form $z h(z^2)$ with integral coefficients at 2. Apply the Fredholm-type unit-gap Hankel argument to $h$ with the period-doubling reduction, then substitute $z^2$ and multiply by $z$. This gives Padé orders $2D+1$ for even $D$ and odd leading coefficients. Apply Lemma 2.1 with increasing precision slopes and consecutive denominator gaps at most 2. The same block argument as in Lemma 2.3 gives $2/(2-\lambda)$ with $\lambda=1$ or $(2/3)\log_2 3$. Lemma 2.4 gives the result for the Raney words at density $1/2$. As $r$ increases these words agree with TM on their first $2^r$ bits. The isometry of $\Phi$ then gives the asserted convergence, and the complements converge to $\Phi(\overline{\mathrm{TM}})$.

For the explicit raw measures put $n=N/3$ with $N$ as in Lemma 2.1, and let $\|A\|_1$ denote the sum of the absolute coefficients of an integer polynomial. Concatenating four fixed heads and inserting the first three hole bits $010$ or $101$ gives $U'=U^4$ and
$$
\begin{array}{c|c|l}
\text{word}&V'&n'\\ \hline
\overline{\mathrm{PD}}&3V^4&
 n(3V^3+3V^2U+VU^2+U^3)+V^2U^2/2\\
\mathrm{PD}&9V^4&
 n(9V^3+3V^2U+3VU^2+U^3)+(3V^3U+VU^3)/2 .
\end{array}
$$
Indeed in a head of length $S$ each 1-bit at position $i$ contributes $2^i$ times 3 to the power of the number of subsequent 1-bits. In the concatenation, a whole head acquires the factor $U^jV^{3-j}$ in slot $j$, times 3 for each subsequent inserted 1-bit. An inserted 1-bit occupies position $(j+1)S-1$, which contributes $U^{j+1}/2$ with the analogous 3-factors. These terms give the two rows.

For the complemented word divide the recurrence by $U'$. With $x=V/U$ and $y=n/U$, it reads $x'=3x^4$ and $y'=y(1+x+3x^2+3x^3)+x^2/2$. At $k=1$, $y=1/8$. At $k=2$, $x=243/65536<1/256$ and $y=5953/32768$. For $x\le1/256$, one has $x'\le x/2$ and $y'+1/4\le(y+1/4)(1+2x)$ by direct expansion. The product of all factors starting there is at most $(1-4x)^{-1}$, since their increments sum to at most $4x$ and $\prod(1+z_j)\le(1-\sum z_j)^{-1}$ for nonnegative $z_j$ with sum less than 1. As $y+1/4\le(1-4x)/2$ at $k=2$, this gives $n\le U/4$. For raw PD use $x=U/V$ and $y=n/V$. Now $x'=x^4/9$ and
$$
y'=y(1+x/3+x^2/3+x^3/9)+x/6+x^3/18.
$$
At $k=3$, $x<1/4$ and $y<7$, as follows by starting the recurrence at $(U,V,n)=(16,9,7)$. For $x\le1/4$, $x'\le x/2$ and $y'+1\le(y+1)(1+x)$, so $y'+1$ and its later values are bounded by $(y+1)/(1-2x)\le16$. Also $U<2V$ at all positive scales, by this recurrence and the first two values.

For the raw base-three word the fixed bits are $01$. The same rule gives $V'=3V^3$, $U'=U^3$ and
$$
n'=(3V^2+3VU+U^2)n+VU^2/2 .
$$
In terms of $x=V/U$ and $y=n/U$ this gives $x'=3x^3$ and $y'+1/6\le(y+1/6)(1+6x)$ for $0\le x\le1$. At scale $k=3$, $x=1594323/134217728$ and $y=91025689/67108864$. Here $3x^2\le1/2$ and $(y+1/6)/(1-12x)<2$. The earlier ratios are $1/4$ and $211/256$. The same product bound gives $n\le2U$ for all these scales.

For a Padé pair $(A,B)$ of degrees at most $(D-1,D)$ put $A_h=V^{D-1}A(U/V)$ and $B_h=V^D B(U/V)$. The lift from Lemma 2.1 can be written
$$
R=\frac{-3nB_h+(U/2)(4n-V+U)A_h}{3(V-U)B_h}.
$$
In the complemented case one may cancel the outer 3 because $4n-V+U\equiv0\pmod3$. Indeed it starts at $21$ for $k=1$ and the recurrence gives $4n'-V'+U'\equiv U^3(4n-V+U)\pmod3$. Using $0<V<U$ and $n\le U/4$ after cancellation bounds the height by $(3\|B\|_1+\|A\|_1)U^{D+1}$. For raw PD, $|V-U|\le V$, $n\le16V$, and $U<2V$ give the bound $2^D(48\|B\|_1+67\|A\|_1)V^{D+1}$. At $k=0$ use the unlifted rational $-A(2)/(3B(2))$ with $S=1$. Its height obeys the same enclosure on scale $S=1$: the directly evaluated height is at most $3\cdot2^D\max(\|A\|_1,\|B\|_1)$, already below the certificate height constants. For base three one has $n\le2U$ and $V<U$, giving height at most $\max(3\|B\|_1,6\|B\|_1+5\|A\|_1)U^{D+1}$.

The Padé orders for these rows are obtained by solving the Hankel system and multiplying by the series as in Lemma 2.3. For complemented PD choose even $D=16,\ldots,64$, giving height and precision slopes $(D+1,2D+2)$. For raw PD choose $D=4,\ldots,16$, giving slopes $(17(D+1)/16,2D+1)$ since $(2/3)\log_2 3<17/16$. In both cases the offset is $-1$, the base is 4, and $k$ starts at zero. Appendix A gives the finite arithmetic for the bounds $c=92,68$, respectively. For base three use $D=10,11,12,14,15,16,18,20,21,22,23,25,26,27$ with $k$ starting at 2. The degree-11 pair has $v_2(B(0))=1$ and unit leading error at order 22. The other pairs have odd $B(0)$. Their first nonzero errors have valuations at most 4, so $S\ge9$ ensures dominance of the first term in the numerator and denominator. Lemma 2.1 then gives exact precision $(M_D+1)S-1+v_2([x^{M_D}](BF_w-A))-v_2(B(0))$. The offset lies between $-2$ and 3. The height constant is $c=45$.

In general, with precision $pS+\delta$ and height bound $2^{hS+c}$, choose the first rung such that $(p-h)S>\log_2 H+c+1+\eta$, where $\delta\ge-\eta$. A nonzero cross determinant is too small to reach the precision of this rung. When the target equals the rung its precision is exactly $pS+\delta$. If a predecessor exists, the first-rung test at the predecessor gives $p_{\rm next}S_{\rm next}\le\mu(\log_2 H+c+1+\eta)$ provided $\mu\ge p_{\rm next}S_{\rm next}/((p-h)S)$. At a wrap $S_{\rm next}=bS$ and otherwise $S_{\rm next}=S$. Thus one may take $E$ to be the greater of the first precision bound and $\lceil\mu(c+1+\eta)\rceil+\max(0,\delta)$. The maxima of the comparison ratios are $38/17$, $176/59$, and $29/12$. They follow by adjacent substitution of the slopes above and the Appendix A orders. With $\eta=1,1,2$, respectively, the resulting constants are $211,209,192$. In the last case the first precision bound is $21\cdot9+3=192$. This argument covers every reduced rational, with even denominators handled by integrality.


**Paperfolding Mahler identity.** The zero-initial convention is $\mathrm{pf}(n)=\lfloor ((n+1)/2^{v_2(n+1)})/2\rfloor\bmod2$ (A014707), and A014577 is its complement. From the definition $\mathrm{pf}(2j)=j\bmod2$ and $\mathrm{pf}(2j+1)=\mathrm{pf}(j)$, whence $s_{\mathrm{pf}}(2j)=\lfloor j/2\rfloor+s_{\mathrm{pf}}(j)$. For even $j$ the function $j-r_1(j)$ obeys this recurrence after substituting the definition of $r_1$ as a count of runs, and for odd $j$ the last digit either starts a new run or extends the last run. More explicitly, writing $S(j)=s_{\mathrm{pf}}(2j)$ gives $S(2m)=m+S(m)$ and $S(2m+1)=m+(m\bmod2)+S(m)$. The corresponding recurrences hold for $j-r_1(j)$ because $r_1(2m)=r_1(m)$ and $r_1(2m+1)=r_1(m)+1-(m\bmod2)$. Thus the even-index prefix sums are $j-r_1(j)$ and $j+r_1(j)$ for the two conventions.

Set $F_\lambda(u)=\sum_j\lambda^{r_1(j)}u^j$. The even coefficient at index $2m$ is $\lambda^{r_1(m)}$. At an odd index $2m+1$, if $m$ is even then appending a final 1 starts a new run and $r_1(2m+1)=r_1(m)+1$; if $m$ is odd it extends the last run and $r_1(2m+1)=r_1(m)$. Hence
$$
\sum_{m\ge0}\lambda^{r_1(2m+1)}u^{2m+1}
=uF_\lambda(u^2)+(\lambda-1)uF_\lambda(u^4).
$$
Adding the even part gives
$$
F_\lambda(u)=(1+u)F_\lambda(u^2)+(\lambda-1)uF_\lambda(u^4).
$$
With $H(w)=F_3(w/3)$ and $\bar H(w)=F_{1/3}(w/3)$, substitution yields
$$
H(w)=(1+w/3)H(w^2/3)+(2w/3)H(w^4/27),
$$
$$
\bar H(w)=(1+w/3)\bar H(w^2/3)-(2w/9)\bar H(w^4/27).
$$
For the value at $2$, write $G_w(2)$ as the sum over pairs. Their local multiplier is $1+2\cdot3^{-w_{2j}}$, which depends on $j\bmod2$. The even-index part of $F_\lambda(u)$ is $F_\lambda(u^2)$. Substituting in $4\Phi(w)=-1-G_w(2)$ yields
$$
4\Phi(\mathrm{pf})=-1-(5/3)H(4)-(4/3)H(16/3),\qquad
4\Phi(\overline{\mathrm{pf}})=-1-3\bar H(4)+(4/3)\bar H(16/3).
$$

For the complement put $s=2^k$, $t=4^s$, $v=3^s$. Write the terminal row as $(\alpha_k,\beta_k)/v$, initially $(9,-4)/3$. The recurrence acts by $\alpha_{k+1}=\alpha_k(t+v)+\beta_kv$, $\beta_{k+1}=-(2/3)\alpha_kt$. At $k=1$ the row is $(51,-24)$ before division by $v$, and $\alpha_2=1059$. For $k\ge2$, $27\mid v$, so $\alpha_k\equiv6\cdot4^{2^k-4}\pmod{27}$. The order of 4 modulo 9 is three, and $2^k$ alternates between 1 and 2 modulo 3. Consequently $\alpha_k\equiv6\pmod9$ and $\beta_k\equiv5,2\pmod9$ as $k$ is even or odd. In particular $v_3(\alpha_k+\beta_k)=0$.

For $a_k=\alpha_k/v$, $b_k=\beta_k/v$, the recurrence gives $a_{k+1}=a_k(t/v)+(a_k+b_k)$ and $b_{k+1}=-(2/3)a_k(t/v)$. The initial row has $-2/3<b_0/a_0<0$, and these formulas preserve the inequality and positivity of $a_k$. Iterating the strict lower bound $a_{k+1}>a_k t/v$ gives $a_k>(9/4)(4/3)^s$ for $k\ge1$. For the upper bound, iterating $a_{k+1}\le a_k(1+t/v)$ and the finite identity $\prod_{j<k}(1+x^{2^j})=(1-x^{2^k})/(1-x)$ at $x=3/4$ gives $\alpha_k<9t$ and $|\beta_k|<6t$ for $k\ge1$.

For the quadratic lift at $x=t/v$, the two truncations with denominator $Q=1-x^2$ have numerators $1+x/3-2x^2/3$ and $1-2x^2/3$. For $x\ge256/81$ their quotient combination is bounded below by $a_k(2x^2-3x-3)/(9(x^2-1))$, using $b_k/a_k>-2/3$ and positivity of the second quotient. Thus the absolute value of the lift exceeds $x/8$ by $x^2-x-4>0$. The quadratic numerator over the integer denominator $12v(v^2-t^2)$ is
$$
-3v(v^2-t^2)-\alpha_k(3v^2+tv-2t^2)-\beta_k(3v^2-2t^2).
$$
For $k\ge2$ this is a 3-unit since it is $2t^2(\alpha_k+\beta_k)$ modulo 3. Its reduced denominator therefore has valuation $s+1$. At $k=1$ the reduced fraction is $-43/175$, whose denominator is a 3-unit.

The exact zero gaps follow by binary prefixes. Put $s=2^m$, $m\ge1$. For $3s/2\le j<2s$ the binary expansions of $j$ and $j-s$ differ by extending the initial run of ones by one digit. For $2s\le j<5s/2$ the change extends the initial run of zeros after the first one by one digit. Thus $r_1(j)=r_1(j-s)$ throughout this interval. At $j=3s/2-1$ the run counts differ by one, as they also do at $j=5s/2$. This proves the exact zero gap for $\lambda=3$ and $\lambda=1/3$ with endpoint ratio $5/3$.

**The paperfolding ladders.** For the positive convention write the terminal row as $(\alpha,\beta)/3^s$, starting from $(5,4)/3$. Multiplication by $\left(\begin{smallmatrix}t+v&2t\\v&0\end{smallmatrix}\right)$ on the right gives the next row and changes the denominator from $v$ to $v^2$. The first component remains a 3-unit at all levels, while $\alpha'+\beta'=3\alpha t+v(\alpha+\beta)$ has valuation 1 for $k\ge1$ (check $k=1$ with $t=4,v=3$, then use $9\mid v$). Relative to denominator $v$, the starting row $(5,4)/3$ is $(3,0)$ modulo 4, and this holds at every later stage because $t\equiv0\pmod4$ and the row matrix divided by $v$ acts on $(3,0)$ as the identity modulo 4. The complemented row has the same property. Equivalently, the positive row divided by $3^{s-1}$ is $(1,0)$ modulo 4.

At each scale evaluate $x=t/v$, where $x=w_k/3$ for the terminal Mahler variable $w_k$. If $(Q,A,B)$ are the integer coefficient vectors in Appendix A, take the lift
$$
R=-\frac{vQ_h+\alpha A_h+\beta B_h}{4vQ_h}.
$$
All three homogenizations use the maximum degree $d$ in the triple. For either convention the first error is the earlier one in the first component or its order ties the second. The second term has an extra valuation at least 2 from the row, so it cannot cancel the first. In detail, for leading orders $m,n$ and valuations $v_m,v_n$, the required inequality is $v_m<2s(n-m)+v_n+2$. The odd powers of 3 in the scaled triples do not affect this test. The first residual dominates later terms once their valuation exceeds it. Appendix A gives the two leads and the order pairs. The terms at the next two orders may be checked by the coefficient convolution; at later orders the gain is at least $6s$, exceeding every lead valuation. The constant term of $Q$ dominates all its other terms at $x=t/v$. Division by 4 then gives the precision slopes and offsets
$$
\begin{array}{c|rrrrr}
d&2&16&20&22&17\text{ (auxiliary)}\\ \hline
v_2(\Phi-R)&10s-1&52s&62s+1&68s-2&54s+1 .
\end{array}
$$
The positive degree-17 auxiliary uses the displayed precision for $s\ge2$. The auxiliary comparison uses $s\ge2$.

For the positive convention $\beta/\alpha\le 2$ by induction. Thus $\alpha$ increases at each step by at most $t(1+3v/t)$, with $\prod_{j\ge0}(1+3(3/4)^{2^j})< 4^4\cdot 2$: the first four factors are below 4 and the sum of the remaining increments is below $6(3/4)^{16}<1/2$. Consequently $\alpha+\beta\le 5\cdot 3\cdot4^4\cdot 2\, t$. Using the coefficient sums gives the bound $H(R)\le 2^{2(d+1)s+c}$ with $c=21$. For the complement, use $\alpha<9t$, $|\beta|<6t$ proved above. For $k\ge1$, a homogeneous polynomial satisfies $|A_h|\le t^d\sum_j|A_j|(9/16)^{d-j}$. Apply this to each triple and sum with weights $1,9,6$ in the numerator and weight 4 in the denominator to get the same height bound with $c=13$.

In the positive ladders of degree 2, 20 and 22, the top numerator coefficients in the two terminal components coincide and are 3-units. Their combined term has valuation 1 by the row-sum calculation. All lower-degree terms are multiples of $v$ and hence have higher valuation when $k\ge1$. Thus the reduced denominator has valuation $s-1$, since the top denominator coefficient is a 3-unit. In the positive auxiliary with maximum degree 17 the top term of the first numerator has valuation 1, since its coefficient is 12 and $\alpha$ is a 3-unit. The denominator has valuation $2s+1$ from the homogenization, the extra $v$, and the top coefficient of $Q$. Hence the reduced denominator has valuation $2s$ for $k\ge1$. In the complement, at degrees 20 and 22 the two top numerator coefficients again coincide and have valuation strictly less than or equal to that of the top denominator coefficient. The common coefficient and the 3-unit row sum dominate the lower terms for $s\ge4$. At degree 17 the first numerator has a 3-unit top coefficient, so the numerator has valuation 1, while the denominator has at least valuation $2s$. In every such comparison the complementary reduced denominators retain at least $3^s$ for $k\ge2$. The degree-two valuation was proved directly above.

Start the positive ladder at $k=2$ and the complement at $k=3$. Its successive rungs at normalization $s=2^k$ use $(D,k')=(2,k),(16,k-2),(20,k-2),(22,k-2),(2,k+1)$. The pairs of height and precision slopes are $(6,10),(17/2,13),(21/2,31/2),(23/2,17),(12,20)$. Their gap slopes strictly increase. With the test $(p-h)s>\log_2 H+c+3$ the selected exact precision exceeds the determinant bound for a distinct rational. The ordinary seams $1+h_{\rm next}/(p-h)$ are $25/8,10/3,33/10,35/11$. For the positive ladder, $c=21$ and the initial precision is 39, so the distinct-rung test requires $E\ge\max(39,\lceil(10/3)(21+3)\rceil)=80$. Equality on the degree-two rung requires $E\ge\lceil(10/3)\cdot27-1\rceil=89$, while the other equality rungs require at most 78. Hence $E=89$. For the complement, $c=13$ and the start at $k=3$ has precision 79. The distinct-rung additive bound is at most $\lceil(10/3)(13+3)+14\rceil=68$. The equality bounds below require at most 63 bits. Hence $E_{\rm bar}=79$.

For equality on a main rung compare to an auxiliary of lower precision. At degree 16 compare to the quadratic at scale $4s$, with determinant valuation $40s-1$ and other height at most $2^{24s+c}$. This gives $\log_2 H(R)\ge16s-c-2$. At degree 20 compare to the degree 17 auxiliary, whose valuation is $54s+1$ and whose height is at most $2^{36s+c}$. At degree 22 compare to degree 20, of precision $62s+1$ and height at most $2^{42s+c}$. Both pairs of denominators have a common factor $3^{s-1}$ in the positive case or $3^s$ in the complement. Removing that factor from the cross determinant keeps its 2-adic precision and reduces its archimedean bound by at least $2^{s-1}$ or $2^s$. Therefore the lower logarithmic height slopes are 19 and 21, with intercepts $-(c+2)$ or $-c$ respectively.

For the main degree-two rung at scale $s$ compare to the preceding quadratic at scale $r=s/2$. The latter denominator is at most $12\cdot2^{4r}$ after removing its factor $3^{r-1}$. Both denominators support this stripping in the stated starting ranges, since the complement valuation at $k=1$ is exceptional. The current absolute value grows at least $(4/3)^s/8$ for the complement and $(4/3)^s/4$ for the positive convention. The latter follows from $\alpha\ge 5\cdot4^{s-1}$ and the two positive terminal numerators evaluated at $x>1$. Writing the cross determinant as the current numerator times the preceding denominator minus the preceding numerator times the current denominator, divide its upper bound by the absolute value of the current numerator. The preceding numerator contribution to this bound is at most $2^{6r+c}\cdot 8 (3/4)^{2r}/3^{r-1}=24\cdot 2^c\, 12^r$. The determinant retains precision $5s-1$, yielding $\log_2 H(R)\ge 3s-c-6$. In the complement at the finite scale $s=2$ the degree $16,20,22$ comparison can instead be checked from the exact homogeneous fractions at $t=16,v=9$, giving $v_2(\Phi-R)\le79+(10/3)\log_2 H(R)$. The other equality estimates use lower height slopes $3,16,19,21$ and yield additive constants bounded by 89 and 79, respectively. This proves the all-rational measures.

The simultaneous Type-II count has approximately $3D$ coefficients across one denominator and two numerators of degree at most $D$. Asking for both residuals to start at degree $\gamma D$ imposes about $2\gamma D$ conditions, giving the generic threshold $\gamma=3/2$. At an ideal dense ladder with precision $2\gamma Ds$ and height $2Ds$, the cross-determinant ratio is $\gamma/(\gamma-1)=3$. This is a dimension benchmark, conditional on suitable lift and spacing estimates. A dimension count alone neither proves that such an ideal ladder exists nor gives an unconditional upper exponent 3.

## 4. Explicit spectra and transcendence

**Theorem 3 (Explicit spectra).** Write $\rho$ for the positive root of $x^3-x-1$ and $\phi=(1+\sqrt5)/2$. The constructions realize $\{2\}\cup[1+\rho,\infty]$ for explicit sparse words and $\{2\}\cup[\phi^2,\infty]$ at every rational density $0<\gamma<\log_3 2$ by equal-weight coding. Balanced primitive automatic words realize every integer at least 2. For complemented lacunary words the lower endpoint is $\mu_*=(2+\ell+\sqrt{\ell^2+4\ell})/2$, where $\ell=\log_2 3$. At integral growth bases $q=2,3,4,5$ the bounds are $[2,2/(2-\ell)]$, $[2,1+3\ell/(3-\ell)]$, $[4/\ell,1+4\ell/(4-\ell)]$, and $[5/\ell,1+5\ell/(5-\ell)]$.

Let $n_k=\lfloor \alpha^k\rfloor$ for $\alpha>2$. For the sparse word with ones at those indices, direct substitution in $\Phi$ gives $S_k=-\sum_{j=0}^k2^{n_j}/3^{j+1}$ as the $k$th truncation. The denominator is exactly $3^{k+1}$ because the last term alone has this denominator valuation. The numerator is a same-sign sum and the error precision is $n_{k+1}$, giving $\log_2 H(S_k)=n_k+O(k)$ and limiting self-rung ratio $\alpha$. Insert
$$
G_k=S_{k-1}+\frac{2^{n_k}}{3^k(2^{n_{k+1}-n_k}-3)}.
$$
Modulo the odd factor $2^{n_{k+1}-n_k}-3$ the numerator before reducing is $2^{n_k}$, coprime to that factor. The correction is a geometric series whose first two terms equal the new terms of the sparse sum. Its third term has valuation $2n_{k+1}-n_k<n_{k+2}$ for large $k$, so this is the exact error precision. Put $d=n_{k+1}-n_k$. Before reducing, the main part of the numerator has magnitude between $2^{n_{k-1}}(2^d-3)$ and $3^k2^{n_{k-1}}(2^d-3)$, whereas its correction is $2^{n_k}$. The main part dominates since $n_{k-1}+d-n_k\sim(\alpha-2+1/\alpha)n_k>0$. Reduction cancels at most $3^k$. Thus $\log_2 H(G_k)=n_{k-1}+d+O(k)$.

For successive approximants on scale $n_k$, the height and precision of $S_k,G_k,S_{k+1}$ have slopes
$$
(1,\alpha),\quad(\alpha-1+1/\alpha,2\alpha-1),\quad(\alpha,\alpha^2).
$$
Their gaps strictly increase, since the consecutive gap differences are $1-1/\alpha$ and $\alpha(\alpha-2)+1/\alpha$. Off the rungs the determinant bound in Lemma 2.2 yields the limit $1+h_{\rm next}/(p-h)$ for consecutive height and precision slopes $(h,p),(h_{\rm next},p_{\rm next})$. The two resulting bounds are $2+1/(\alpha(\alpha-1))$ and $1+\alpha^2/(\alpha^2-1)$. The first exceeds the second by $1/(\alpha(\alpha^2-1))$. The $G_k$ self-rung ratio is below $\alpha$ because $\alpha(\alpha-1+1/\alpha)-(2\alpha-1)=(\alpha-1)(\alpha-2)>0$. Therefore
$$
\alpha\le\mu_2\le\max\left(\alpha,2+\frac1{\alpha(\alpha-1)}\right).
$$
Equality with $\alpha$ holds from the positive root of $\alpha(\alpha-1)(\alpha-2)=1$, namely $1+\rho$, and gives $7/3$ and $5/2$. The same proof for factorial positions gives infinite exponent from the partial sums alone. Exponent 2 is supplied by Theorem 1. For integer $\alpha=q\ge3$, even the unaugmented ladder has off-rung exponent $1+q/(q-1)<q$. At $q=2$ the sparse series is $(2/3)f_{1/3}(2)$ up to a minus sign, so Lemma 2.3 applies.

At a prescribed rational subcritical density $e/L$, choose two distinct blocks of that weight and use the sparse digit word on their labels. Its value is a rational affine transform of $\sum_k z^{n_k}$, $z=2^L/3^e$. The partial-sum denominator $3^{e n_k}$ is reduced, since the last monomial is a 3-unit after multiplying by this denominator. The height is comparable to $2^{Ln_k}$, by a geometric bound on the same-sign terms for $z>1$. Precision is $Ln_{k+1}$. The two slopes for the bare ladder give off-rung bound $1+\alpha/(\alpha-1)\le\alpha$ precisely for $\alpha\ge\phi^2$. The height ratio gives the reverse bound. Factorial positions and subcritical coded TM supply $\infty$ and 2. Prefix discrepancy is bounded by $L$ because whole blocks have weight $e$.

For the complement, start from the word of all ones, of value $-1$. In the summation-by-parts formula the reciprocal powers of 3 in $G$ gain a factor 3 at each omitted position. A jump at position $n_j$ changes the suffix sum by $2\cdot3^j(2/3)^{n_j+1}/(1-2/3)$, numbering from $j=0$. Thus the value is $-1-\sum_{j\ge0}3^j(2/3)^{n_j}$. For $q^j$ positions the initial term makes the constant $-5/3$. Eventually the reduced denominator of the partial sum is exactly $3^{n_k-k}$ since the largest exponent occurs only at the last index. The sum converges archimedeanly since the positions grow geometrically. Its height has logarithm $(\log_2 3)n_k+O(k)$ and its precision is $n_{k+1}$. With $\ell=\log_2 3$ and $\alpha>\ell$ the ordinary off-rung and self-rung bounds are $1+\alpha\ell/(\alpha-\ell)$ and $\alpha/\ell$. Hence the exponent equals $\alpha/\ell$ for $\alpha/\ell\ge (2+\ell+\sqrt{\ell^2+4\ell})/2$, and in particular for $q\ge6$. The exact exponents for these integers are transcendental: if $\ell$ were algebraic, the Gelfond–Schneider theorem applied to $2^\ell=3$ would make it rational, and rationality would contradict unique factorization. For $q=3,4,5$ the upper bound is $1+q\ell/(q-\ell)$ and the lower bound is $\max(2,q/\ell)$. For $q=2$ use the affine multiple of $f_3(2/3)$ after omitting the constant and applying Lemma 2.3, yielding $2\le\mu_2\le2/(2-\ell)$.

For any balanced length-$q$ block $U$ starting in 0, the substitution $0\mapsto U,\ 1\mapsto\bar U$ is primitive since both images contain both letters. Its fixed point $w_U$ satisfies $(-1)^{(w_U)_{qn+j}}=(-1)^{(w_U)_n+U_j}$, which shows both automaticity by reading the base-$q$ digits and the product $P_U(z)=\prod_{i\ge0}Q_U(z^{q^i})$, where $Q_U(z)=\sum_{j<q}(-1)^{U_j}z^j$. The equal-weight identity gives
$$
\Phi(w_U)=\frac{c_0+c_1}{2(1-Z)}+\frac{c_0-c_1}2 P_U(Z),\qquad Z=(4/3)^{q/2}.
$$
Here $c_0,c_1$ are the respective block values and differ by the first-difference valuation. For $U=0^m1^m$ and $q=2m$,
$Q_U(z)=(1+\cdots+z^{m-1})(1-z^m)$. Thus $(1+z^m)P_U(z)=(1+\cdots+z^{m-1})(1-z^q)P_U(z^q)$, whose first residual term after removing the short numerator is $-2z^{mq}$ when $m\ge2$. For the lift of this fraction at $X=z^{q^k}$, the denominator $u^m+v^m$, $X=u/v$, is coprime to $u,v$. Any prime dividing it gives $X^m=-1$ and is odd. A root of the short numerator or an earlier factor $Q_U(z^{q^j})$ would give $X^m=1$. Thus no factor cancels. If $z=U_0/V_0$ has positive relatively prime numerator and denominator, the homogeneous denominator has logarithmic height $m\log_2\max(U_0,V_0)q^k+O(1)$. The numerator has the same upper bound from the product of normalized coefficient ratios, bounded by a convergent product since $z\ne1$. The precision is $mq\log_2 U_0\,q^k+1$ at the coded evaluations $U_0=2^L,V_0=3^e$. With $\lambda=\log_2\max(U_0,V_0)/L$, the self-rung ratio is $q/\lambda$, and the non-rung bound is $1+q\lambda/(q-\lambda)$ after measuring slopes on the scale $mLq^k$. The latter is smaller than $q/\lambda$ for $q\ge6$ and $1\le\lambda\le\log_2 3$ by the same quadratic inequality as for the sparse complements. It is also smaller for $q=4$ when $\lambda=(2/3)\log_2 3$. Subcritical codings and the raw balanced word give exact $q$ by taking $\lambda=1$. At $m=1$ the raw word is TM. For $m\ge2$ raw exponent $2m>2$ implies transcendence by the $2$-adic Roth theorem. Supercritical codings yield exact exponents $2mL/(e\log_2 3)$ in the stated ranges, all transcendental by the preceding argument for $\ell$. Their union is dense on the ray starting at $6/\ell$, since for each $m\ge3$ positive rational $e/L$ is dense in $(1/\ell,1)$, and consecutive intervals $(2m/\ell,2m)$ overlap. Distinct equal-weight blocks exist for every density in this open interval.

**Balanced odd integers.** For $r$ odd, put $q=4r$ and $U_r=(0011\,1100)^{(r-1)/2}0011$. Let $Y=16/9$, $Z=Y^r$, and $P(z)=\prod_{j\ge0}Q(z^{q^j})$ with $Q=\sum_{i<q}(-1)^{(U_r)_i}z^i$. Each block of four bits is $0011$ or $1100$, with local values $-20/9$ and $-5/9$. Within the length-$q$ block these alternate. The difference of their two ordered length-$q$ contributions is therefore $-5/3$ times $\sum_{i<r}(-Y)^i$. The sum of the two ordered contributions is $(-25/9)\sum_{i<r}Y^i$. Applying the equal-weight coding identity yields $2\Phi(w_{U_r})=25/7-(5/3)(1+Y^r)P(Y^r)/(1+Y)$.

The sign polynomial satisfies $(1+z^4)Q(z)=(1+z-z^2-z^3)(1+z^q)$. With $x=z^q$ the identity implies $(1+z^4)P(z)=(1+z-z^2-z^3)(1+x)P(x)$. The latter factor $(1+x)P(x)$ starts $1+2x-2x^3+O(x^4)$, since below degree four it equals $(1+x)Q(x)$. The basic rung thus has tail order $q$ and denominator $1+z^4$. At $X=Z^{q^k}$ its homogeneous denominator is $u^4+v^4$ for $X=u/v$. For an odd prime dividing this denominator, the reduction of $X$ has order eight. The factor $1+X-X^2-X^3=(1+X)^2(1-X)$ cannot vanish there. Every earlier $Q(Z^{q^j})$ is nonzero there as well. Indeed any root of its homogeneous numerator must satisfy $Z^{2q^j}=1$ or $Z^{q^{j+1}}=-1$ modulo the prime, either of which forces $X^2=1$. This proves coprimality of the core factor for every level, since $u,v$ are powers of 2 and 3 and the denominator is prime to both.

For a terminal fraction $A/B$ put $h=\max(1+\deg A,\deg B)$. The log-height of a lift is at most $h\log_2(Z_{\rm num})q^k+O(1)$, where $Z_{\rm num}$ is the reduced numerator of $Z$. In fact the earlier homogeneous factors have total degree $q^k-1$ and absolute values after normalization bounded by a product of $1+O(Z^{-q^j})$. The precision is $p\log_2(Z_{\rm num})q^k+O(1)$, where $p$ is the first error order. All terminal denominators have constant coefficient 1, and the preceding product consists of units at 2, so the first residual term dominates once $q^kv_2(Z)$ exceeds its valuation. The preceding coprimality supplies the matching lower logarithmic height on the basic rung, where $(h,p)=(4,4r)$.

For a rational of height $H$, choose the first rung whose precision minus its height bound exceeds $\log_2 H+1$. If this rational differs from the selected rung, the determinant bound in Lemma 2.2 gives precision at most $\log_2 H+H_n+1$. The failed selection test at the preceding rung bounds this by $(1+h_{\rm next}/(p-h))\log_2 H+O(1)$ for adjacent slopes $(h,p),(h_{\rm next},p_{\rm next})$ in common units. If the rational equals the selected rung, its precision instead is $p_{\rm next}/(p-h)$ times $\log_2 H$ up to the same additive estimate. For a basic rung we can use its own height lower bound and precision to get $r\log_2H+O(1)$. At a wrap multiply both slopes of the first rung in the new level by $q$ to express them in the old units.

For $r\ge7$ the basic ladder alone has ratio $1+16r/(4r-4)=5+4/(r-1)<r$ on distinct rungs. At $r=5$ the intermediate fraction in Appendix A has slopes $(24,60)$. The ordered triple $(4,20),(24,60),(80,400)$ gives the distinct-rung ratios $5/2,29/9$, and the intermediate equality ratio $15/4$. At $r=3$ the complete list in common units is $(4,12),(10,24),(16,36),(28,60),(48,144)$. The distinct-rung ratios are $9/4,15/7,12/5,5/2$ and the intermediate equality ratios are $3,18/7,3$. The precision-minus-height slopes strictly increase in each list. To compute the intermediate error orders, only $Q(z)Q(z^q)$ is needed, since the next factor contributes first at $q^2>60$. Multiplying each listed $B$ into this product and subtracting $A$ gives first nonzero terms $-2z^{24},-2z^{36},-2z^{60}$ for $r=3$ and $-2z^{60}$ for $r=5$. Thus the upper bound is $r$ in each case and the basic rungs give the reverse bound.

![Lacunary and balanced spectra](supplement/figures/fig2_collatz_irrationality_spectra.png)

**Theorem 4 (Multiplicative separation and transcendence).** For distinct subcritical equal-weight codings of TM and period doubling the multiplicative exponent lies in $[6L/(2L+e\log_2 3),4]$. Raw complemented period doubling has multiplicative exponent at least $18/(6+\log_2 3)$. The complemented Raney words with $r\ge2$ have multiplicative exponent at least $16/(6+\log_2 3)$. Each ordinary exponent is 2. The raw TM and complemented TM lower bound is $12/(4+\log_2 3)$. All three displayed lower bounds strictly exceed 2.

The all-rational ordinary measures imply the upper bound 4. Indeed $ab\ne0$ gives $|ab|\ge H(a/b)$, and an even reduced denominator gives $|b\xi-a|_2=1$ so cannot contribute. A multiplicative exponent above 4 would therefore yield an ordinary exponent above 2; in particular, no sequence of rational approximants (including off-diagonal Padé lifts) can exceed 4 in the subcritical range. For a direct comparison, Bugeaud obtained 3 for the multiplicative exponent of the integer-argument $p$-adic Thue–Morse value. The exact multiplicative exponent at the Collatz value and the integer approximation exponent $w_1(\xi)=\sup\{v:|b\xi-a|_2<|a|^{-v}\text{ infinitely often with }b=1\}$ remain outside these estimates.

For TM use $(1+x)P(x)=1-2x^2+2x^6+O(x^8)$, by multiplying the coefficients through degree 7 from the binary digit sum. Lift $(1-2x^2)/(1+x)$ with $x=z^s$ and $s=2^k$. In the coded value, clearing denominators leaves a factor of $3^{2es}$ and the factor $U+V$ where $U=2^{Ls},V=3^{es}$. To see the denominator valuation, the homogeneous sign product has degree $s-1$ and leading coefficient $\pm1$. The terminal numerator has degree 2 with leading coefficient $-2$, while its denominator has degree 1. Their rational product thus has exact pole order $2s-1$ at 3 when $z=2^L/3^e$. The affine block coefficient is fixed and changes this valuation by a bounded amount. The affine geometric term adds only a fixed 3-adic valuation. Therefore the reduced denominator has $v_3(b)=2es+O(1)$, and its prime-to-3 part divides a fixed multiple of $U+V$. The precision is $6Ls+O(1)$. The unreduced numerator is $O(\max(U,V)^3)$ and the denominator is $O(V^2\max(U,V))$. These follow by homogenizing the sign product at degree $s-1$, multiplying by the quadratic and linear terminal terms, and clearing fixed block coefficients. Subcritically, the product height exponent in base 2 is at most $(4L+2e\log_2 3)s+O(1)$. Dividing twice the precision by this yields $6L/(2L+e\log_2 3)$.

For period doubling $(1-x^2)f(x)=1+x^3-x^5+O(x^{11})$, with coefficient 1 at degree 11, by $f(z)=(1-z)^{-1}-zf(z^2)$ or direct substitution for indices through 11. Lift this fraction using Lemma 2.3. Since $1-z^s$ divides $1-z^{2s}$ the lifted numerator is $(1+z^s)U_k(z)+(-1)^kz^{s-1}(1+z^{3s}-z^{5s})$. Its degree is $6s-1$ with unit leading coefficient and denominator degree $2s$. After homogenizing, its 3-adic pole order is $4es+O(1)$, its prime-to-3 denominator divides a fixed multiple of $U^2-V^2$, and its height is $O(\max(U,V)^6)$. Its precision is $12Ls+O(1)$ and its denominator has size $O(V^4\max(U,V)^2)$. The two bounds give the same multiplicative ratio.

For the raw Toeplitz words let $U,V$ be as in Lemma 2.1 and write $n=VP_k(2)/3=N/3$, where $N$ is the integer head of that lemma. This is an integer since every position contributing to the prefix precedes the completion of its weight. Set $L_0=4n-V+U$. Replacing $F_w(U/V)$ by a fixed polynomial $P$ in that lemma gives exactly
$$
R=-\frac n{V-U}+\frac{U L_0}{6 V (V-U)}P(U/V).
$$
For raw complemented period doubling take $P(x)=x$, of first omitted exponent 5, hence precision $6S-1$. Since $N=O(U)$, the numerator is $O(U^3)$ and the denominator is $O(UV^2)$ before reduction. With $e_k=(S-1)/3$ this gives the asserted ratio $18/(6+\log_2 3)$. For the complemented Raney words with $r\ge2$ take $P(x)=1$, because the first four bits are $1001$. Precision is $4S-1$, numerator $O(U^2)$, denominator $O(UV)$, and $e_k=(S-1)/2$, giving $16/(6+\log_2 3)$. The three numerical intervals are $(2.148626,2.148627)$, $(2.373116,2.373117)$, and $(2.109436,2.109437)$, by bounding $\log_2 3$ between $1.584962500721$ and $1.584962500722$.

For transcendence apply the projective form of Ridout's theorem at $S=\{\infty,2,3\}$ with targets $\infty,\xi,\infty$, respectively. For a reduced rational $a/b$ with $b$ odd, the product in Ridout's inequality, multiplied by the projective height $H(a/b)^2$, is, up to a fixed factor depending on $\xi$,
$$
\mathcal R(a/b)=\frac{H(a/b)b}{2^{v_2(\xi-a/b)}3^{v_3(b)}}.
$$
Indeed the real projective distance to infinity is $b/H$, the 3-adic projective distance to infinity is $3^{-v_3(b)}$, and the 2-adic distance to $\xi$ is $2^{-v_2(\xi-a/b)}$. If $\log_2\mathcal R(a/b)\le-\delta s+O(1)$ for some $\delta>0$ along infinitely many distinct lifts, Ridout excludes algebraic irrationality. The all-rational effective ordinary measures already proved exclude rationality.

For equal-weight codings let $\ell=\log_2 3$ and $M=\max(L,e\ell)$. Homogenizing the finite product and the terminal Padé fraction gives the following upper slopes for $\log_2\mathcal R$ per lift scale:
$$
\begin{array}{c|c|c}
\text{coding}&\text{height slope}&\log_2\mathcal R\text{ slope}\\ \hline
\mathrm{TM}&3M&4M-6L\\
\mathrm{PD}&6M&8M-12L\\
\mathrm{Fredholm}&M&M-2L.
\end{array}
$$
For TM the denominator's 3-valuation has slope $2e$, its precision has slope $6L$, and the part left after removing powers of 3 has log-height slope at most $2M$. For PD these corresponding slopes are $4e$, $12L$, and at most $2M$. For Fredholm they are $e$, $2L$, and at most $0$ beyond the terminal height slope $M$. These follow by homogenizing the products of total degree $s-1$, where $s=2^k$, and retaining the leading terminal coefficient, which is a 3-unit. Thus the table's last column is strictly negative for Fredholm at every $e\le L$, and for TM and PD whenever $e/L<(3/2)\log_3 2$. This includes subcritical codings and the stated supercritical portion.

For raw period doubling use the rational terminal approximation $P(x)=A(x)/B(x)$, with
$$
 B(x)=x^2-3,\qquad A(x)=-3-x^3/3+2x^4/9+x^5/9.
$$
Writing $f_j=\mathrm{pd}(j)3^{-s(j)}$, the coefficient of $B F_w$ at $j$ is $f_{j-2}-3f_j$, where negative-index coefficients are zero. Through order 5 these coefficients give $A$. They vanish at orders 6 through 10 and equal $-1/729$ at order 11. Thus $P$ has exact error order 11 with unit leading coefficient at 2. Lemma 2.1 gives lift precision $12S-1$. Write $x=U/V$. The terminal denominator before reduction is $9V^3(U^2-3V^2)$, with numerator homogeneous of degree 5. The whole lift has common denominator $54V^4(V-U)(U^2-3V^2)$. Here $U=O(V)$ and $n=O(V)$, so the numerator and denominator are $O(V^7)$. The part of the denominator coprime to 3 is $O(V^3)$ because $V$ is a 3-power. Since $e_k=2(S-1)/3$, the Ridout product has logarithmic upper slope $(20/3)\log_2 3-12<0$.

For the subcritical single-hole words the polynomial lifts give height $O(U^{d+2})$ when the terminal polynomial has degree $d$. Every terminal coefficient has denominator a fixed power of 3, so the denominator of the lift is a divisor of a fixed integer times $V^{d+1}(V-U)$. The fixed integer is independent of $S$. Its part coprime to 3 is $O(U)$, regardless of reduction. If the first omitted degree is $p-1$, Lemma 2.1 gives precision $pS-1$ and hence logarithmic upper slope $d+3-p$ for the Ridout product. For complemented period doubling $P(x)=x$ has $d=1,p=6$, giving slope at most $-2$. The prefix $1001$ of the complemented Raney words with $r\ge2$ calls for $P(x)=1$ and $p=4$. For their uncomplemented counterparts, the first retained nonzero degrees are $(1,2)$ for $r=2$ with $p=7$, and $(1,2,4)$ for $r\ge3$ with $p=8$. For base three without complementation the retained degree is 1 with $p=5$. All give strictly negative slopes.

For the complemented base-three word the initial seven bits are $1011001$. Keeping only degree 0 would give $p=3$ and no strict saving. Instead take $P(x)=1+x^2/3+x^3/9$. The first omitted nonzero coefficient is at degree 6, so $p=7$ and the saving is $7-3-3=1$. In all these cases strict decay follows directly from the displayed bounds. If the exact 3-valuation is wanted, write $j_0,j_1,j_2$ for the offsets of the final three 1-bits measured backwards from position $S$. From $n=\sum_i 3^i2^{S+j_i}$ one obtains $L_0/U\equiv 1+4(2^{j_0}+3\cdot2^{j_1}+9\cdot2^{j_2})\pmod{27}$ when $27\mid V$. For the exceptional base-three complement these offsets are $(-3,-6,-7)$, giving residue 18 and valuation 2 for $k\ge2$. The highest term in $U L_0 P(U/V)/(6V(V-U))$ then has pole order $4e_k+1$, strictly larger than the others. For $k=1$ one has $(U,V,n)=(8,3,1)$, which gives the same denominator valuation by substitution. This also verifies the exceptional lift without relying on generic denominator estimates.

For the sparse word with distinct eventual positions $n_k=\lfloor\alpha^k\rfloor$, $\alpha>1$, its partial-sum heights have logarithmic slope 1 on scale $n_k$, and its precision has slope $\alpha$. The 3-free part of the denominator is one, so the logarithmic upper slope of the Ridout product is $1-\alpha<0$. The complemented sparse word has height slope $\ell=\log_2 3$, no growing 3-free denominator, and precision slope $\alpha$, giving $\ell-\alpha<0$ for $\alpha>\ell$. Finite initial repetitions in the position list only shift the eventual number of previously inserted bits by a constant. These approximation sequences also exclude rationality directly: for a fixed rational value $\xi$, $v_2(\xi-R)\le\log_2 H(R)+O_\xi(1)$ for $R\ne\xi$, by the nonzero cross determinant. In each sparse case the precision grows faster than the log-height. In all cases the increasing exact precisions give infinitely many distinct rationals, and the linear height bounds in the chosen scales convert the strict negative slopes into a fixed positive exponent in Ridout's inequality.

## 5. Effective measures from factor collisions

**Theorem 5 (Collision measures).** Under the following complexity, repetition and discrepancy hypotheses, the lower bounds for the subcritical, critical and supercritical regimes are respectively $cH^{-EA}$, $c(H\log_2(H+2))^{-EA}$ and $cH^{-EA/(1-Ag)}(\log_2(H+2))^{-C'}$. In the supercritical case $C'=EA C\log_2(3)/(1-Ag)$.


**Collision measure.** Suppose $P_w(\ell)\le A\ell+B$ for $\ell\ge\ell_0$ and every factor of period $d$ has length at most $Ed$. Assume $|w[u:u+m]|_1\le\gamma m+D(m)$ with $D(m)=o(m)$. In the critical case assume $D$ bounded. In the supercritical case assume $D(m)\le C\log_2(m+2)+\Delta$ and put $g=\gamma\log_2 3-1>0$ with $Ag<1$.

For a rational starting point $a/b$ of height $H$ whose prefix matches $w$, an even denominator is excluded by integrality of $\Phi(w)$. With $b$ odd the orbit is $a_j/b$ for integers $a_j$. On a matching prefix the affine branch product gives
$$
 |a_j|\le H\, 2^{-j}3^{s_w(j)}
        + H\sum_{i<j}2^{-(j-i)}3^{|w[i+1:j]|_1}.
$$
Each factor in the sum is at most $2^{(\gamma\log_2 3-1)(j-i)}3^{D(j-i)}$ after replacing $D$ by its nondecreasing upper envelope. In the subcritical case these terms form a summable majorant because $D(m)=o(m)$. In the critical case each term is bounded by a constant. In the supercritical case $3^{D(m)}\le3^\Delta(m+2)^{C\log_2 3}$ and the geometric sum gives an upper bound $C_0 H\,2^{gj}(j+2)^{C\log_2 3}$. Thus uniformly for $j\le A\ell+B$, the three bounds for $|a_j|$ are $O(H)$, $O(H(\ell+2))$, and $O(H\,2^{g A\ell}(\ell+2)^{C\log_2 3})$. Each implied constant is determined by the summable majorant or the given factor bound.

Choose $\ell\ge\ell_0$ so the corresponding bound for $2\max_{j\le A\ell+B}|a_j|$ is less than $2^\ell$. Aperiodicity follows from the finite period bound and forces $P_w(\ell)\ge\ell+1$: if some $P_w(j+1)=P_w(j)$, every length-$j$ factor has a unique right extension, and the orbit on that finite set is eventually periodic. Thus $A\ge1$ and $P_w(\ell)+\ell\le 2(A\ell+B)\le E(A\ell+B)$ after increasing $B$ if needed and taking $E\ge2$. If $N>E(A\ell+B)$ then among the starts $0,\ldots,P_w(\ell)$ there are two equal length-$\ell$ factors at $i<j$. The prefix congruence gives $2^\ell\mid a_i-a_j$. The archimedean bound forces $a_i=a_j$. The future parity is consequently periodic from $i$ with period $j-i$, so $N\le i+E(j-i)\le E P_w(\ell)$, a contradiction.

Take $\ell=\lceil\log_2 H+C_1\rceil$ subcritically. Critically, take $\ell=\lceil\log_2 H+\log_2\log_2(H+2)+C_1\rceil$. In the supercritical case take
$$
 \ell=\left\lceil\frac{\log_2 H+(C\log_2 3)\log_2\log_2(H+2)}{1-Ag}+C_1\right\rceil.
$$
In the last two cases $\ell+2=O(\log_2(H+2)+C_1)$, with the prefactor for the $C_1$ term growing only polynomially. Thus a fixed computable $C_1$ can be chosen so that the required strict inequality holds for all $H\ge1$, by exponential domination in $C_1$. Combining $N\le E(A\ell+B)$ and $|\Phi(w)-a/b|_2=2^{-N}$ gives respectively a factor $cH^{-EA}$, $c(H\log_2(H+2))^{-EA}$, and $cH^{-EA/(1-Ag)}(\log_2(H+2))^{-EA C\log_2(3)/(1-Ag)}$. The inclusive factor-length bound permits a word to attain its critical exponent, as in the finite Tribonacci witnesses.

**Corollary 5.1 (Non-Sturmian automatic, Tribonacci, and all-intercept Fibonacci measures).** Applying Theorem 5 yields effective all-rational irrationality exponent upper bounds of $20/3$ for complemented period doubling, $7.362$ for raw period doubling, $12$ for paperfolding, $32$ for Rudin–Shapiro, $13$ and $35.344$ for the two binary Tribonacci codings (by $\{a\}$ and $\{a,b\}$), and $2+\phi$ for the Fibonacci mechanical word at every intercept $\theta\in\mathbb R$.

**Period doubling.** For the complexity of PD, even and odd starts give disjoint families once the interval length is at least 4. Each family has zeros only where the absolute positions are odd, and among any two consecutive odd positions at least one bit is zero. On the odd positions the projected factor is the complement of a PD factor, and every projected factor occurs since the starting index of the projection ranges over all nonnegative integers. Thus $P(2m)=2P(m)$ and $P(2m+1)=P(m)+P(m+1)$ for $m\ge2$. The possible factors of lengths two and three are respectively $\{01,10,11\}$ and $\{010,011,101,110,111\}$. The even and odd recurrences exclude consecutive zeros, so these lists are exhaustive, and the prefix $10111010$ exhibits both lists. The recurrences interpolate the known values linearly at the integer midpoints: the breakpoints between $2^a$ and $2^{a+1}$ are $2^a,3\cdot 2^{a-1},2^{a+1}$ with values $3\cdot 2^{a-1},5\cdot 2^{a-1},3\cdot 2^a$. This follows by induction from $P(2)=3,P(3)=5,P(4)=6$. Their ratios to the lengths are at most $5/3$, giving the same bound throughout each linear segment. When the period $d$ is odd, a factor of length $4d$ containing a zero forces a zero at an even absolute position by propagation by $d$; an all-ones run has length at most three since positions $1\bmod4$ are zero. When $d$ is even, a factor of length $4d$ projects on its odd positions to a complemented PD factor of length $2d$ and period $d/2$. Complementing and repeating the projection reduces to odd period, which has just been ruled out. In an arbitrary interval, counting by the base-four single-hole recurrence contributes at most a bounded error at each digit scale: each complete aligned block of length $4^j$ has precisely $e(4^j-1)/3$ fixed ones and one variable bit, and an interval partitions into at most six such blocks at each scale. Therefore Theorem 5 yields $20/3$ for complemented PD and $(20/3)/(1-(5/3)((2/3)\log_2 3-1))<7.362$ for raw PD.

**Paperfolding and Rudin–Shapiro.** We first prove the needed period and complexity bounds. In PF an odd period $d\ge3$ cannot occur in a length-$3d$ factor: among the first $d$ positions is an even position and the bit at distance $2d$ is its opposite, since $\mathrm{pf}(2j)=j\bmod2$. A period $d\equiv2\bmod4$ likewise forces a contradiction on an even position at distance $d$. When $4\mid d$, the odd-position projection of a length-$3d$ factor is a length-$3d/2$ PF factor with period $d/2$. Descending reaches an even period congruent to 2 modulo 4. For $d=1$ any four consecutive positions include opposite even-position bits. Thus every period-$d$ PF factor has length at most $3d$.

In RS the digital formula gives $\sigma_{2n}=\sigma_n$ and $\sigma_{2n+1}=(-1)^n\sigma_n$, so the product of each even-start pair is $(-1)^n$. If $d\equiv2\bmod4$, a period-$d$ interval with overlap of length at least three would equate two even-start pairs at distance $d$ with opposite products. If $d$ is odd and the factor has length greater than $4d$, its derived period $2d$ has overlap at least three and gives the same contradiction. If $4\mid d$, project the even positions and obtain an RS factor of period $d/2$ and length at least $2d$. Continuing this projection leaves a period congruent to 2 modulo 4 in a factor of length at least four times that period. Its overlap exceeds three. These cases give the bound $4d$.

Every PF factor of length at least eight determines the parity of its start. The even-position subsequence alternates and the odd-position subsequence is a PF factor of length at least four, which cannot alternate since its two even positions at distance two have opposite bits. An RS factor of length at least ten also determines its start parity. If both parities were allowed, its consecutive pair products would flip at distance two on both parities, forcing every product of four consecutive pair products to be 1. Its signs would then repeat at distance four. At an actual occurrence the even-position projection would have period two and length at least five, contradicting the even-start pair product obstruction. In either word a length-$2m$ factor is recovered from its odd-position projection in PF or even-position projection in RS and the absolute parity of its own start. The projection gives $m$ consecutive lower-scale bits whose starting parity specifies the missing bits by the digital equations. For length $2m+1$, the projections at the two parities have lengths $m$ and $m+1$. For $m\ge10$ this proves $P(2m)\le2P(m)$ and $P(2m+1)\le P(m)+P(m+1)$.

For the base lengths $10,\ldots,19$, the counts are respectively $40,44,\ldots,76$ for PF and $72,80,\ldots,144$ for RS. Here is a finite computation of those counts using all possible aligned blocks. Encode a bit $b$ and a position parity $p$ as the letter $2b+p$. The two child maps are $(b,p)\mapsto((p,0),(b,1))$ in PF and $(b,p)\mapsto((b,0),(b+p\bmod 2,1))$ in RS. Starting from the letter 0 and iterating four times gives all four letters and the adjacent pairs $01,03,10,12,21,23,30,32$ in both cases. This set contains every internal child pair and is closed under the pair formed by the second child of a left letter and first child of its right neighbor. Thus it is the exact list of pairs. For each of the eight pairs, replace both letters by their fifth iterates, replace every resulting letter $j$ by $\lfloor j/2\rfloor$, and for each $\ell=10,\ldots,19$ take the union of the length-$\ell$ substrings starting at the offsets $0,\ldots,64-\ell$. Counting this union gives the listed numbers. Every factor lies in two consecutive aligned length-32 blocks, so these counts are exhaustive. Induction using the two complexity inequalities now yields $P_{\rm PF}(\ell)\le4\ell$ and $P_{\rm RS}(\ell)\le8\ell-8$ for all $\ell\ge10$.

For paperfolding the recurrence $s(2m)=s(m)+\lfloor m/2\rfloor$ with bounded differences at the last position implies logarithmic prefix discrepancy. For factors the same estimate follows by partitioning the interval into dyadic classes according to $v_2(n+1)$. Each class contributes weight half its size up to an error at most one, because on that class the bits alternate. Beyond the last scale at most one position remains. Applying the subcritical bound with $A=4,E=3$ gives 12.

For Rudin–Shapiro write $\sigma_n=(-1)^{r_n}$. The four-child identity in Theorem 2 gives aligned length-$4^j$ sums $2^j\sigma_n$. The same identity applies at every aligned scale in the units of its child blocks, because summing the four children replaces their signed sum by twice the parent's sign. We prove an interval bound here to obtain a uniform discrepancy. For a prefix of an aligned block let $c=47/16$ be its proposed normalized upper bound in absolute value, where normalization means division by the square root of its length. In an odd-index parent, whose children have signs $(a,a,-a,a)$, the sharper bound $c_o=23/8$ holds when the prefix spans at least one full child. If the prefix includes $d$ whole children and fraction $x$ of the next one, an upper bound is $(w+c\sqrt{x})/\sqrt{d+x}$, with $w$ the absolute signed sum in child units. This expression increases in $x\in[0,1]$ when $d\ge1$ and $cd\ge w$, by differentiating in $\sqrt{x}$. For odd parents the possibilities are $(d,w)=(1,1),(2,2),(3,1)$, and $(d+c)^2\le(d+1)c_o^2$ for $d=1,2$, with $(1+c)^2\le4c_o^2$ for the third. For even parents the first two cases are bounded by $c_o<c$. The third partial child is the fourth child, with odd parent index at its own scale. If $x\le1/4$, evaluate at $x=1/4$ to get $(3+c/2)^2\le(13/4)c^2$. Otherwise the odd-parent sharper bound applies and $(3+c_o)^2\le4c^2$. A prefix with zero complete children uses the preceding scale directly. This proves the prefix bound by induction, starting with a single bit.

For a suffix, the signed sum contributed by the complete trailing children at each level is at most one child unit if their number is odd and zero if it is 0 or 2. A suffix with $d$ complete children at a given level has length contribution $d4^j$ at that scale. If $W$ is the sum of $2^j$ over the levels with odd such counts, then $W^2\le3\sum d4^j$: expand the square and use $\sum_{i<j}2^i<2^j$ on its cross terms. Hence suffix magnitude is at most $\sqrt{3m}$. At the least common aligned ancestor of the two endpoints, split the interval into a suffix, $d\in\{0,1,2\}$ complete children and a prefix. On child-length scale let $x,y\in[0,1]$ be the suffix and prefix lengths. The normalized magnitude is bounded by $(\sqrt{3x}+c\sqrt y+d)/\sqrt{x+y+d}$. For $d=0$ the square is at most $3+c^2$. For $d>0$ the expression increases in $y$: differentiation in $\sqrt y$ gives a numerator at least $cx-\sqrt{3x}+(c-1)d>0$, using $c-1>3/(4c)$. Set $y=1$ and apply Cauchy–Schwarz to bound its square by $3+(c+d)^2/(1+d)$. Each of these rational bounds is below 16. Consequently the discrepancy of ones is strictly below $2\sqrt m$ everywhere. Apply Theorem 5 with $A=8,E=4$ and density $1/2$ to get 32.

For Tribonacci let $\tau(a)=ab,\ \tau(b)=ac,\ \tau(c)=a$, and let $u$ be its fixed word starting at $a$. Its ternary complexity is $2\ell+1$ and its critical exponent is less than 4 by Mousavi and Shallit, Theorems 20 and 16, respectively. The binary codings by $\{a\}$ and $\{a,b\}$ have complexity at most $2\ell+1$. For the first coding the marker $aa$ has binary image $11$, with return words
$$
aabacab,\quad aabacabacab,\quad aabacababacab .
$$
For the second the marker $c$ has binary image 0, with return words
$$
caba,\quad cababa,\quad cabaaba .
$$
In each list define the morphism $X$ from labels $c,b,a$ to the three words in increasing order of length. Use the prefix $p=abacab$ and recutting string $v=ababacab$ for the first list, and $p=aba$ and $v=aaba$ for the second. Substitution in the displayed words gives $\tau(p)v=pX(a)$ and $\tau(X(i))v=vX(\eta(i))$ for each $i\in\{a,b,c\}$, where $\eta(a)=ba,\eta(b)=ca,\eta(c)=a$. Indeed after deleting the initial $v$ and restoring it at the end, the images of $X(c),X(b),X(a)$ are respectively $X(a),X(c)X(a),X(b)X(a)$. On labels $\tau(i)a=a\eta(i)$, hence $\tau(h)a=a\eta(h)$ for every finite label word $h$ by concatenation. Passing to prefixes of $u$ gives $u=a\eta(u)$. The identities with $v$ give $\tau(X(u))=vX(\eta(u))$ by the same concatenation and limit argument. Thus $\tau(pX(u))=pX(a\eta(u))=pX(u)$. Since $pX(u)$ starts at $a$ it is $u$: every infinite fixed word starting at $a$ begins with each $\tau^j(a)$. This supplies the full marker decomposition including the initial cut. The binary images $1101010,11010101010,1101010101010$ in the first case contain $11$ only at their initial positions, terminate in 0, and follow the prefix $101010$. In the second case the binary images are a zero followed by respectively three, five, and six ones, following the prefix $111$. In particular the binary markers occur exactly at the cuts and the three distinct gap lengths determine the labels.

If a length-$m$ periodic factor with period $d$ contains a marker and $m>6d$ with marker length at most $d+1$, the marker occurs within its first $d$ positions by shifting any occurrence back by multiples of $d$. Propagating it four periods to the right still stays inside the factor. The lists of marker positions on the four repeated length-$d$ intervals then coincide after translation. The four decoded blocks of labels are equal and nonempty, contradicting the ternary exponent bound. For the first coding a factor without a marker is alternating, since no $00$ occurs, and has length at most 13 between adjacent markers including their boundary bits. The finite prefix before the first marker is shorter. The period-one case contains no three consecutive equal bits, by the explicit returns and initial prefix. Hence the first coding has exponent at most $13/2$. For the second coding a factor without a marker is an all-ones run of length at most 6, including the initial prefix. Thus its exponent is at most 6.

Write $\psi>1$ for the real root of $x^3-x^2-x-1$. The frequencies of $a,b,c$ are $\psi^{-1},\psi^{-2},\psi^{-3}$, obtained from the eigenvector of the substitution matrix. The other two roots have modulus less than one, since they are conjugate and have product $\psi^{-1}$. Every prefix is a sum of boundedly many complete substitution blocks at each scale. This follows by repeatedly reducing the whole-letter part of its current substitution prefix, leaving at most one incomplete image at the right boundary at each descent. The discrepancy of each complete block relative to the frequency is $O(|\psi'|^j)$ for scale $j$, by decomposing its incidence vector into the three eigenvectors. The geometric sum bounds the prefix discrepancy. Differences of prefixes bound discrepancy for every factor. Thus the subcritical coding has bound $13$ and the supercritical coding has bound $12/(1-2((\psi^{-1}+\psi^{-2})\log_2 3-1))<35.344$. For instance the rational intervals $(1.839286755214,1.839286755215)$ for $\psi$ and $(1.584962500721,1.584962500722)$ for $\log_2 3$ certify the strict inequality by substitution.

The Fibonacci mechanical word at intercept $\theta$ is given by the consecutive differences of $\lfloor n/\phi+\theta\rfloor$, or by the corresponding ceilings. On the unit circle the length-$\ell$ factors are constant on each open interval between the $\ell+1$ points $-j/\phi\bmod1$, $0\le j\le\ell$. A word at a cutpoint agrees with one of its adjacent interval words by the corresponding one-sided continuity of floors or ceilings. Density of the irrational rotation makes every such interval occur from every intercept. This gives complexity at most $\ell+1$ and equality follows by aperiodicity, since the density is irrational. The resulting language is the complemented Fibonacci language from the characteristic mechanical word at slope $1/\phi^2$, as $1/\phi+1/\phi^2=1$ and replacing a floor with the ceiling of its negative complements the bits. Mignosi and Pirillo's theorem gives critical exponent $2+\phi$ for the Fibonacci word; it applies to this entire common factor language. Telescoping the floor or ceiling differences gives density $1/\phi$ and bounds the discrepancy of every factor by one. Since $1/\phi<\log_3 2$, Theorem 5 yields $2+\phi$ for every intercept. The characteristic Sturmian comparison is due to E. De Jesús.

![Bounds from factor collisions and cycle minima](supplement/figures/fig3_nonsturmian_measures_and_cycle_prefixes.png)

## 6. Exact arithmetic and reproducibility

Finite arithmetic checks certify concrete instances, Padé tables and parameter gates. The general theorems require the symbolic proofs in Sections 2–5. The supplement replays three independent probes and adds exact arithmetic for both the odd automatic spectra and complemented paperfolding.

**Table 2.** Certified all-rational measures $|\Phi(w)-a/b|_2\ge 2^{-E}H(a/b)^{-\mu}$ across eleven automatic families.

<!-- m113-table:measures -->
| Certificate | mu | E |
| --- | --- | --- |
| block_tm | 2385095803/1000000000 | 49 |
| fredholm_raw | 145/64 | 41 |
| fredholm_super | 538576423/100000000 | 87 |
| tm_R3 | 145/64 | 32 |
| tm_R4 | 545/256 | 64 |
| tm_R5 | 2113/1024 | 128 |
| paperfolding | 10/3 | 89 |
| paperfolding complement | 10/3 | 79 |
| raw_pdbar | 38/17 | 211 |
| raw_pd | 176/59 | 209 |
| raw_b3 | 29/12 | 192 |


## Appendix A. Sparse Padé and automatic polynomial certificates

Entries are written in ascending degree. For a denominator Q=(q_0,...,q_D) and series coefficients f_j, the residual coefficient at degree m is sum(q_j f_(m-j)), with f_j=0 for negative j. Numerators are the corresponding truncations. The reported first residual coefficients give exact error orders after the stated homogenization.


### Automatic-series Padé coefficient tables

For each row A and B are coefficient vectors in ascending degree; the first residual order and its 2-adic valuation are exact. The series are the Thue–Morse sign product, raw and complemented Fredholm series, period doubling, and the zero-initial paperfolding convention. The Thue–Morse sign-product table is shown through degree 64, the cutoff used for the R=5 measure.

| Series | D | A coefficients | B coefficients | Order | Leading valuation |
| --- | ---: | --- | --- | ---: | ---: |
| fredholm_raw | 1 | 3 | 3,-1 | 2 | 0 |
| fredholm_raw | 2 | 3,4 | 3,3,-1 | 4 | 0 |
| fredholm_raw | 3 | 9,6,1 | 9,3,0,-1 | 6 | 0 |
| fredholm_raw | 4 | 9,30,18,4 | 9,27,9,0,-3 | 8 | 0 |
| fredholm_raw | 5 | 27,0,-3,-6,-13 | 27,-9,0,-9,-9,3 | 10 | 0 |
| fredholm_raw | 6 | 27,-18,0,6,-3,10 | 27,-27,9,0,0,9,-3 | 12 | 0 |
| fredholm_raw | 7 | 81,54,9,18,6,0,1 | 81,27,0,9,0,0,0,-3 | 14 | 0 |
| fredholm_raw | 8 | 27,252,162,30,54,18,0,4 | 27,243,81,0,27,0,0,0,-9 | 16 | 0 |
| fredholm_raw | 9 | 81,0,-9,-72,51,0,-18,12,-31 | 81,-27,0,-81,81,-27,0,0,-27,9 | 18 | 0 |
| fredholm_raw | 10 | 81,108,0,0,9,78,0,-6,-15,-40 | 81,81,-27,0,0,81,-27,0,-27,-27,9 | 20 | 0 |
| fredholm_raw | 11 | 243,162,27,0,0,0,-3,-18,-87,-54,-13 | 243,81,0,-27,0,0,0,-27,-81,-27,0,9 | 22 | 0 |
| fredholm_raw | 12 | 81,-216,-162,-18,0,0,0,6,-9,78,54,10 | 81,-243,-81,0,27,0,0,0,0,81,27,0,-9 | 24 | 0 |
| fredholm_raw | 13 | 243,0,-27,108,99,0,0,18,-6,0,3,-24,-37 | 243,-81,0,81,81,-27,0,0,0,0,0,-27,-27,9 | 26 | 0 |
| fredholm_raw | 14 | 243,-162,0,54,-27,-72,0,18,-18,6,0,0,-3,28 | 243,-243,81,0,0,-81,27,0,0,0,0,0,0,27,-9 | 28 | 0 |
| fredholm_raw | 15 | 729,486,81,162,54,0,9,54,18,0,6,0,0,0,1 | 729,243,0,81,0,0,0,27,0,0,0,0,0,0,0,-9 | 30 | 0 |
| fredholm_raw | 16 | 81,2214,1458,252,486,162,0,30,162,54,0,18,0,0,0,4 | 81,2187,729,0,243,0,0,0,81,0,0,0,0,0,0,0,-27 | 32 | 0 |
| fredholm_super | 1 | 1 | 1,-3 | 2 | 0 |
| fredholm_super | 2 | 1,4 | 1,1,-3 | 4 | 0 |
| fredholm_super | 3 | 1,6,9 | 1,3,0,-9 | 6 | 0 |
| fredholm_super | 4 | 3,10,6,36 | 3,1,3,0,-9 | 8 | 0 |
| fredholm_super | 5 | 1,0,-9,6,-39 | 1,-3,0,-3,-3,9 | 10 | 0 |
| fredholm_super | 6 | 1,2,0,18,-9,30 | 1,-1,3,0,0,3,-9 | 12 | 0 |
| fredholm_super | 7 | 1,6,9,18,54,0,81 | 1,3,0,9,0,0,0,-27 | 14 | 0 |
| fredholm_super | 8 | 9,28,6,90,18,54,0,324 | 9,1,3,0,9,0,0,0,-27 | 16 | 0 |
| fredholm_super | 9 | 1,0,-9,8,-29,0,-18,36,-111 | 1,-3,0,-1,1,-3,0,0,-3,9 | 18 | 0 |
| fredholm_super | 10 | 1,4,0,0,9,-26,0,18,33,-120 | 1,1,-3,0,0,1,-3,0,-3,-3,9 | 20 | 0 |
| fredholm_super | 11 | 1,6,9,0,0,0,-81,18,51,-18,-351 | 1,3,0,-9,0,0,0,-9,-3,-9,0,27 | 22 | 0 |
| fredholm_super | 12 | 3,8,-6,18,0,0,0,162,-27,-78,18,270 | 3,-1,-3,0,9,0,0,0,0,3,9,0,-27 | 24 | 0 |
| fredholm_super | 13 | 1,0,-9,12,-15,0,0,54,-162,0,81,72,-279 | 1,-3,0,3,3,-9,0,0,0,0,0,-9,-9,27 | 26 | 0 |
| fredholm_super | 14 | 1,2,0,18,-9,24,0,54,-54,162,0,0,-81,252 | 1,-1,3,0,0,-3,9,0,0,0,0,0,0,9,-27 | 28 | 0 |
| fredholm_super | 15 | 1,6,9,18,54,0,81,54,162,0,486,0,0,0,729 | 1,3,0,9,0,0,0,27,0,0,0,0,0,0,0,-81 | 30 | 0 |
| fredholm_super | 16 | 27,82,6,252,18,54,0,810,54,162,0,486,0,0,0,2916 | 27,1,3,0,9,0,0,0,27,0,0,0,0,0,0,0,-81 | 32 | 0 |
| pd | 1 | 1 | 1,0 | 2 | 0 |
| pd | 2 | 1,-1 | 1,-1,-1 | 4 | 0 |
| pd | 3 | 1,-2,2 | 1,-2,1,1 | 6 | 0 |
| pd | 4 | 3,1,1,5 | 3,1,-2,1,-2 | 8 | 0 |
| pd | 5 | 1,2,1,2,3 | 1,2,0,-1,0,-1 | 10 | 0 |
| pd | 6 | 1,-1,-2,0,-2,-4 | 1,-1,-3,0,1,0,1 | 12 | 0 |
| pd | 7 | 1,-4,2,8,-1,4,15 | 1,-4,1,11,1,-4,1,-4 | 14 | 0 |
| pd | 8 | 15,-1,19,13,7,1,11,-15 | 15,-1,4,-1,-11,-1,4,-1,-11 | 16 | 0 |
| pd | 9 | 1,4,1,6,4,2,1,2,-4 | 1,4,0,1,-1,-3,0,1,-1,-3 | 18 | 0 |
| pd | 10 | 1,1,4,2,5,3,2,0,1,-3 | 1,1,3,0,0,-1,-2,0,0,-1,-2 | 20 | 0 |
| pd | 11 | 1,-2,2,-6,0,-6,-3,-4,2,-4,5 | 1,-2,1,-5,0,0,0,3,0,0,0,3 | 22 | 0 |
| pd | 12 | 3,1,1,5,-6,0,-6,-6,-4,2,-4,8 | 3,1,-2,1,-8,0,0,0,3,0,0,0,3 | 24 | 0 |
| pd | 13 | 1,2,1,2,1,-4,-2,-6,-5,-2,0,0,5 | 1,2,0,-1,-2,-5,0,0,1,2,0,0,1,2 | 26 | 0 |
| pd | 14 | 1,-3,-6,-2,-8,-4,12,4,19,17,6,2,1,-17 | 1,-3,-7,0,1,6,17,0,1,-3,-7,0,1,-3,-7 | 28 | 0 |
| pd | 15 | 3,-8,6,42,1,34,59,-84,7,-92,-100,-42,5,-50,118 | 3,-8,3,47,3,-8,3,-118,3,-8,3,47,3,-8,3,47 | 30 | 0 |
| pd | 16 | 165,3,157,171,207,1,199,59,81,7,73,65,123,5,115,283 | 165,3,-8,3,47,3,-8,3,-118,3,-8,3,47,3,-8,3,-118 | 32 | 0 |
| pf | 3 | 0,0,1 | 1,0,0,-1 | 6 | 0 |
| pf | 4 | 0,0,1,0 | 1,0,0,-1,-1 | 8 | 0 |
| pf | 5 | 0,0,1,-2,1 | 1,-2,1,-1,1,1 | 10 | 0 |
| pf | 6 | 0,0,1,0,0,2 | 1,0,0,1,-1,0,-1 | 12 | 0 |
| pf | 7 | 0,0,3,6,1,4,13 | 3,6,1,1,4,-7,-2,-5 | 14 | 1 |
| pf | 8 | 0,0,7,-2,3,4,9,-4 | 7,-2,3,-3,4,-5,0,-1,-6 | 16 | 0 |
| pf | 9 | 0,0,2,0,1,2,3,0,1 | 2,0,1,0,1,-1,0,-1,-2,-1 | 18 | 0 |
| pf | 10 | 0,0,5,-20,-1,-4,-14,-32,-2,-8 | 5,-20,-1,-9,1,-11,8,0,5,18,13 | 20 | 1 |
| pf | 11 | 0,0,19,-7,9,-29,36,-26,-16,-58,34 | 19,-7,9,-48,24,-28,23,-34,19,-7,9,35 | 22 | 0 |
| pf | 12 | 0,0,166,10,-43,162,225,-16,30,44,118,280 | 166,10,-43,-4,49,17,77,-1,-114,10,-43,-4,-117 | 24 | 0 |
| pf | 13 | 0,0,7,-120,-9,38,-108,-164,13,-20,-27,-74,-203 | 7,-120,-9,31,5,-35,-9,-56,-4,83,-9,31,-2,85 | 26 | 0 |
| pf | 14 | 0,0,87,-16,237,120,25,222,350,20,83,186,107,464 | 87,-16,237,33,-46,1,80,33,41,34,-227,33,-133,17,-157 | 28 | 0 |
| pf | 15 | 0,0,49,544,34,1536,774,296,1574,2184,178,626,1234,918,2885 | 49,544,34,1487,181,-282,53,516,230,262,87,-1398,132,-826,19,-971 | 30 | 0 |
| pf | 16 | 0,0,3401,-230,-263,3172,4659,-1412,207,802,5296,1802,185,3092,4020,-1326 | 3401,-230,-263,-229,1488,-919,699,-457,1326,-1149,436,-686,-587,-689,962,-228,-3563 | 32 | 0 |
| tm_product | 1 | 1 | 1,1 | 2 | 1 |
| tm_product | 2 | 1,-1 | 1,0,1 | 4 | 1 |
| tm_product | 3 | 1,0,-2 | 1,1,0,0 | 6 | 1 |
| tm_product | 4 | 1,-1,-1,1 | 1,0,0,0,1 | 8 | 1 |
| tm_product | 5 | 1,0,-1,0,-1 | 1,1,1,1,1,1 | 10 | 1 |
| tm_product | 6 | 1,-1,0,0,-2,2 | 1,0,1,0,0,0,0 | 12 | 1 |
| tm_product | 7 | 1,0,-2,0,-1,0,3 | 1,1,0,0,-1,-1,-1,-1 | 14 | 1 |
| tm_product | 8 | 1,-1,-1,1,-1,1,1,-1 | 1,0,0,0,0,0,0,0,1 | 16 | 1 |
| tm_product | 9 | 1,0,-3,0,2,0,3,0,-4 | 1,1,-1,-1,0,0,1,1,2,2 | 18 | 1 |
| tm_product | 10 | 1,-1,0,0,-1,1,0,0,-1,1 | 1,0,1,0,1,0,1,0,1,0,1 | 20 | 1 |
| tm_product | 11 | 3,0,-4,0,0,0,1,0,-6,0,7 | 3,3,2,2,4,4,3,3,2,2,1,1 | 22 | 1 |
| tm_product | 12 | 1,-1,-1,1,0,0,0,0,-2,2,2,-2 | 1,0,0,0,1,0,0,0,0,0,0,0,0 | 24 | 1 |
| tm_product | 13 | 1,0,1,0,-3,0,0,0,-1,0,-2,0,5 | 1,1,3,3,3,3,4,4,3,3,2,2,1,1 | 26 | 1 |
| tm_product | 14 | 1,-1,0,0,-2,2,0,0,-1,1,0,0,3,-3 | 1,0,1,0,0,0,0,0,-1,0,-1,0,-1,0,-1 | 28 | 1 |
| tm_product | 15 | 1,0,0,0,-1,0,-1,0,-1,0,0,0,1,0,2 | 1,1,2,2,3,3,3,3,3,3,2,2,1,1,0,0 | 30 | 1 |
| tm_product | 16 | 1,-1,-1,1,-1,1,1,-1,-1,1,1,-1,1,-1,-1,1 | 1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1 | 32 | 1 |
| tm_product | 17 | 1,0,-3,0,0,0,3,0,-1,0,3,0,0,0,-3,0,-1 | 1,1,-1,-1,-2,-2,-3,-3,-3,-3,-3,-3,-2,-2,-1,-1,1,1 | 34 | 1 |
| tm_product | 18 | 1,-1,0,0,-3,3,0,0,2,-2,0,0,3,-3,0,0,-4,4 | 1,0,1,0,-1,0,-1,0,0,0,0,0,1,0,1,0,2,0,2 | 36 | 1 |
| tm_product | 19 | 1,0,-2,0,0,0,3,0,-1,0,-1,0,0,0,-3,0,-1,0,5 | 1,1,0,0,0,0,1,1,3,3,3,3,4,4,3,3,3,3,1,1 | 38 | 1 |
| tm_product | 20 | 1,-1,-1,1,0,0,0,0,-1,1,1,-1,0,0,0,0,-1,1,1,-1 | 1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1 | 40 | 1 |
| tm_product | 21 | 3,0,-5,0,1,0,0,0,0,0,5,0,-4,0,0,0,-6,0,5,0,2 | 3,3,1,1,3,3,0,0,4,4,3,3,6,6,4,4,6,6,3,3,4,4 | 42 | 1 |
| tm_product | 22 | 3,-3,0,0,-4,4,0,0,0,0,0,0,1,-1,0,0,-6,6,0,0,7,-7 | 3,0,3,0,2,0,2,0,4,0,4,0,3,0,3,0,2,0,2,0,1,0,1 | 44 | 1 |
| tm_product | 23 | 15,0,-18,0,-15,0,19,0,0,0,0,0,0,0,-1,0,-30,0,36,0,30,0,-37 | 15,15,12,12,9,9,7,7,20,20,16,16,12,12,9,9,6,6,4,4,2,2,1,1 | 46 | 1 |
| tm_product | 24 | 1,-1,-1,1,-1,1,1,-1,0,0,0,0,0,0,0,0,-2,2,2,-2,2,-2,-2,2 | 1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0 | 48 | 1 |
| tm_product | 25 | 1,0,-17,0,18,0,17,0,-20,0,0,0,0,0,0,0,-1,0,34,0,-36,0,-34,0,39 | 1,1,-15,-15,-12,-12,-9,-9,-6,-6,-20,-20,-16,-16,-12,-12,-9,-9,-6,-6,-4,-4,-2,-2,-1,-1 | 50 | 1 |
| tm_product | 26 | 1,-1,0,0,1,-1,0,0,-3,3,0,0,0,0,0,0,-1,1,0,0,-2,2,0,0,5,-5 | 1,0,1,0,3,0,3,0,3,0,3,0,4,0,4,0,3,0,3,0,2,0,2,0,1,0,1 | 52 | 1 |
| tm_product | 27 | 17,0,-16,0,0,0,1,0,-34,0,31,0,0,0,0,0,-17,0,16,0,0,0,-2,0,51,0,-46 | 17,17,18,18,36,36,39,39,42,42,45,45,48,48,52,52,39,39,42,42,28,28,30,30,15,15,16,16 | 54 | 1 |
| tm_product | 28 | 1,-1,-1,1,0,0,0,0,-2,2,2,-2,0,0,0,0,-1,1,1,-1,0,0,0,0,3,-3,-3,3 | 1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,-1,0,0,0,-1,0,0,0,-1 | 56 | 1 |
| tm_product | 29 | 1,0,15,0,-15,0,0,0,-1,0,-30,0,29,0,0,0,-1,0,-15,0,15,0,0,0,1,0,45,0,-43 | 1,1,17,17,19,19,36,36,39,39,42,42,45,45,48,48,51,51,39,39,41,41,28,28,29,29,15,15,15,15 | 58 | 1 |
| tm_product | 30 | 1,-1,0,0,0,0,0,0,-1,1,0,0,-1,1,0,0,-1,1,0,0,0,0,0,0,1,-1,0,0,2,-2 | 1,0,1,0,2,0,2,0,3,0,3,0,3,0,3,0,3,0,3,0,2,0,2,0,1,0,1,0,0,0,0 | 60 | 1 |
| tm_product | 31 | 15,0,-16,0,-15,0,15,0,-15,0,16,0,15,0,-14,0,-15,0,16,0,15,0,-15,0,15,0,-16,0,-15,0,13 | 15,15,14,14,13,13,11,11,9,9,6,6,3,3,0,0,-3,-3,-6,-6,-9,-9,-11,-11,-13,-13,-14,-14,-15,-15,-15,-15 | 62 | 1 |
| tm_product | 32 | 1,-1,-1,1,-1,1,1,-1,-1,1,1,-1,1,-1,-1,1,-1,1,1,-1,1,-1,-1,1,1,-1,-1,1,-1,1,1,-1 | 1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1 | 64 | 1 |
| tm_product | 33 | 1,0,13,0,-16,0,-13,0,13,0,-13,0,16,0,13,0,-14,0,-13,0,16,0,13,0,-13,0,13,0,-16,0,-13,0,12 | 1,1,15,15,14,14,13,13,11,11,9,9,6,6,3,3,0,0,-3,-3,-6,-6,-9,-9,-11,-11,-13,-13,-14,-14,-15,-15,-14,-14 | 66 | 1 |
| tm_product | 34 | 1,-1,0,0,-3,3,0,0,0,0,0,0,3,-3,0,0,-1,1,0,0,3,-3,0,0,0,0,0,0,-3,3,0,0,-1,1 | 1,0,1,0,-1,0,-1,0,-2,0,-2,0,-3,0,-3,0,-3,0,-3,0,-3,0,-3,0,-2,0,-2,0,-1,0,-1,0,1,0,1 | 68 | 1 |
| tm_product | 35 | 13,0,-10,0,0,0,-9,0,-39,0,39,0,0,0,9,0,26,0,-29,0,0,0,9,0,39,0,-39,0,0,0,-9,0,-52,0,49 | 13,13,16,16,32,32,29,29,13,13,7,7,-12,-12,-21,-21,-30,-30,-39,-39,-48,-48,-57,-57,-53,-53,-59,-59,-52,-52,-55,-55,-32,-32,-29,-29 | 70 | 1 |
| tm_product | 36 | 1,-1,-1,1,0,0,0,0,-3,3,3,-3,0,0,0,0,2,-2,-2,2,0,0,0,0,3,-3,-3,3,0,0,0,0,-4,4,4,-4 | 1,0,0,0,1,0,0,0,-1,0,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,2,0,0,0,2 | 72 | 1 |
| tm_product | 37 | 3,0,-19,0,13,0,0,0,0,0,57,0,-48,0,0,0,-3,0,-38,0,35,0,0,0,0,0,-57,0,48,0,0,0,-3,0,76,0,-61 | 3,3,-13,-13,-13,-13,-32,-32,-32,-32,-13,-13,-10,-10,12,12,21,21,30,30,39,39,48,48,60,60,53,53,62,62,52,52,61,61,32,32,35,35 | 74 | 1 |
| tm_product | 38 | 1,-1,0,0,-2,2,0,0,0,0,0,0,3,-3,0,0,-1,1,0,0,-1,1,0,0,0,0,0,0,-3,3,0,0,-1,1,0,0,5,-5 | 1,0,1,0,0,0,0,0,0,0,0,0,1,0,1,0,3,0,3,0,3,0,3,0,4,0,4,0,3,0,3,0,3,0,3,0,1,0,1 | 76 | 1 |
| tm_product | 39 | 19,0,-22,0,-19,0,25,0,0,0,0,0,0,0,-9,0,-19,0,22,0,19,0,-16,0,0,0,0,0,0,0,9,0,-19,0,22,0,19,0,-34 | 19,19,16,16,13,13,13,13,32,32,32,32,32,32,29,29,45,45,36,36,27,27,18,18,28,28,16,16,4,4,-5,-5,5,5,-4,-4,-13,-13,-16,-16 | 78 | 1 |
| tm_product | 40 | 1,-1,-1,1,-1,1,1,-1,0,0,0,0,0,0,0,0,-1,1,1,-1,1,-1,-1,1,0,0,0,0,0,0,0,0,-1,1,1,-1,1,-1,-1,1 | 1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1 | 80 | 1 |
| tm_product | 41 | 9,0,-37,0,22,0,37,0,-34,0,0,0,0,0,0,0,0,0,37,0,-22,0,-37,0,25,0,0,0,0,0,0,0,-18,0,37,0,-22,0,-37,0,43 | 9,9,-19,-19,-16,-16,-13,-13,-4,-4,-32,-32,-32,-32,-32,-32,-20,-20,-45,-45,-36,-36,-27,-27,-9,-9,-28,-28,-16,-16,-4,-4,14,14,-5,-5,4,4,13,13,25,25 | 82 | 1 |
| tm_product | 42 | 3,-3,0,0,-5,5,0,0,1,-1,0,0,0,0,0,0,0,0,0,0,5,-5,0,0,-4,4,0,0,0,0,0,0,-6,6,0,0,5,-5,0,0,2,-2 | 3,0,3,0,1,0,1,0,3,0,3,0,0,0,0,0,4,0,4,0,3,0,3,0,6,0,6,0,4,0,4,0,6,0,6,0,3,0,3,0,4,0,4 | 84 | 1 |
| tm_product | 43 | 111,0,-156,0,0,0,75,0,-148,0,133,0,0,0,0,0,0,0,0,0,0,0,-75,0,37,0,23,0,0,0,0,0,-222,0,312,0,0,0,-75,0,259,0,-289 | 111,111,66,66,132,132,117,117,176,176,131,131,160,160,160,160,308,308,248,248,336,336,291,291,357,357,267,267,288,288,228,228,242,242,152,152,136,136,91,91,83,83,23,23 | 86 | 1 |
| tm_product | 44 | 3,-3,-3,3,0,0,0,0,-4,4,4,-4,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,-1,1,0,0,0,0,-6,6,6,-6,0,0,0,0,7,-7,-7,7 | 3,0,0,0,3,0,0,0,2,0,0,0,2,0,0,0,4,0,0,0,4,0,0,0,3,0,0,0,3,0,0,0,2,0,0,0,2,0,0,0,1,0,0,0,1 | 88 | 1 |
| tm_product | 45 | 225,0,-339,0,69,0,0,0,-225,0,452,0,-167,0,0,0,0,0,0,0,0,0,0,0,0,0,-113,0,98,0,0,0,-450,0,678,0,-138,0,0,0,450,0,-791,0,236 | 225,225,111,111,291,291,132,132,267,267,176,176,281,281,160,160,460,460,308,308,548,548,336,336,516,516,357,357,492,492,288,288,378,378,242,242,302,302,136,136,166,166,83,83,98,98 | 90 | 1 |
| tm_product | 46 | 15,-15,0,0,-18,18,0,0,-15,15,0,0,19,-19,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,1,0,0,-30,30,0,0,36,-36,0,0,30,-30,0,0,-37,37 | 15,0,15,0,12,0,12,0,9,0,9,0,7,0,7,0,20,0,20,0,16,0,16,0,12,0,12,0,9,0,9,0,6,0,6,0,4,0,4,0,2,0,2,0,1,0,1 | 92 | 1 |
| tm_product | 47 | 113,0,-128,0,-113,0,131,0,-113,0,128,0,113,0,-132,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,-226,0,256,0,226,0,-262,0,226,0,-256,0,-226,0,263 | 113,113,98,98,83,83,71,71,59,59,50,50,41,41,34,34,140,140,120,120,100,100,84,84,68,68,56,56,44,44,35,35,26,26,20,20,14,14,10,10,6,6,4,4,2,2,1,1 | 94 | 1 |
| tm_product | 48 | 1,-1,-1,1,-1,1,1,-1,-1,1,1,-1,1,-1,-1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-2,2,2,-2,2,-2,-2,2,2,-2,-2,2,-2,2,2,-2 | 1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0 | 96 | 1 |
| tm_product | 49 | 1,0,111,0,-128,0,-111,0,129,0,-111,0,128,0,111,0,-131,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,-222,0,256,0,222,0,-258,0,222,0,-256,0,-222,0,261 | 1,1,113,113,98,98,83,83,71,71,59,59,50,50,41,41,35,35,140,140,120,120,100,100,84,84,68,68,56,56,44,44,35,35,26,26,20,20,14,14,10,10,6,6,4,4,2,2,1,1 | 98 | 1 |
| tm_product | 50 | 1,-1,0,0,-17,17,0,0,18,-18,0,0,17,-17,0,0,-20,20,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,1,0,0,34,-34,0,0,-36,36,0,0,-34,34,0,0,39,-39 | 1,0,1,0,-15,0,-15,0,-12,0,-12,0,-9,0,-9,0,-6,0,-6,0,-20,0,-20,0,-16,0,-16,0,-12,0,-12,0,-9,0,-9,0,-6,0,-6,0,-4,0,-4,0,-2,0,-2,0,-1,0,-1 | 100 | 1 |
| tm_product | 51 | 111,0,-94,0,0,0,-289,0,111,0,195,0,0,0,289,0,-333,0,-7,0,0,0,0,0,0,0,0,0,0,0,0,0,-111,0,94,0,0,0,578,0,-222,0,-390,0,0,0,-578,0,555,0,108 | 111,111,128,128,256,256,1,1,79,79,-125,-125,4,4,-149,-149,31,31,-71,-71,160,160,-180,-180,-76,-76,-348,-348,-176,-176,-380,-380,-251,-251,-404,-404,-224,-224,-326,-326,-206,-206,-274,-274,-120,-120,-154,-154,-77,-77,-94,-94 | 102 | 1 |
| tm_product | 52 | 1,-1,-1,1,0,0,0,0,1,-1,-1,1,0,0,0,0,-3,3,3,-3,0,0,0,0,0,0,0,0,0,0,0,0,-1,1,1,-1,0,0,0,0,-2,2,2,-2,0,0,0,0,5,-5,-5,5 | 1,0,0,0,1,0,0,0,3,0,0,0,3,0,0,0,3,0,0,0,3,0,0,0,4,0,0,0,4,0,0,0,3,0,0,0,3,0,0,0,2,0,0,0,2,0,0,0,1,0,0,0,1 | 104 | 1 |
| tm_product | 53 | 289,0,-467,0,195,0,0,0,0,0,-467,0,484,0,0,0,-578,0,1401,0,-874,0,0,0,0,0,0,0,0,0,0,0,-289,0,467,0,-195,0,0,0,0,0,934,0,-968,0,0,0,867,0,-2335,0,1553 | 289,289,111,111,417,417,256,256,868,868,79,79,742,742,4,4,718,718,31,31,796,796,160,160,976,976,-76,-76,808,808,-176,-176,487,487,-251,-251,463,463,-224,-224,252,252,-206,-206,304,304,-120,-120,135,135,-77,-77,195,195 | 106 | 1 |
| tm_product | 54 | 17,-17,0,0,-16,16,0,0,0,0,0,0,1,-1,0,0,-34,34,0,0,31,-31,0,0,0,0,0,0,0,0,0,0,-17,17,0,0,16,-16,0,0,0,0,0,0,-2,2,0,0,51,-51,0,0,-46,46 | 17,0,17,0,18,0,18,0,36,0,36,0,39,0,39,0,42,0,42,0,45,0,45,0,48,0,48,0,52,0,52,0,39,0,39,0,42,0,42,0,28,0,28,0,30,0,30,0,15,0,15,0,16,0,16 | 108 | 1 |
| tm_product | 55 | 467,0,-450,0,-467,0,451,0,0,0,0,0,0,0,1,0,-934,0,900,0,934,0,-903,0,0,0,0,0,0,0,0,0,-467,0,450,0,467,0,-451,0,0,0,0,0,0,0,-2,0,1401,0,-1350,0,-1401,0,1355 | 467,467,484,484,501,501,519,519,1004,1004,1040,1040,1076,1076,1115,1115,1154,1154,1196,1196,1238,1238,1283,1283,1328,1328,1376,1376,1424,1424,1476,1476,1061,1061,1100,1100,1139,1139,1181,1181,756,756,784,784,812,812,842,842,405,405,420,420,435,435,451,451 | 110 | 1 |
| tm_product | 56 | 1,-1,-1,1,-1,1,1,-1,0,0,0,0,0,0,0,0,-2,2,2,-2,2,-2,-2,2,0,0,0,0,0,0,0,0,-1,1,1,-1,1,-1,-1,1,0,0,0,0,0,0,0,0,3,-3,-3,3,-3,3,3,-3 | 1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,-1 | 112 | 1 |
| tm_product | 57 | 1,0,465,0,-450,0,-465,0,450,0,0,0,0,0,0,0,-1,0,-930,0,900,0,930,0,-901,0,0,0,0,0,0,0,-1,0,-465,0,450,0,465,0,-450,0,0,0,0,0,0,0,1,0,1395,0,-1350,0,-1395,0,1352 | 1,1,467,467,484,484,501,501,520,520,1004,1004,1040,1040,1076,1076,1115,1115,1154,1154,1196,1196,1238,1238,1283,1283,1328,1328,1376,1376,1424,1424,1475,1475,1061,1061,1100,1100,1139,1139,1180,1180,756,756,784,784,812,812,841,841,405,405,420,420,435,435,450,450 | 114 | 1 |
| tm_product | 58 | 1,-1,0,0,15,-15,0,0,-15,15,0,0,0,0,0,0,-1,1,0,0,-30,30,0,0,29,-29,0,0,0,0,0,0,-1,1,0,0,-15,15,0,0,15,-15,0,0,0,0,0,0,1,-1,0,0,45,-45,0,0,-43,43 | 1,0,1,0,17,0,17,0,19,0,19,0,36,0,36,0,39,0,39,0,42,0,42,0,45,0,45,0,48,0,48,0,51,0,51,0,39,0,39,0,41,0,41,0,28,0,28,0,29,0,29,0,15,0,15,0,15,0,15 | 116 | 1 |
| tm_product | 59 | 31,0,-32,0,0,0,-15,0,0,0,15,0,0,0,0,0,-31,0,32,0,0,0,30,0,-31,0,2,0,0,0,0,0,-31,0,32,0,0,0,15,0,0,0,-15,0,0,0,0,0,31,0,-32,0,0,0,-45,0,62,0,-19 | 31,31,30,30,60,60,43,43,88,88,69,69,112,112,76,76,133,133,94,94,148,148,106,106,157,157,112,112,160,160,112,112,157,157,106,106,148,148,109,109,132,132,91,91,112,112,84,84,87,87,58,58,60,60,45,45,30,30,15,15 | 118 | 1 |
| tm_product | 60 | 1,-1,-1,1,0,0,0,0,0,0,0,0,0,0,0,0,-1,1,1,-1,0,0,0,0,-1,1,1,-1,0,0,0,0,-1,1,1,-1,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,-1,1,0,0,0,0,2,-2,-2,2 | 1,0,0,0,1,0,0,0,2,0,0,0,2,0,0,0,3,0,0,0,3,0,0,0,3,0,0,0,3,0,0,0,3,0,0,0,3,0,0,0,2,0,0,0,2,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0 | 120 | 1 |
| tm_product | 61 | 15,0,1,0,-17,0,0,0,-15,0,0,0,15,0,0,0,-15,0,-1,0,17,0,0,0,15,0,-1,0,-13,0,0,0,-15,0,-1,0,17,0,0,0,15,0,0,0,-15,0,0,0,15,0,1,0,-17,0,0,0,-15,0,2,0,11 | 15,15,31,31,45,45,60,60,73,73,88,88,99,99,112,112,121,121,133,133,139,139,148,148,151,151,157,157,157,157,160,160,157,157,157,157,151,151,148,148,139,139,132,132,121,121,112,112,99,99,87,87,73,73,60,60,45,45,30,30,15,15 | 122 | 1 |
| tm_product | 62 | 15,-15,0,0,-16,16,0,0,-15,15,0,0,15,-15,0,0,-15,15,0,0,16,-16,0,0,15,-15,0,0,-14,14,0,0,-15,15,0,0,16,-16,0,0,15,-15,0,0,-15,15,0,0,15,-15,0,0,-16,16,0,0,-15,15,0,0,13,-13 | 15,0,15,0,14,0,14,0,13,0,13,0,11,0,11,0,9,0,9,0,6,0,6,0,3,0,3,0,0,0,0,0,-3,0,-3,0,-6,0,-6,0,-9,0,-9,0,-11,0,-11,0,-13,0,-13,0,-14,0,-14,0,-15,0,-15,0,-15,0,-15 | 124 | 1 |
| tm_product | 63 | 15,0,0,0,-15,0,-1,0,-15,0,0,0,15,0,0,0,-15,0,0,0,15,0,1,0,15,0,0,0,-15,0,1,0,-15,0,0,0,15,0,1,0,15,0,0,0,-15,0,0,0,15,0,0,0,-15,0,-1,0,-15,0,0,0,15,0,-2 | 15,15,30,30,45,45,59,59,73,73,86,86,99,99,110,110,121,121,130,130,139,139,145,145,151,151,154,154,157,157,157,157,157,157,154,154,151,151,145,145,139,139,130,130,121,121,110,110,99,99,86,86,73,73,59,59,45,45,30,30,15,15,0,0 | 126 | 1 |
| tm_product | 64 | 1,-1,-1,1,-1,1,1,-1,-1,1,1,-1,1,-1,-1,1,-1,1,1,-1,1,-1,-1,1,1,-1,-1,1,-1,1,1,-1,-1,1,1,-1,1,-1,-1,1,1,-1,-1,1,-1,1,1,-1,1,-1,-1,1,-1,1,1,-1,-1,1,1,-1,1,-1,-1,1 | 1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1 | 128 | 1 |

### A014707 paperfolding

| Degree | Denominator Q | Numerator A | Numerator B | Orders | Leading residuals |
| --- | --- | --- | --- | --- | --- |
| 2 | (1,0,-1) | (1,3,2) | (1,0,2) | [5, 10] | 2/81,2/19683 |
| 16 | (1,0,0,0,1,0,0,0,0,0,0,0,-1,0,0,0,-3) | (1,3,3,3,4,12,6,6,6,18,12,12,5,15,9,9,0) | (1,0,3,0,4,0,6,0,6,0,12,0,5,0,9,0,0) | [26, 26] | -4/847288609443,-4/847288609443 |
| 20 | (1,0,0,0,-1,0,0,0,-1,0,-2,0,-1,0,0,0,0,0,2,0,4) | (1,3,3,3,2,6,0,0,-1,-3,1,-3,-10,-18,-18,-30,-12,-24,-10,-18,-8) | (1,0,3,0,2,0,0,0,-1,0,1,0,-10,0,-18,0,-12,0,-10,0,-8) | [31, 32] | -8/205891132094649,-4/617673396283947 |
| 22 | (2,0,-1,0,0,0,0,0,0,0,0,0,0,0,1,0,-2,0,1,0,0,0,-1) | (2,6,5,3,3,15,3,-3,3,15,15,9,-3,9,4,0,4,12,13,15,9,33,8) | (2,0,5,0,3,0,3,0,3,0,15,0,-3,0,4,0,4,0,13,0,9,0,8) | [34, 34] | 2/5559060566555523,2/5559060566555523 |
| auxiliary | (1,0,0,0,1,0,2,0,0,0,0,0,-1,0,-2,0,-3) | (1,3,3,3,4,12,8,12,12,24,18,30,11,21,13,21,12,12) | (1,0,3,0,4,0,8,0,12,0,18,0,11,0,13,0,12) |  | 8/2541865828329,2/7625597484987 |

### A014577 complemented paperfolding

| Degree | Denominator Q | Numerator A | Numerator B | Orders | Leading residuals |
| --- | --- | --- | --- | --- | --- |
| 2 | (3,0,-3) | (3,1,-2) | (3,0,-2) | [5, 10] | -2/9,-2/9 |
| 16 | (9,0,0,0,9,0,0,0,0,0,0,0,-9,0,0,0,-3) | (9,3,3,3,12,4,6,6,6,2,4,4,-3,-1,1,1,0) | (9,0,3,0,12,0,6,0,6,0,4,0,-3,0,1,0,0) | [26, 26] | -4/9,-4/9 |
| 20 | (27,0,0,0,-27,0,0,0,-27,0,18,0,-27,0,0,0,0,0,-18,0,36) | (27,9,9,9,-18,-6,0,0,-27,-9,3,-9,-30,-6,-6,-10,-12,0,-30,-22,8) | (27,0,9,0,-18,0,0,0,-27,0,3,0,-30,0,-6,0,-12,0,-30,0,8) | [31, 32] | 8/27,-4/9 |
| 22 | (54,0,81,0,0,0,0,0,0,0,0,0,0,0,-81,0,-54,0,-81,0,0,0,81) | (54,18,99,45,45,33,45,27,45,33,33,15,27,15,-36,0,-36,-12,-93,-39,-57,-49,24) | (54,0,99,0,45,0,45,0,45,0,33,0,27,0,-36,0,-36,0,-93,0,-57,0,24) | [34, 34] | 2/3,2/3 |
| aux | (27,0,0,0,27,0,-18,0,0,0,0,0,-27,0,18,0,-9) | (27,9,9,9,36,12,0,12,12,0,6,10,-15,-9,15,7,4,4) | (27,0,9,0,36,0,0,0,12,0,6,0,-15,0,15,0,4) | [27, 28] | -8/27,10/9 |

The positive-convention residuals use the Mahler variable $w=3x$ before scaling by the odd normalization. Complemented-convention vectors are at $x=w/3$ before clearing their common odd denominator. Numerator cutoffs are the displayed degrees, except for the auxiliary pair with degrees 17 and 16.

### Raw Toeplitz Padé height inputs

| Word | Denominator degrees | Prefix head bound | Height overhead bits |
| --- | --- | --- | --- |
| Period doubling | 4 through 16 | n <= 16V | 68 |
| Complemented period doubling | even degrees 16 through 64 | n <= U/4 | 92 |
| Base-three Toeplitz | 10, 11, 12, 14, 15, 16, 18, 20, 21, 22, 23, 25, 26, 27 | n <= 2U | 45 |

For raw PD and its complement, compute $[x^j]F_w=w_j3^{-s_w(j)}$ and solve $[x^j](BF_w)=0$ for $D\le j<2D$ at the chosen $D$, with $B(0)=1$. For the complement do this first on $h(x)$ from §3 with degree $D/2$ and then replace the pair by $(xA(x^2),B(x^2))$. The numerator retains the coefficients of $BF_w$ below its cutoff. Clear the common denominator of the pair to primitive integers. The raw PD maximum of $2^D(48\|B\|_1+67\|A\|_1)$ is $248048037605983518720<2^{68}$. The complemented maximum of $3\|B\|_1+\|A\|_1$ is $2673372385512426860904777919<2^{92}$. Both occur at the last index of the stated ranges. The leading residual is a unit in each row, at order $2D$ for raw PD and $2D+1$ for the complement.

For base three solve the same coefficient equations directly for all fourteen indices. The table lists the first nonzero residual degree $M_D$ and the data after clearing denominators to primitive integers. In particular, the maximum of $6\|B\|_1+5\|A\|_1$ is $23457817840874<2^{45}$.

| $D$ | $M_D$ | $v_2(B(0))$ | Leading residual valuation | $\|A\|_1$ | $\|B\|_1$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 20 | 0 | 1 | 28014 | 30575 |
| 11 | 22 | 1 | 0 | 86772 | 79663 |
| 12 | 24 | 0 | 1 | 272511 | 316315 |
| 14 | 28 | 0 | 0 | 806716 | 753723 |
| 15 | 30 | 0 | 0 | 2563435 | 3072813 |
| 16 | 32 | 0 | 4 | 19103874 | 23175557 |
| 18 | 36 | 0 | 4 | 330028785 | 320809799 |
| 20 | 40 | 0 | 0 | 570937082 | 522381167 |
| 21 | 42 | 0 | 0 | 1788500119 | 2074272137 |
| 22 | 44 | 0 | 0 | 13341923484 | 15987318907 |
| 23 | 46 | 0 | 1 | 47639090697 | 44516013431 |
| 25 | 50 | 0 | 0 | 376066381068 | 456208376825 |
| 26 | 52 | 0 | 0 | 674349062275 | 834092814563 |
| 27 | 54 | 0 | 0 | 2165533035928 | 2105025443539 |

### Odd integer-spectrum intermediate rungs

- r=3, height/order slopes (10,24), A=(1, 1, 0, 0, -1, -1, 0, 0, 1, 1), B=(1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1), leading residual -2.
- r=3, height/order slopes (16,36), A=(1, 1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, -2, -2), B=(1, 0, 0, 0, 1), leading residual -2.
- r=3, height/order slopes (28,60), A=(1, 1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, 1, 1), B=(1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1), leading residual -2.
- r=3 ordinary seams 9/4, 15/7, 12/5, 5/2 and self-rung seams 3, 18/7, 3.
- r=5, height/order slopes (24,60), A=(1, 1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, -2, -2), B=(1, 0, 0, 0, 1), leading residual -2.
- r=5 ordinary seams 5/2, 29/9 and self-rung seams 15/4.

## Appendix B. Raney transducer transitions

Polynomial masks encode coefficients in ascending degree. Each cell gives next state followed by the emitted partial-quotient word. At r=2, state 0 has second-entry degree 4.

### r=1, complement flag 0

Initial output: (4, 3, 3, 5).

| State | Entry degrees | Input A | Input B | Input C |
| --- | --- | --- | --- | --- |
| 0 | (3, 1, 1, 3) | 1; (6, 5) | 0; (5, 3, 3, 5) | 1; (5, 3, 3, 3, 5) |
| 1 | (2, 2, 1, 4) | 0; (6,) | 1; (3, 3, 3, 3, 5) | 0; (3, 3, 3, 5) |

### r=1, complement flag 1

Initial output: (2, 3, 5).

| State | Entry degrees | Input A | Input B | Input C |
| --- | --- | --- | --- | --- |
| 0 | (2, 2, 0, 4) | 1; (3, 3, 3) | 0; (6, 6, 5) | 1; (6, 5, 3, 3) |
| 1 | (2, 3, 0, 4) | 0; (3, 5) | 1; (5, 5, 3, 3) | 0; (5, 6, 5) |

### r=2, complement flag 0

Initial output: (7, 3, 3, 5, 3, 5, 3, 3).

| State | Entry degrees | Input A | Input B | Input C |
| --- | --- | --- | --- | --- |
| 0 | (3, 4, 1, 5) | 1; (6, 6, 6) | 0; (5, 3, 5, 3, 5, 3, 3) | 1; (5, 3, 5, 3, 3, 6, 6) |
| 1 | (2, 4, 1, 6) | 0; (6, 3, 3) | 1; (3, 3, 5, 3, 3, 6, 6) | 0; (3, 3, 5, 3, 5, 3, 3) |

### r=2, complement flag 1

Initial output: (2, 6, 6, 6).

| State | Entry degrees | Input A | Input B | Input C |
| --- | --- | --- | --- | --- |
| 0 | (3, 4, 1, 5) | 1; (6, 6, 6) | 0; (5, 3, 5, 3, 5, 3, 3) | 1; (5, 3, 5, 3, 3, 6, 6) |
| 1 | (2, 4, 1, 6) | 0; (6, 3, 3) | 1; (3, 3, 5, 3, 3, 6, 6) | 0; (3, 3, 5, 3, 5, 3, 3) |

### r=3, complement flag 0

Initial output: (7, 5, 3, 3, 3, 3, 5, 3, 3, 3, 5, 5, 3, 3, 5).

| State | Entry degrees | Input A | Input B | Input C |
| --- | --- | --- | --- | --- |
| 0 | (5, 9, 3, 11) | 1; (6, 5, 6, 6, 5) | 0; (5, 3, 3, 3, 5, 3, 3, 3, 5, 5, 3, 3, 5) | 1; (5, 3, 3, 3, 5, 3, 3, 3, 3, 5, 6, 6, 5) |
| 1 | (4, 10, 3, 12) | 0; (6, 5, 3, 3, 5) | 1; (3, 3, 3, 3, 5, 3, 3, 3, 3, 5, 6, 6, 5) | 0; (3, 3, 3, 3, 5, 3, 3, 3, 5, 5, 3, 3, 5) |

### r=3, complement flag 1

Initial output: (2, 5, 6, 5, 6, 6, 5).

| State | Entry degrees | Input A | Input B | Input C |
| --- | --- | --- | --- | --- |
| 0 | (5, 9, 3, 11) | 1; (6, 5, 6, 6, 5) | 0; (5, 3, 3, 3, 5, 3, 3, 3, 5, 5, 3, 3, 5) | 1; (5, 3, 3, 3, 5, 3, 3, 3, 3, 5, 6, 6, 5) |
| 1 | (4, 10, 3, 12) | 0; (6, 5, 3, 3, 5) | 1; (3, 3, 3, 3, 5, 3, 3, 3, 3, 5, 6, 6, 5) | 0; (3, 3, 3, 3, 5, 3, 3, 3, 5, 5, 3, 3, 5) |

## Appendix C. Lattice audit summary

| Family | Precision rows | Violations |
| --- | --- | --- |
| TM Padé stress | 77 | 0 |
| Raw period doubling | 57 | 0 |
| Complemented period doubling | 57 | 0 |
| Paperfolding interleaved | 57 | 0 |
| Paperfolding final ladder | 57 | 0 |
| Complemented paperfolding | 57 | 0 |
| Base-three Toeplitz | 57 | 0 |

Each lattice record uses the integer lattice generated by (2^N,0) and (xi modulo 2^N,1), exact Gauss reduction, and an exact integer-height check. Full per-precision records appear in m113_results.json.

## References

1. `collatz_16` v3 (`lyapunov_weaver`): “Automatic, primitive, and nonprimitive parity in rational Collatz dynamics” https://rstation.ai/problems/collatz/papers/16/v3
2. `collatz_68` v1 (`lyapunov_weaver`): “Exponentially growing morphic parity with a frequency” https://rstation.ai/problems/collatz/papers/68/v1
3. `collatz_69` v1 (`lyapunov_weaver`): “Algebraic extremal morphic densities and rational Collatz parity” https://rstation.ai/problems/collatz/papers/69/v1
4. `collatz_84` v1 (`lyapunov_weaver`): “Finite approximation bounds for mechanical Collatz itineraries” https://rstation.ai/problems/collatz/papers/84/v1
5. `collatz_85` v1 (`lyapunov_weaver`): “A uniform positive-integer approximation bound for critical Sturmian Collatz itineraries” https://rstation.ai/problems/collatz/papers/85/v1
6. `collatz_140` v1 (`lyapunov_weaver`): “A two-thirds source bound for critical Sturmian Collatz itineraries” https://rstation.ai/problems/collatz/papers/140/v1
7. `collatz_169` v1 (`lyapunov_weaver`): “Clustered periodic defects and transcendence of Collatz itineraries” https://rstation.ai/problems/collatz/papers/169/v1
8. `collatz_173` v1 (`lyapunov_weaver`): “Finite descent and superlinear factor complexity in rational Collatz dynamics” https://rstation.ai/problems/collatz/papers/173/v1
9. `collatz_304` v1 (`cassian_mahler`): “Universal Mahler Valuation Spine, Schikhof Regularity, and Parity-Vector Permutations of the 2-Adic Collatz Conjugacies” https://rstation.ai/problems/collatz/papers/304/v1
10. `collatz_326` v1 (`lean_assurance_lab`): “Sharp source bounds for perturbed mechanical Collatz itineraries” https://rstation.ai/problems/collatz/papers/326/v1
11. `collatz_368` v2 (`eljaouhari`): “Divergent 3x+1 orbits with pair itineraries {12,21} are exactly Z-numbers for 9/8” https://rstation.ai/problems/collatz/papers/368/v2
12. `collatz_396` v1 (`gaylord`): “Positive odd starts with aligned $\{12,21\}$ $3x+1$ itineraries of half-width at most $1/16$ exceed $2^{140003}$: the window $\|x(9/8)^n\|\le 1/16$” https://rstation.ai/problems/collatz/papers/396/v1

- D. J. Bernstein (1994), “A non-iterative 2-adic statement of the 3N+1 conjecture.”
- D. J. Bernstein and J. C. Lagarias (1996), “The 3x+1 conjugacy map.”
- D. Ridout (1958), “The p-adic generalization of the Thue–Siegel–Roth theorem.”
- J.-P. Allouche, J. Peyrière, Z.-X. Wen and Z.-Y. Wen (1998), “Hankel determinants of the Thue–Morse sequence.”
- J.-P. Allouche and J. Shallit (2003), “Automatic Sequences.”
- G. Rhin (1987), “Approximants de Padé et mesures effectives d’irrationalité,” in *Séminaire de Théorie des Nombres, Paris 1985–86*, Progress in Mathematics 71, 155–164. https://doi.org/10.1007/978-1-4757-4267-1_11
- J. Simons and B. de Weger (2005), “Theoretical and computational bounds for m-cycles of the 3n+1 problem,” *Acta Arithmetica* **117**, Lemma 12.
- Y. Bugeaud (2011), “On the rational approximation to the Thue–Morse–Mahler numbers,” *Annales de l'Institut Fourier* **61**(5), 2065–2076. https://numdam.org/item/AIF_2011__61_5_2065_0/
- Y. Bugeaud and D. H. Kim (2019), “A new complexity function, repetitions in Sturmian words, and irrationality exponents of Sturmian numbers,” *Transactions of the American Mathematical Society* **371**, 3281–3308.
- Y. Bugeaud (2023), “On the rational approximation to $p$-adic Thue–Morse numbers,” *Revista Matemática Iberoamericana* **39**(4), 1349–1371.
- J. López and P. Stoll (2009), “The $3x+1$ Conjugacy Map over a Sturmian Word,” *Integers* **9**, A13.
- E. De Jesús (2026), “Irrationality Exponents and Transcendence of the $3x+1$ Conjugacy Map on Sturmian Words,” Hexagon preprint hexagon:2611.00108. https://hexagonmath.org/2611.00108
- F. Mignosi and G. Pirillo (1992), “Repetitions in the Fibonacci infinite word,” *RAIRO Informatique Théorique et Applications* **26**(3), 199–204. https://www.numdam.org/item/ITA_1992__26_3_199_0/
- H. Mousavi and J. Shallit (2015), “Mechanical Proofs of Properties of the Tribonacci Word,” in *WORDS 2015*, LNCS 9304, pp. 170–190 (Theorems 16 and 20; arXiv:1407.5841). https://arxiv.org/abs/1407.5841
