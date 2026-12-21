# Which powers can have small residuals in a Collatz wait word?

## 1. Two kinds of residual

In the coordinate $y=-x-1$ the two formal shortcut Collatz branches are $y\mapsto(y-1)/2$ and $y\mapsto3y/2$. A zero followed by $j$ ones gives the inverse
$$
                   f_j(y)=1+2(2/3)^j y .
$$
Use $I=(1,3/2)$ and a word $j_1,\ldots,j_N$ on $\{t,t+1\}$ with integral $t\ge5$. Suppose a dyadic rational $x$ of reduced denominator $2^d$ belongs to $f_{j_1}\circ\cdots\circ f_{j_N}(I)$. Set
$$
\begin{split}
 S_i&=\sum_{a=1}^i j_a,\qquad E_i=S_i+i,\qquad H_i=S_i\log_2 3,\\
 T_i&=3^{S_i}/2^{E_i},\qquad L_i=\sum_{a=0}^{i-1}1/T_a,\qquad
 X_i=T_i(x-L_i),\\
 E&=E_N,\qquad H=H_N,\qquad w=x-L_N .
\end{split}                                                     \tag{1}
$$
Each $f_j$ maps $I$ into $I$. Thus $X_i\in I$ and $X_i=f_{j_{i+1}}(X_{i+1})$ for $i<N$. Starting from an integer in this coordinate takes at least $d$ steps to prepare $x$, even with freely chosen branches. **Linear preparation** asks whether $Nt\ll d+1$ uniformly. A failure would give a sequence with $H\to\infty$ and $d=o(H)$. We call such a sequence cheap. It has $t=o(H)$ by $2^{-d}\le x-1<3(2/3)^t$, and $N\to\infty$.

All logs are in base two. Use absolute logarithmic height $h_{\rm abs}$, so for a rational in lowest terms this is the log of the maximum of the two absolute entries. A small rational has height $o(H)$ and a negligible denominator has log $o(H)$. We use $v_2(2)=1$ and $v_2(0)=+\infty$. Congruences of precision $P$ mean valuations of differences at least $P$. All sublinear allowances in tests over growing families are fixed in advance and uniform.

**Theorem 1 (scattered powers).** Write $a=2/3$,
$$
    F(Z)=\sum_{i=0}^{N-1}2^i Z^{S_i},\qquad
    R_{j,i}=T_i\big(x^j-[F^j]_{<S_i}(a)\big),                      \tag{2}
$$
where brackets keep degrees strictly below the cutoff. Then $R_{1,i}=X_i$. For the higher powers we use
$$
              R^*_{j,i}=2^{i-g_i}R_{j,i},\qquad
                         g_i=\lceil S_i/(t+1)\rceil .
$$
Fix $0<2\delta<c<1$. Suppose $J h_{\rm abs}(x)\le\delta H/4$ with $J\ge1$ integral. In **any** interval of $K$ integers in $[1,J]$, the number of $j$ satisfying
$$
       |R^*_{j,i}-u|\le2^{-\delta H}
       \quad\text{for some }i\text{ with }S_i+g_i\ge cH
       \text{ and some small rational }u                           \tag{3}
$$
is $O_\delta(K^{1-\gamma})$ with $\gamma\ge2^{-O(\delta^{-5})}>0$. The same holds with $g_i=0$ throughout. On a cheap sequence the range $J$ can grow on the order of $H/(d+1)$. If $t\to\infty$ then $i-g_i=o(H)$, so (3) also holds using $R_{j,i}$ in the test, with the same bound on $J$.

The factor $2^{i-g_i}$ matters. In a product of terms of $F$, total wait length at least $S_i$ forces the sum of the indices to be at least $g_i$, which can be smaller than $i$. The proof works also at integer cutoffs between the $S_i$.

**The other powers.** The congruence for (2) compares $x^j$ and $L_N^j$. A second test takes powers of their original difference $w=x-L_N$. Indeed
$$
      v_2(X_i-T_i w)\ge0,\qquad v_2(w)=-d
$$
by the divisibility of the omitted terms and the nonintegrality of $x$. The corresponding congruences are for $3^{S_i}w^j$. At a single cut, the binomial theorem relates the two tests if one has *every* lower exponent and keeps the common precision. For example $\sum_{r=1}^j(-1)^{r+1}\binom jr x^{j-r}(x^r-L_N^r)=w^j$. Scattered exponents need a different argument.

Theorem 1 uses classical results only. The next two theorems are implications of the bounded-degree number-field abc inequality specified in §4. In both, an exponent is fixed before taking the limit in $E$. A good exponent has witnesses along the given sequence, with eventual bounds for that exponent. One may also pose the question on a common subsequence.

**Theorem 2 (free input).** Let positive integers $S,E$ tend to infinity with $S\log_2 3/E\to s\ge1$, $E\le S\log_2 3$ and $s$ finite. Allow an arbitrary varying $w\in\mathbb Q_2^\times$ with $v_2(w)=o(E)$. For $0<h<1$ call $j$ good if it admits rationals $U_j=U_{j,E}$ of negligible denominator with
$$
            v_2(U_j-3^S w^j)\ge E-o(E),\qquad
            \log_2|U_j|\le hE+o(E).                                \tag{4}
$$
On a fixed sequence the number of good exponents on any interval of $K$ positive integers is $O(K^{1-\gamma'})$ for some $\gamma'>0$, with constant allowed to depend on the sequence. Maximizing the good count in $[1,k]$ over sequences at fixed $s,h$ instead gives
$$
                        (h/s+o(1))k\quad (k\to\infty).
$$
For example $w=3^{-\lfloor S/k\rfloor}$ makes a whole terminal interval good with integral $U_j$.

**Theorem 3 (input from the word).** In (1) use a cheap sequence. In (4) take $S=S_N$ and require **dyadic** $U_j$ of negligible denominator. There is a constant $K_0=K_0(h)$ with the following properties for every fixed positive integer $m$.

* If $\max_i|E_i/E-S_i/S_N|\to0$, the entire interval $[m,m+K_0]$ cannot be good. This includes all cheap sequences with $t\to\infty$.
* Under arbitrary switching, $[m,m+K_0+\lceil m/10\rceil]$ cannot all be good.
* Under arbitrary switching one can select a prefix containing a positive fraction of the waits, after subselection, at which $[m,m+K_0]$ cannot all be good. The prefix may depend on $m,h$. Use its cut in (4).

Thus the example realizing the large fraction in Theorem 2 is incompatible with the word under the proportionality hypothesis. This distinction uses all three places. We do not know how to force any of the forbidden collections of small values from a cheap start.

**Background and proof plan.** [391 §§2–4](https://rstation.ai/problems/collatz/papers/391/v1) proves linear preparation in a large-wait range. [394 §5](https://rstation.ai/problems/collatz/papers/394/v1) limits the total weight of exceptional base lengths with the pattern fixed. [397 §3](https://rstation.ai/problems/collatz/papers/397/v1) and [404 §§3–6](https://rstation.ai/problems/collatz/papers/404/v1) study contact polynomials and their specialization. [411 §4](https://rstation.ai/problems/collatz/papers/411/v1) and [413 §§3–4](https://rstation.ai/problems/collatz/papers/413/v1) use templates and rank among long pieces. [415 §3](https://rstation.ai/problems/collatz/papers/415/v1) treats rounding and observations at specified positions. Here we vary the **power** of one input. The determinants of [396 §5](https://rstation.ai/problems/collatz/papers/396/v1), [410 §§2–3](https://rstation.ai/problems/collatz/papers/410/v1) and [417 §§3–5](https://rstation.ai/problems/collatz/papers/417/v1) involve recurrences along trajectories. Our matrices use sums of exponents which need not be consecutive. The short interval estimates of [1] count modular products and do not impose these simultaneous approximations for one specified input.

Section 2 recovers commuting matrices with a bound on the **sum** of the heights of their eigenvalues in each diagonal position. Section 3 uses the prescribed constant in the first test to rule out a large cube of exponents and proves Theorem 1. Sections 4–5 show why all large cubes for (4) must lie in one interval and prove Theorem 2. Sections 6–7 use interpolation at the algebraic conjugates to recover a rational with no other denominator primes. Testing it at an earlier cut proves Theorem 3.

## 2. Commuting matrices with a total height bound

By a cube we mean a family indexed by all subsets of a finite list of directions. Different subsets may give the same value. The matrices below are obtained by putting disjoint groups of directions on the row and column sides. The connection with commuting matrices is familiar in tensor problems, for instance [2]. We need the following arithmetic form.

**Lemma 4.** Write $W_T$ for rational numbers indexed by subsets of $n$ directions. Assume they have a common denominator of log size $o(E)$ and magnitudes at most $2^{E+o(E)}$ as $E\to\infty$. Suppose all matrices
$$
                    (W_{b\cup c})_{b\subset I,\ c\subset J},\qquad I\cap J=\varnothing
$$
have rank at most $r\ge1$, fixed. Given $l\ge1$ and $n\ge rl$, after setting some directions to zero we either get the zero array or retain at least $l$ directions with a representation
$$
        W_T=u^{\mathsf T}M_T v,\qquad M_T=\prod_{i\in T}M_i,
        \qquad M_i M_j=M_j M_i.                                  \tag{5}
$$
Here the $M_i$ are rational matrices of one size $b$ with $1\le b\le r$. In **each** diagonal position of a common triangularization their eigenvalues $\lambda_i$ satisfy
$$
                        \sum_i h_{\rm abs}(\lambda_i)\le bE+o(E)
$$
for absolute logarithmic height in base two. This is a bound on a sum, uniform in the fixed number of directions.

**A full minor.** Use induction, rank zero being trivial. Restrict to the first $(r-1)l$ directions. If the rank bound there drops, use induction. Otherwise fix a nonsingular $r$-rowed square submatrix $B$ with row and column indices in these directions. For a subset $T$ of the remaining directions let $B_T$ add $T$ to the subscript of each entry of $B$.

For disjoint $T,U$, the block matrix with rows $(B,B_U)$ and $(B_T,B_{T\cup U})$ has rank at most $r$ by adjoining $T$ on the row side and $U$ on the column side. Thus $B_{T\cup U}=B_T B^{-1}B_U$. This proves the product and commutation rules for $M_T=B_T B^{-1}$. To recover $W_T$, let $a$ be the empty column on the chosen rows and $b_0^{\mathsf T}$ the empty row on the chosen columns. Bordering with the empty row first gives the row $(W_{c\cup T})_c=b_0^{\mathsf T} B^{-1} B_T$ on the chosen columns. Bordering with row $T$ and the empty column now gives
$$
                       W_T=b_0^{\mathsf T}B^{-1}M_T a .
$$

**The eigenvalues.** Triangularize the commuting matrices together over a number field by taking a common eigenvector and proceeding on the quotient. Clear the denominators of all $B_T$ by one factor of negligible log size. Every eigenvalue of $M_T$ is a root of $\det(ZB-B_T)$ with the same nonzero leading coefficient $b_*=\det B$ for all $T$ and integral coefficients of magnitude at most $2^{rE+o(E)}$. The local positive log of a root is at most $-\log_2|b_*|_v$ at finite places and $rE-\log_2|b_*|+o(E)$ at infinity by the polynomial root bound. In one diagonal position and at one place take $T$ to consist of all indices with $|\lambda_i|_v>1$. Their product is an eigenvalue of $M_T$. Thus the **sum** of the local positive logs satisfies this same bound. Sum with normalized local weights and use the product formula for $b_*$. This proves the claim with $b=r$ in this branch.

## 3. The effect of a prescribed constant

**Lemma 5.** Let $A=3^S$ with $E\le S\log_2 3=O(E)$ as $E\to\infty$. Fix $0\le h<1$. For some fixed $n=n(h)$ there cannot be rationals $U_T$, one for each subset of $n$ directions, of common denominator of log size $o(E)$ and $|U_T|\le 2^{hE}$, with
$$
       U_T\equiv A+Y\prod_{i\in T}t_i\pmod{2^{E-o(E)}},
       \qquad v_2(t_i)\ge-o(E),\quad v_2(t_i-1)=o(E).            \tag{6}
$$
The congruence means a valuation bound. The $t_i,Y$ can vary arbitrarily in $\mathbb Q_2$. The same conclusion holds with $DA$ in place of $A$ if $D$ is a positive integer with $\log_2 D\le bE$ and $h+b<1$, with $n$ allowed to depend on this margin too.

**Proof.** Take one difference to remove the constant. Each entry of the resulting $W$ is congruent to $Y'$ times the corresponding product, with $Y'$ equal to $Y$ times a factor of valuation $o(E)$. Also $v_2(Y)\ge-o(E)$ by the empty subset. On disjoint sets of directions every $q$-rowed minor has valuation at least $(q-1)E-o(E)$ by expanding around a rank-one matrix. Its magnitude is at most $2^{qhE+o(E)}$ with negligible denominator. Take the least integer $q>1/(1-h)$ and write $r=q-1$. Thus Lemma 4 applies.

Use $0<\epsilon=(1-h-b)/4$ with $b=0$ if $D=1$. We will use $n=1+rl$, with $l=2r+\lceil 4r^3/\epsilon\rceil$, so $n\ll(1-h-b)^{-5}$. After (5), if $M_i-1$ is singular take a difference in direction $i$, deleting that direction. This replaces $v$ by $(M_i-1)v$ in the invariant subspace $\operatorname{im}(M_i-1)$, lowering the dimension. Repeat at most $r$ times. For the diagonal sum bound after restriction, use a basis respecting the nested invariant spaces and triangularize on the successive quotients. Each surviving position still has sum at most $rE+o(E)$ over the remaining directions. All differences taken multiply $Y'$ by factors of valuation $o(E)$.

**A short integer relation.** On this final array we find $\sum c_T W_T=0$ with integral coefficients of log size at most $\epsilon E$ and nonzero sum $C$. On a zero array take the empty entry. Otherwise let $a\le r$ be the final dimension. For $j=1,\ldots,a$ choose distinct unused directions $i_j$ so that diagonal entry $\lambda_j$ at position $j$ in $M_{i_j}$ has height at most $\epsilon E/(2r^2)$. This is possible by the sum bound and the choice of $l$. In the triangular basis,
$$
                    \prod_{j=1}^a\frac{M_{i_j}-\lambda_j}{1-\lambda_j}=0.
$$
From right to left each factor lowers the coordinate flag by one. The denominators are nonzero by construction.

The corresponding multilinear polynomial in scalar variables has value one at all ones. For $\gamma_j=1/(1-\lambda_j)$ let $a_j$ be the positive leading coefficient of its primitive integral minimal polynomial. The two coefficients in factor $j$ after scaling by $a_j$ are algebraic integers $a_j\gamma_j,a_j(1-\gamma_j)$. Each conjugate has magnitude at most $2^{r h_{\rm abs}(\lambda_j)+O_r(1)}$ by the Mahler measure formula and the height of $\gamma_j$. Take the trace of each coefficient of the scaled product down to the rationals from the field generated by the chosen eigenvalues, of degree at most $r^r$. The resulting integers satisfy the size bound, their sum is the field degree times $\prod a_j$, and the relation holds by (5) since the array is rational.

Use the original $U_T$ with all directions outside the relation set to zero and put $B=\sum c_T U_T$. The relation implies $Y'\sum c_T\prod_{i\in T}t_i\equiv0$ to precision $E-o(E)$. Dividing out the factors from differences gives
$$
         v_2(B-CDA)\ge E-o(E),\qquad |B|\le 2^{(h+\epsilon)E+o(E)}.
$$
The denominator of $B$ costs $o(E)$ and $0<|C|\le2^{\epsilon E+o(E)}$. The ratio $B/(CDA)$ is nonzero by the valuation and tends to zero. Clear the two coordinates to integers using one multiplier of log size $o(E)$. Apply the Subspace Theorem [3, Theorem 2.3] with the two coordinate forms on $CDA,B$ at infinity and three, and the forms giving $CDA,B-CDA$ at two, all scaled by that same multiplier. The sum of local log sizes is at most $(h+b+2\epsilon-1)E+o(E)$ since the power of three cancels. The log of the maximum of the two absolute integer coordinates is $O(E)$, so the product of the six absolute values is below a fixed negative power of that maximum. The integer vectors must lie on finitely many rational lines. This contradicts the nonzero ratio tending to zero.

**Lemma 6.** Let $H\to\infty$, $0<2\delta<c<1$. For this lemma $E_i,S_i$ can be any positive integer pairs with
$$
           cH\le E_i\le S_i\log_2 3\le H
$$
and one nonzero rational $x$ and $z\in 2\mathbb Z_2$ common to them. Let an integer $J\ge1$ satisfy $J h_{\rm abs}(x)\le\delta H/4$. A positive integer $j\le J$ qualifies if at **some** cut there are a rational $R$ and a small rational $u$ with
$$
 \begin{split}
      v_2\big(2^{E_i}R-3^{S_i}x^j(1-z^j)\big)&\ge E_i-o(H),\\
                             |R-u|&\le 2^{-\delta H}.
 \end{split}                                                        \tag{7}
$$
Require the denominator of $R$ away from two to have logarithm $o(H)$ and $h_{\rm abs}(u)=o(H)$, with uniform bounds on these and the precision loss fixed in advance. The number qualifying in **any** interval of $K$ integers in $[1,J]$ is
$$
                         O_\delta(K^{1-\gamma}),\qquad
                  \gamma\ge 2^{-O(\delta^{-5})}>0.                   \tag{8}
$$
The same conclusion holds for $z\in\mathbb Z_2$ if $v_2(z^a-1)=o(H)$ uniformly for $1\le a\le J$.

**Proof.** Split $E_i/H$ and $S_i\log_2(3)/H$ into bins of width $\delta/8$. In a single pair of bins the qualifying set contains no cube
$$
           m+\sum_{a\in T}d_a,\qquad T\subseteq\{1,\ldots,n\},
                \qquad m,d_a\text{ positive integers},
$$
with $n=O(\delta^{-5})$ sufficiently large. The steps can vary with the input and subset sums may coincide. Indeed if such cubes exist along a sequence choose witnesses and take $E=\min E_i$, $S=\max S_i$ among them. Put $D=|\operatorname{num} x|^J$ in reduced form and for the exponent indexed by $T$ use
$$
           U_T=3^{S-S_i}D x^{-j} 2^{E_i}(R-u).
$$
The factor $D x^{-j}$ is an integer of log size at most $\delta H/4$. The congruence gives
$$
             U_T\equiv D3^S(1-z^m\prod_{a\in T}z^{d_a})
                                      \pmod{2^{E-o(E)}} .
$$
This ensures integrality at two and the other denominator costs are negligible. The log size is at most $E-\delta H/2$ including the two bin widths. Apply Lemma 5 with $Y=-D3^S z^m$, $t_a=z^{d_a}$. Pass to a limit of $H/E$ and allow slack in $h,b$. The margin $1-h-b$ can be at least $\delta/8$. This proves the exclusion.

For completeness we give the elementary counting step (compare [4]). For a set avoiding these $n$-direction cubes let $f_n(K)$ denote the maximal size in a length $K$ interval. Then $f_1=1$ and $\binom{f_n(K)}2\le(K-1) f_{n-1}(K)$ by intersecting with the translate by each positive difference. Induction gives $f_n(K)\le 4 K^{1-2^{1-n}}$. Sum over the bounded number of bin pairs.

**Proof of Theorem 1.** Take $z=F(a)/x$ in $\mathbb Q_2$. Since $F(a)$ is integral at two and $x$ has a pole there, $z\in2\mathbb Z_2$. In Lemma 6 take the parameters of the cut to be $S_i+g_i,S_i$ in place of $E_i,S_i$. The bound $S_i+g_i\le H_i$ holds for large $H$ at the cuts of interest. Use
$$
             2^{S_i+g_i}R^*_{j,i}
                     =3^{S_i}\big(x^j-[F^j]_{<S_i}(a)\big).
$$
This is dyadic. Every discarded monomial of $F^j$ has total wait length at least $S_i$ and sum of indices at least $g_i$, giving the claimed congruence (7) with no precision loss. The proof for $g_i=0$ uses just the total wait length. Finally if $t\to\infty$, $i-g_i=o(H)$, so multiplication by $2^{i-g_i}$ preserves small height and costs $o(H)$ in log accuracy. The log bound in the bin argument is then $E-\delta H/2+o(H)$, which still leaves the claimed margin with the original $J$. This proves all assertions.

A useful feature of the argument is that the steps of a cube in Lemma 6 can grow with $H$. The remaining sections use only fixed exponents.

## 4. Arithmetic input for the pure powers

We make the dependency of Theorems 2 and 3 explicit. We use the following bounded-degree number-field abc inequality [5], with the verification report [6]. With the conventions below, for each degree bound $d$ and $\epsilon>0$,
$$
       h_{\rm abs}(x)\le (1+\epsilon)
                \left(\operatorname{rad}_K(x:1-x:1)+\Delta_K\right)
                  +O_{d,\epsilon}(1)
$$
for every number field $K$ of degree at most $d$ and $x\in K$ different from zero and one. The radical counts the prime ideals where $x$ or $1-x$ has nonzero order, each once with weight $\log_2 N\mathfrak p/[K:\mathbb Q]$. The needed uniformity includes the field. No estimate on the size of the constant is used.

Use absolute log heights in base two, normalized by the field degree. At a finite place $v$ over $p$ use $v_v(p)=1$, with mass $a_v=[K_v:\mathbb Q_p]/[K:\mathbb Q]$. Write $R(x)$ for the sum of $\log_2 N\mathfrak p/[K:\mathbb Q]$ at nonzero orders of $x$ and $\Delta_K$ for the log root discriminant. In varying fields of bounded degree, if $x\ne0,1$ and $h_{\rm abs}(x)=O(E)$, then for any selection $G$ of places above two,
$$
            \sum_{v\in G} a_v v_v^+(x-1)
                     \le R(x)+\Delta_K+o(E).                       \tag{9}
$$
The poles of $x-1$ are already counted in $R(x)$. Its positive orders contribute at most $h_{\rm abs}(x-1)$ minus the displayed sum plus one to the truncated count, since all primes above two cost at most one after truncation. Use $h_{\rm abs}(x-1)\le h_{\rm abs}(x)+1$. Rearranging the stated inequality adds at most $\epsilon h_{\rm abs}(x)/(1+\epsilon)+O_{d,\epsilon}(1)$ to the right side before taking limits. Send the error parameter to zero **after** taking the scale limit. Each comparison will involve fixed exponents, even if large. In particular $R(x^d)=R(x)$ for $d\ne0$. A field generated by boundedly many elements of bounded degrees and heights at most $\eta E$ has $\Delta_K=O(\eta E+1)$ with constants depending only on those bounds. Take a primitive element by a bounded integral linear combination separating the embeddings, multiply by the leading coefficient of its primitive minimal polynomial to make it integral, and bound its polynomial discriminant by the conjugate sizes. This also applies to a field of bounded degree generated by many such elements, by retaining only generators that raise the degree.

## 5. All large cubes lie at one scale

**Lemma 7.** Assume the hypotheses and notation of Theorem 2 and put $A=3^S$. Fix $0<\epsilon<1-h$. There is an $n=n(h,\epsilon)$ such that **all** cubes of good exponents
$$
                     m+\sum_{i\in T}d_i,\qquad T\subseteq [n]
$$
with positive integral $m,d_i$ lie in one interval
$$
                     s-h-\epsilon\ \le\ j\Gamma\ \le\ s+\epsilon    \tag{10}
$$
for some $\Gamma>0$ depending on the sequence. The dimension is uniform. The exponents of each cube must be fixed before passing to the limit. Coinciding subset sums are allowed.

**Small simultaneous eigenvalues.** Put $\delta=1-h$, $r=\lfloor1/\delta\rfloor$. In the proof, constants multiplying $\eta E$ depend only on $r$. Choose $\eta>0$ sufficiently small in terms of $h,\epsilon$. It suffices to prove the inequalities at the two endpoints of a cube. Call the endpoint $j$ and use all positive steps there for the lower endpoint, all negative steps for the upper one. Apply Lemma 4 to $W_T=U_{j+\sum_{i\in T}d_i}$. All the ranks are at most $r$ directly by the minor estimate in Lemma 5 before any differencing, with congruence to $Aw^j\prod t_i$, $t_i=w^{d_i}$. The empty entry is nonzero. By choosing $l$ and then $n$ sufficiently large we may retain as many directions as requested in terms of $r$ on which every eigenvalue has height at most $\eta E$. Indeed we lose at most $O_r(1/\eta)$ directions by Lemma 4.

Use the matrices in its proof of size $b$, so $M_i=B_i B^{-1}$ where $B_i$ adds direction $i$ to the subscripts. The eigenvalues lie together in a Galois field $K$ of degree at most $r!$. In fact the joint diagonal tuples are permuted by Galois by unique factorization of $\det(Z-\sum y_i M_i)$ in independent variables. Their coordinates generate the field, so the action on the tuples is faithful. Only retained matrices are needed. At every place above two,
$$
       v_v(\det(M_i-t_i))\ \ge\ b E-b h E-o(E).
$$
Indeed $B_i-t_i B$ has all entries divisible to precision $E-o(E)$ and $v_2(\det B)\le bhE+o(E)$ by its real size and denominator. Thus some eigenvalue is within valuation distance $v_v(t_i-\alpha_{i,v})\ge\delta E-o(E)$. This eigenvalue is nonzero, since $v_2(t_i)=o(E)$. Distinct eigenvalues are separated in valuation by $O_r(\eta E+1)$ by their heights and bounded degree.

Fix embeddings in $\overline{\mathbb Q}_2$ for the comparisons. Denote the approximant there by $\alpha_i$. For **any two** retained choices, including from separate cubes, eventually
$$
                            \alpha_i^{d_k}=\alpha_k^{d_i}.          \tag{11}
$$
Their quotient differs from one to precision $\delta E-o(E)$ at the distinguished place, by comparison with $w^{d_i d_k}$, since all valuations of the factors at this place are $o(E)$ and the powers are fixed. If unequal, use (9) there on the compositum. The mass is bounded below in terms of $r$, while the radical and log root discriminant cost $O_r(\eta E+1)$, since $R(y)\le2h_{\rm abs}(y)$ and taking powers adds no primes. This proves (11).

**A linear combination with full precision.** By pigeonholing, retain directions with the same set $G$ of places above two selecting $\alpha_i$, including the distinguished place. We need only $(r!+1)q+1$ such directions, with $q=\lceil 2/\delta\rceil$. Call one of them direction $1$ and put $u=t_1/\alpha_1-1$. At every $v\in G$ all $t_i/\alpha_i$ are near one and through order $q-1$ equal the binomial series
$$
                       t_i/\alpha_i=(1+u)^{d_i/d_1}.
$$
Here equality through that order means valuation error at least $q\delta E-o(E)$. By (11) the $d_1$-th powers agree, and the omitted binomial terms have this precision for fixed rational exponents. Equivalently raise a truncated series to the fixed integer power, clearing inverses, and divide out the difference quotient near one of valuation $v_2(d_1)$.

Use separate groups of $q$ directions for each $v\notin G$ over two. Form the multilinear polynomial
$$
             H_0(X)=\prod_{v\notin G,\ v\mid 2}
                  \prod_{i\ {\rm in\ its\ group}}
                          \frac{X_i-\alpha_{i,v}}{\alpha_i-\alpha_{i,v}}.
$$
Its coefficients have height $O_r(\eta E)+o(E)$. At each such $v$, $H_0(t)$ has valuation at least $q\delta E-O_r(\eta E)-o(E)$, by its own group and the height bounds. At the places in $G$ substitute $X_i=\alpha_i(1+u)^{d_i/d_1}$ formally. The constant term is one. Multiply $H_0$ by a polynomial on the remaining directions so that under this substitution the product $H$ agrees with $(1+u)^{-j/d_1}$ through order $q-1$. For this take a linear combination of $q$ products of $X_i/\alpha_i$, one empty and the others successive prefixes of $q-1$ new directions of the same sign. Their distinct prefix sums give distinct exponents, so the matrix of binomial coefficients through order $q-1$ is invertible by Vandermonde. Its entries and inverse have bounded heights for the fixed cube. The coefficients of $H$ still have heights at most $O_r(\eta E)+o(E)$ by inversion through a bounded order with constant term one. The constants in front of $\eta E$ are independent of the step sizes.

Write $H_T$ for the squarefree monomial coefficients and put $C=\sum H_T W_T$. Its archimedean log sizes are at most $(h+O_r(\eta))E+o(E)$, and the total of its finite pole costs is at most $O_r(\eta E)+o(E)$. At the places above two use $C\equiv A w^j H(t)$ to precision $(1-O_r(\eta))E-o(E)$. Away from $G$ this gives $C\equiv0$. On $G$ we have, to the same precision,
$$
                      C^{d_1}/(A^{d_1}\alpha_1^j)\equiv1.
$$
Indeed the left side is $(C/(Aw^j))^{d_1}(1+u)^j$ there. The factors being raised have valuation zero up to $o(E)$, so these fixed powers cost only $o(E)$ in precision. In particular $C\ne0$.

**Forcing equality.** Put $\mu=\sum_{v\in G}a_v$. The radical of $C$ is at most
$$
                        (h-1+\mu+O_r(\eta))E+o(E).
$$
The positive orders away from two cost at most the height minus the orders already accounted for on the complementary places of mass $1-\mu$. At two use the truncated cost and include negative orders elsewhere in the finite pole cost. Apply (9) on $G$ to the last quotient if it differs from one. Its radical costs at most this bound plus $O_r(\eta E)+o(E)$ from $\alpha_1$ and three. We obtain $\mu\le h-1+\mu+O_r(\eta)$ in the limit, which is impossible. Hence
$$
                           C^{d_1}=A^{d_1}\alpha_1^j.
$$
In particular $j h_{\rm abs}(\alpha_1)/|d_1|=h_{\rm abs}(C/A)$. The latter height is between $(s-h-O_r(\eta))E-o(E)$ and $(s+O_r(\eta))E+o(E)$. For the lower bound use the triangle inequality for heights. For the upper bound $C/A$ is small at every archimedean embedding, and the finite poles cost at most the logarithm of $A$ plus the pole cost of $C$.

If any such cube exists, take one reference endpoint and a subsequence on which $h_{\rm abs}(\alpha_1)/(|d_1|E)$ converges to $\Gamma>0$. This ratio agrees with every other fixed endpoint's ratio eventually along that subsequence by (11). All choices among a fixed cube's steps are finite, so the pairwise comparisons suffice. Taking $\eta$ small enough proves (10).

**Proof of Theorem 2.** Outside the bounded interval (10) the counting proof of Lemma 6 applies on each side of the interval, uniformly for fixed $h,\epsilon$. This gives the first assertion since the bounded interval can be absorbed in a sequence-dependent constant, say with $\epsilon=(1-h)/2$. For the second, its intersection with $[1,k]$ has length at most $k(h+2\epsilon)/(s+\epsilon)$. Add the uniform bound outside this interval. Take $k\to\infty$ and then $\epsilon\downarrow0$. For the lower bound take $w=3^{-\lfloor S/k\rfloor}$ and $U_j=3^S w^j$ on the terminal interval $1-h/s\le j/k\le1$. The limit in $E$ defining goodness is always taken **first**.

## 6. Excluding every other denominator prime

The preceding filter compares heights up to losses of order $\eta E$. Even a single uncontrolled denominator prime would spoil the integer argument below. The consecutive exponents and dyadic representatives in Theorem 3 let us remove this loss away from two and three.

**Lemma 8.** Use $E\to\infty$, $A=3^S$, $H=S\log_2 3$, $E\le H\le2E$, $v_2(w)=o(E)$. Fix $0<h<1$. There are constants $C,L_0,m_0$ depending only on $h$ with the following property. Fix integers $m\ge m_0$, $L\ge L_0$. Suppose every $j=m,\ldots,m+L$ admits a dyadic $U_j$ of negligible denominator with
$$
           v_2(U_j-Aw^j)\ge E-o(E),\qquad
                    \log_2|U_j|\le hE+o(E).
$$
Then, along a subsequence, there are rationals $B=B_E\in\mathbb Z[1/6]$, one for each input, satisfying
$$
 \begin{split}
      v_2(B-w)&\ge E/m-CE/m^2,\\
      -v_3(B)\log_2 3&\le H/(m+L)+CE/(m+L)^2,\\
      \log_2|B|&\le -(H-hE)/m+CE/m^2 .
 \end{split}                                                        \tag{12}
$$
The constants work simultaneously for all such fixed exponents. The onset may depend on them.

**One root.** Put $\delta=1-h$, $r=\lfloor1/\delta\rfloor$, $q=\lceil 2/\delta\rceil$. Choose $\eta>0$ sufficiently small in terms of $h$. Take $L_0$ large enough to apply the small eigenvalue construction in Lemma 7 at $m$ with unit steps and to have $L_0\ge rq$. Thus for a chosen embedding into $\overline{\mathbb Q}_2$ there is an $\alpha$ of degree $b\le r$, with
$$
             v_2(\alpha-w)\ge\delta E-o(E),\qquad
             h_{\rm abs}(\alpha)\le\eta E.
$$
Its $b$ conjugates $\alpha_i$ are distinct. In the chosen embedding the other conjugates differ from $\alpha$ at valuations bounded above by $O_h(\eta E+1)$ by the height bound. Use $K=\mathbb Q(\alpha)$.

**Interpolation.** At $j=m$ or $m+L$ use $bq$ consecutive indices starting at $a=m$ or $m+L-bq+1$ respectively. Let $\mathcal L_a$ act on polynomials of degree $<bq$ by $\mathcal L_a(X^i)=U_{a+i}$, extended linearly over the splitting field. Use the unique polynomial $H_{\alpha,j}$ of degree $<bq$ which agrees with $X^{j-a}(\alpha/X)^j$ through order $q-1$ at $\alpha$ and vanishes to order $q$ at every other conjugate. It has coefficients in $K$ by uniqueness. For $D=h_{\rm abs}(\alpha)+1$ their heights are at most $O_h(D)+o(E)$. Indeed multiply the Taylor polynomial at $\alpha$ of the specified function divided by $\prod_{\alpha_i\ne\alpha}(X-\alpha_i)^q$ by that product. Only bounded powers of roots, inverses and differences and the fixed binomial coefficients occur, since $0\le j-a<bq$. The $o(E)$ allows constants depending on the fixed indices.

Write $C_j=\mathcal L_a(H_{\alpha,j})$. Its archimedean logs are at most $hE+O_h(D)+o(E)$ and its total finite pole cost is at most $O_h(D)+o(E)$. At two the approximations give
$$
        C_j\equiv A\alpha^j \text{ at the chosen embedding},\qquad
        C_j\equiv0\text{ at all other embeddings}
$$
to precision $E-O_h(D)-o(E)$. Indeed substitute $Aw^a H_{\alpha,j}(w)$ at the chosen embedding. The Taylor error has the required order because $q\delta\ge2$ and $v_2(\alpha)=o(E)$. For every other embedding the transformed polynomial has a zero of order $q$ at the original close root. The chosen embedding corresponds to a degree-one place over two, since an automorphism over $\mathbb Q_2$ cannot move the unique close conjugate.

The equality argument of Lemma 7 gives
$$
                              C_j=A\alpha^j.                       \tag{13}
$$
Explicitly, the radical of $C_j$ is at most $(h-1+1/b)E+O_h(D)+o(E)$ by the complementary places above two. The radical and log root discriminant increases in (9) for $C_j/(A\alpha^j)$ cost $O_h(D)+o(E)$, with a constant independent of the fixed $j$. If the quotient differs from one, the left side contributes $E/b-O_h(D)-o(E)$, impossible for small $\eta$. The height of the quotient is $O_{h,j}(E)$ as required. Consequently $j h_{\rm abs}(\alpha)\le H+O_h(D)+o(E)$ by taking the height of $C_j/A$, using its small absolute values at infinity. Thus $D=O_h(E/j)+o(E)$.

**Exact exclusion of other poles.** Fix a prime $p\notin\{2,3\}$ and embed the splitting field over $p$, using valuation $v(p)=1$. Suppose there are $k>0$ roots of negative valuation. Write
$$
 P(X)=\prod_{v(\alpha_i)\ge0}(X-\alpha_i)^q,\qquad
 Q(X)=\prod_{v(\alpha_i)<0}(1-X/\alpha_i)^q.
$$
Then $P$ is monic integral and $v([X^i]Q)\ge i/b$, by the ramification bound on each root. Invert $Q$ modulo $X^m P$ to obtain $T$ of degree below $m+\deg P$, with $v([X^i]T)\ge i/b$. Indeed reduce the geometric series in $1-Q$ modulo the monic polynomial. Each reduction only lowers degrees with integral coefficients and the terms converge to zero coefficientwise.

Now $J=(1-QT)/X^m$ has degree $<bq$, coefficients of valuation at least $m/b$, is divisible by $P$, and satisfies $X^m J\equiv1\bmod Q$. By the interpolation conditions,
$$
                    J=\sum_{v(\alpha_i)<0}\alpha_i^{-m}H_{\alpha_i,m}.
$$
Therefore $\mathcal L_m(J)=kA$ by the conjugates of (13), since the input list is rational. The dyadic inputs give $v(kA)\ge m/b$, impossible for $m>b\log_2 b$. This works for every prime outside two and three, with no exceptional set of small primes.

**Trace.** Take $B=\operatorname{Tr}_{K/\mathbb Q}\alpha$. At two the other roots have valuation at least $(E-O_h(D)-o(E))/m$ by (13) at $m$, while the chosen one is closer to $w$ for large enough $m$. The real estimate follows from the same equality at every embedding and $|B|\le b\max|\alpha_i|$. At three apply (13) at $m+L$ and bound each local pole cost by $b$ times the total. Increasing $C$ absorbs the errors for each fixed $m,L$. This proves (12).

## 7. Testing the recovered rational at an earlier cut

**Proof of Theorem 3.** Use (1) and write $D_i=H_i-E_i$, $D=H-E$. We have $1\le H/E\le 2$ and $D/E$ bounded away from zero. For $m$ sufficiently large in terms of $h$, suppose the whole interval through $m+L$ works. By Lemma 8 it suffices to have an interior cut $i$ with fixed positive margins in
$$
 \frac{H_i}{E}>\frac{H/E}{m+L}+\frac C{(m+L)^2},\qquad
 \frac{E_i}{E}<\frac1m-\frac C{m^2},\qquad
 \frac{D_i}{E}<\frac{H/E-h}{m}-\frac C{m^2}.                     \tag{14}
$$
Indeed $X_i-T_iB$ is integral at two by $v_2(L_N-L_i)\ge E_i$ and (12), integral at three by the first comparison, and integral everywhere else by the denominator conclusion. Yet $|T_iB|$ is exponentially small in $E$. This is impossible because
$$
               1+2(2/3)^{t+1}\le X_i<3/2,\qquad t=o(E).
$$

In the first case take $L$ a sufficiently large constant and $m\ge L$ large, with $S_i/S_N\to1/(m+L/2)$. The first two margins before the $C$ errors are at least $1/(6m^2)$ times $L$ in the limit. For the last comparison $D_i/E=(D/E)/(m+L/2)+o(1)$ and $D/E$ is bounded below by a positive constant. In the second case take $L\ge m/10$, $S_i/S_N\to 1/(1.094m)$. At every cut,
$$
 \frac{E_i/E}{S_i/S_N}\le\frac{36}{35},\qquad
 \frac{D_i/D}{S_i/S_N}
     \le\frac{\log_2(3/2)-1/6}{\log_2(3/2)-1/5}<1.087 .
$$
Use $1/(t+1)\le i/S_i\le1/t$, with the largest ratios at five, and $\log_2(3/2)>7/12$ by $3^{12}>2^{19}$. The margins now absorb $O_h(1/m^2)$.

**Choosing the prefix.** Pass to a uniformly convergent subsequence of the linear interpolations of $E_i/S_N$ on $z=S_i/S_N$, with limit $e(z)$. The slopes lie between one and $6/5$ and the mesh tends to zero. For $a=m+L/2$ as in the first case let $f(z)=e(z)/z$. Given any small $\epsilon>0$, there is $z$ bounded away from zero in terms of $\epsilon,a$ such that
$$
                          |f(z)-f(z/a)|<\epsilon.
$$
Indeed take $J>1/\epsilon$. If the difference never has magnitude below $\epsilon$ on $[a^{-J},1]$, it has constant sign there by continuity. Telescope on the successive powers of $1/a$ to contradict bounded range. Take the endpoint at normalized position tending to $z$ and the earlier cut at $z/a$. The earlier fractions of the endpoint's $E$ and $D$ are within $O(\epsilon/a)$ of $1/a$ in the limit. Choosing $\epsilon$ sufficiently small gives (14) as in the first case. Finally enlarge $K_0$ in all three assertions so that one can skip a bounded initial number of exponents to satisfy the lower bounds on $m$ and $L$. This includes $m=1$. The $w$ from the original endpoint can be used on a prefix ending at $i$, since the change in $w$ has valuation at least $E_i$ and fixed powers lose at most $o(E_i)$.

**Limits.** A progression with step greater than one would give an approximation to a power of $w$. Even a very good one need not approximate $w$ by a rational of the required form. The use of (9) in (11) and (13) fixes the exponents before the scale limit. Theorem 1 has a growing range of exponents and compares a different expression. None of the arguments shows that the two allowed waits force a run or a cube of good exponents.

## Reproducibility and references

No computation is needed for the proofs. The optional supplement checks the power congruence, the exact denominator test in §6 and the earlier-cut calculation on finite examples with rational arithmetic.

1. J. Bourgain, M. Z. Garaev, S. V. Konyagin and I. E. Shparlinski, [Multiplicative Congruences with Variables from Short Intervals](https://arxiv.org/abs/1210.6429).
2. P. Koiran, [On tensor rank and commuting matrices](https://arxiv.org/abs/2006.02374).
3. Y. Bilu, [The many faces of the Subspace Theorem](https://arxiv.org/pdf/0907.2098#page=4), Theorem 2.3.
4. J. Cilleruelo and R. Tesoro, [On sets free of sumsets with summands of prescribed size](https://arxiv.org/abs/1504.00137).
5. L. Alpöge, Anonymous and Claude, [AbcInequalityFields](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/AbcInequalityFields.lean), the fixed-degree component of the target statement, in particular the definition of SharpInequalityAt. Change of logarithm base affects only the additive constant. The statement file specifies the input. For the solution and checks see [6].
6. A. V. Sutherland, [Verification of the Alpöge–Anonymous–Claude Lean proofs, project 13](https://math.mit.edu/~drew/alpoge-anon-claude/projects/13-abc-number-fields/index.html), links to the proof source and comparison logs.
