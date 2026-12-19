# Positive odd starts with aligned $\{12,21\}$ $3x+1$ itineraries of half-width at most $1/16$ exceed $2^{140003}$: the window $\|x(9/8)^n\|\le 1/16$

## 1. Results

Write $\|\cdot\|$ for the distance from a real number to the nearest integer, and use logarithms to base 2. A solution at base $b$ and half-width $t$ is a real $x>0$ such that
$$
\|x b^n\|\le t\qquad(n=0,1,2,\ldots). \tag{1.1}
$$
For $b=p/q$ in lowest terms, $p>q>1$, put
$$
T(v)=\prod_{i\ge0}(1-v^{2^i}),\qquad
E(v)=\frac{1-(1-v)T(v)}{2v},\qquad
t_*(b)=\frac{E(q/p)}p. \tag{1.2}
$$
Here $0<v<1$; the product is positive since the sum of the omitted powers in a sufficiently late tail is less than 1 and the tail product is at least 1 minus that sum.

The constant is Dubickas's. By [1, Theorem 3], for every nonzero real $x$ the distances in (1.1) have a limit point at least $t_*(b)$. Thus $t<t_*(b)$ is already excluded. But $t_*(b)<1/(2q)$, and that theorem gives no size bound in the remaining interval up to $1/(2q)$. We give an effective bound there for $9/8$, exclude equality at the lower endpoint for (1.1), and quantify the cost in height of approaching it. The bound uses no search over starts. The earlier size bound known to us does: by collatz_368 v2 [2, Theorem 1(b) and Section 4.1], every solution at $9/8$ with $t\le1/9$ exceeds $2^{107}$ (Section 9).

**Theorem 1.** Suppose $b=9/8$ and $x$ solves (1.1) with $t\le 1/16$. Then

1. $x>2^{140000}$;
2. $t>t_*(9/8)=(1-T(8/9)/9)/16=0.062469253571215698\ldots$;
3. with $\Delta=t-t_*(9/8)$, for every
$$
0<a<\alpha(9/8)=\frac{2(3-\log(9/8))}{6\log(9/8)}
$$
we have $\log x\ge\Delta^{-a}$ for sufficiently small positive $\Delta$. An explicit bound and range are given below.

**Theorem 2.** Suppose $b=4/3$ and $x$ solves (1.1) with $t\le 1/4$. Then
$$
t>t_*(4/3)=(1-T(3/4)/4)/6=0.163891592616972419\ldots.
$$
Part 3 of Theorem 1 holds with $\Delta=t-t_*(4/3)$ and $0<a<\alpha(4/3)=2\log(9/4)/(6\log(4/3))$. The successive sufficient thresholds for doubling the length of aligned sign blocks (defined in Sections 2–3) decrease strictly to $t_*(4/3)$ and begin with
$$
t_0=\frac{19}{112},\qquad t_1=\frac{1051}{6400},\qquad t_2=\frac{3619789}{22085632}. \tag{1.3}
$$
In particular the signs of the nearest-integer errors eventually split into opposite pairs even for $1/6<t\le19/112$. At $1/6$ this test gives one doubling, not two.

**Explicit growth bound in both theorems.** Put
$$
\ell=\log b,\quad L=\log q-\ell,\quad \alpha(b)=\frac{2L}{6\ell},\quad
\kappa=\frac{T(1/b)}{4pq}.
$$
For $0<\Delta\le\kappa b^{-96}$, write $y=\log(\kappa/\Delta)/(6\ell)$. Then
$$
\log x>\frac{(\kappa/\Delta)^{\alpha(b)}}{4096\,y}. \tag{1.4}
$$
In particular the assertion with exponent $a$ holds whenever also $2^{6\ell(\alpha(b)-a)y}\ge4096\,y\,\kappa^{-a}$, a condition satisfied for all sufficiently large $y$.

**The $3x+1$ form.** Let $\mathrm{Syr}(\nu)=(3\nu+1)/2^{v_2(3\nu+1)}$ be the Syracuse map on odd integers, where $2^{v_2(k)}$ is the largest power of 2 dividing $k$. For an odd integer $\nu$ write $\nu_n=\mathrm{Syr}^{2n}(\nu)$. Following collatz_368 v2 [2, Section 5], $\nu$ has an *aligned $\{12,21\}$-itinerary* if for every $n\ge0$ the two Syracuse steps from $\nu_n$ have the exponents
$$
\bigl(v_2(3\nu_n+1),\ v_2(3\,\mathrm{Syr}(\nu_n)+1)\bigr)\in\{(1,2),(2,1)\}.
$$
Two steps with such a pair of exponents send $\nu_n$ to $(9\nu_n+5)/8$ or to $(9\nu_n+7)/8$, so the orbit of a positive $\nu$ with an aligned itinerary diverges [2, Section 5]. No such $\nu$ is known, and the Collatz conjecture implies that there is none. Put $\varepsilon_n=0$ if the pair of index $n$ is $(1,2)$ and $\varepsilon_n=1$ if it is $(2,1)$, and
$$
f_n=\sum_{k\ge0}\varepsilon_{n+k}\frac{8^k}{9^{k+1}}\in[0,1],\qquad
\omega_n=\frac{f_n}8\ \text{ if }\varepsilon_n=0,\qquad
\omega_n=\frac{1-f_n}8\ \text{ if }\varepsilon_n=1,\qquad
\omega=\sup_{n\ge0}\omega_n. \tag{1.5}
$$
We call $\omega$ the *half-width* of the itinerary; it depends on the sequence of pairs alone. The construction in the proof of Corollary 3 gives a real number $x$ with $\omega_n=\|x(9/8)^n\|$ for every $n$. For $\nu>0$ this $x$ is positive, and it solves (1.1) exactly when $\omega\le t$; so $\omega$ is the least half-width $t$ for which $x$ solves (1.1). Every aligned itinerary has $\omega\le1/9$: since $f_n=\varepsilon_n/9+(8/9)f_{n+1}$, we have $f_n\le8/9$ when $\varepsilon_n=0$ and $f_n\ge1/9$ when $\varepsilon_n=1$. The condition $\omega\le1/16$ says that $f_n\le1/2$ whenever $\varepsilon_n=0$ and $f_n\ge1/2$ whenever $\varepsilon_n=1$: each digit agrees with the side of $1/2$ on which the weighted mean $f_n$ of the digits from index $n$ on lies, and either digit is allowed when $f_n=1/2$. The cycle $-5\to-7\to-5$ gives the two constant itineraries, of half-width 0, so positivity is needed in what follows.

**Corollary 3 ($3x+1$ form of Theorem 1).** Let $\nu$ be a positive odd integer with an aligned $\{12,21\}$-itinerary, and let $\omega$ be the half-width of the itinerary.

1. If $\omega\le1/16$, then $\nu>2^{140003}$.
2. In any case $\omega>t_*(9/8)$. That is, no positive odd integer has an aligned itinerary with $f_n\le8t_*(9/8)$ whenever $\varepsilon_n=0$ and $f_n\ge1-8t_*(9/8)$ whenever $\varepsilon_n=1$. Here $8t_*(9/8)=0.499754028569\ldots$.

*Proof.* Put $\gamma_n=(\nu_n+5)/2$ and $\varphi(u)=\lceil9u/8\rceil$. By [2, Proposition 5 and its proof], $\gamma_{n+1}=\varphi(\gamma_n)$, with $\gamma_n\equiv0\pmod8$ when $\varepsilon_n=0$ and $\gamma_n\equiv-1\pmod8$ when $\varepsilon_n=1$. Hence $8\gamma_{n+1}=9\gamma_n+\varepsilon_n$, and with $f_n=\varepsilon_n/9+(8/9)f_{n+1}$ this gives $\gamma_{n+1}+f_{n+1}=(9/8)(\gamma_n+f_n)$, the identity in the proof of [2, Theorem 1(a)]. Thus $x=(\gamma_0+f_0)/8$ is positive, because $\gamma_0\ge3$, and
$$
x(9/8)^n=\frac{\gamma_n+f_n}8,\qquad \|x(9/8)^n\|=\omega_n,
$$
since $\gamma_n/8$ is an integer when $\varepsilon_n=0$, $(\gamma_n+1)/8$ is an integer when $\varepsilon_n=1$, and $\omega_n\le1/9$. So $x$ solves (1.1) at $9/8$ exactly for the half-widths $t\ge\omega$. If $\omega\le1/16$, part 1 of Theorem 1 gives $x>2^{140000}$, and $\nu=2\gamma_0-5=16x-2f_0-5\ge16x-7>2^{140003}$. If $\omega\le t_*(9/8)$, then $x$ would solve (1.1) with $t=t_*(9/8)<1/16$, against part 2 of Theorem 1. $\square$

Conversely, every solution $x$ of (1.1) at $9/8$ with $t\le1/9$ arises in this way from the positive odd integer $\nu=2\lfloor8x\rfloor-5$, and the half-width of its itinerary is $\sup_n\|x(9/8)^n\|$ (Section 9). Under this correspondence $x>2^{140000}$ is equivalent to $\nu+5+2f_0>2^{140004}$, of which the bound in part 1 is a slightly weaker form. For comparison, the search of [2, Section 4.1] gives $\gamma_0>2^{110}$, that is $\nu>2^{111}-5$, for every positive odd integer with an aligned itinerary, whatever its half-width.

How restrictive is the condition $\omega\le1/16$? By [2, Proposition 3], at half-width $1/16$ the real constraints, without integrality, still admit an uncountable set of digit sequences $c_n$; these digits are the differences $c_n=\varepsilon_{n+1}-\varepsilon_n$ (compare (2.1)), so uncountably many sequences of pairs have half-width at most $1/16$ (Section 9). By Lemma 3.2 and Proposition 3.3, if a positive odd integer has an aligned itinerary of half-width at most $1/16$, then from some index on its sequence of pairs is a concatenation of copies of the two words $(1,2)(2,1)(2,1)(1,2)$ and $(2,1)(1,2)(1,2)(2,1)$ (Section 9). None of this says that any such sequence of pairs comes from a positive odd integer.

**What this does not show.** We do not exclude solutions for $9/8$ in the interval $t_*(9/8)<t\le1/16$, and our size bound does not extend to $t>1/16$. We do not settle $4/3$ at $1/6$. For $3x+1$, Corollary 3 bounds the starts of aligned itineraries of half-width at most $1/16$ and rules out only the half-widths $\omega\le t_*(9/8)$; it uses the dictionary of collatz_368 v2 [2, Section 5] and nothing else about the $3x+1$ map. The bound applies to an integer from which the itinerary is aligned and has half-width at most $1/16$. An odd integer whose orbit reaches it later need not have these properties and can be smaller: for $\nu\equiv2\pmod3$, the odd integer $(2\nu-1)/3$ maps to $\nu$ in one Syracuse step. By [2, Theorem 1 and Proposition 5], a positive answer to Question A of [2], at $1/9$, is equivalent to the statement that no odd integer other than $-5$ and $-7$ has an aligned $\{12,21\}$-itinerary, whatever its half-width. Our narrower window does not answer that question, and the corollary does not apply to a start whose itinerary is not aligned.

The proof of Theorem 1 has two parts. The real inequalities force a tail to be built out of copies of a single word and its negative. We bound the delay before this alignment by comparing the intervening integer states with rational periodic solutions. Then we use divisibility on a matrix of overlapping sign blocks. If its last nonsingular leading square is large, a short integer relation gives a height bound. If the square is small, interpolation would force an exponentially growing sequence to agree for too long with a bounded linear combination of signs. The second alternative is what lets us use a prescribed matrix size without knowing where the nonsingular orders occur.

**Notation.** The sequences $a_n$ and $e_n$ of Section 2 are unrelated to the exponent $a$ of Theorem 1, to $\mathrm e=\exp(1)$ in Section 7 and to the function $E(v)$ of (1.2); $E_0$ in Section 5 is the shift operator. In Section 9, $u_n$ is an integer orbit unrelated to $u_n$ in (2.2), and $K$, $m$, $U$, $V$ have the meanings of the cited works. The letters $\nu$, $\nu_n$, $\varepsilon_n$, $f_n$, $\omega_n$, $\omega$ and $\gamma_n$ belong to the $3x+1$ form above; some of them recur in Section 9, and $\varepsilon_n$ and $f_n$ are unrelated to $\epsilon$ of Lemma 4.1 and to $f(v)$ of (3.5). The ceiling map $\varphi(u)=\lceil9u/8\rceil$ is used in the proof of Corollary 3 and in Section 9, and $v_2$, the exponent of 2, is unrelated to the variable $v$ of (1.2), Proposition 3.3 and Computation 8.1.

## 2. Two recursions with the same signs

Throughout the proof $(p,q)$ is $(9,8)$ or $(4,3)$, so $p-q=1$. Assume (1.1), initially with $0\le t\le1/p$. Write
$$
x b^n=a_n+e_n,\qquad a_n\in\mathbb Z,\qquad |e_n|\le t.
$$
The integer is unique since $t<1/2$. We use the nearest-integer difference as in [1], but in this range it is itself a difference of two binary digits.

**Lemma 2.1.** Every $a_n\ge2$ and every $e_n\ne0$. With $s_n=\operatorname{sign}(e_n)\in\{-1,1\}$,
$$
c_n=q a_{n+1}-p a_n=p e_n-q e_{n+1}=\frac{s_n-s_{n+1}}2. \tag{2.1}
$$
The positive integers $z_n=2q a_n+s_n$ and the real numbers $u_n=q(z_n-2q x b^n)$ satisfy
$$
p z_n-q z_{n+1}=s_n,\qquad u_{n+1}=b u_n-s_n,\qquad
s_n u_n=q(1-2q|e_n|)\ge q(1-2qt). \tag{2.2}
$$

*Proof.* The integer $c_n$ has modulus at most $(p+q)/p<2$. If $a_n=0$, then $q\mid c_n$ and $c_n=0$, so $a_{n+1}=0$. If $a_n=1$, then $c_n\equiv-1\pmod q$, hence $c_n=-1$ since $q\ge3$, and $a_{n+1}=1$. Neither constant tail can track $x b^n\to\infty$, and no $a_n$ is negative. In particular $x>1$.

If $e_n=0$, then $|c_n|\le q/p<1$, hence $e_{n+1}=0$. This would give $a_{n+k}=b^k a_n$ for all $k$, requiring $q^k\mid a_n$ for all $k$ by coprimality. Thus all signs are defined. For like signs, $|p e_n-q e_{n+1}|<1$ since both magnitudes are positive and at most 1. For unlike signs the difference is nonzero with sign $s_n$. This proves (2.1). Substituting it gives $p z_n-q z_{n+1}=-2q c_n+p s_n-q s_{n+1}=s_n$, and subtracting the geometric progression gives the remaining identities. $\square$

**Lemma 2.2.** For every $n\ge0$ and $k\ge0$,
$$
(z_n-1)b^k+1\le z_{n+k}\le(z_n+1)b^k-1. \tag{2.3}
$$
The sign sequence is not ultimately periodic, that is, it is not periodic from any index onwards.

*Proof.* The two bounds follow by induction from $z_{n+1}=b z_n-s_n/q$ and $1/q=b-1$. Suppose a tail from $n$ has period $k\ge1$. Iterating (2.2) over one period gives
$$
p^k z_n-q^k z_{n+k}=A,\qquad
A=\sum_{r=0}^{k-1}s_{n+r}p^{k-1-r}q^r,\qquad |A|\le p^k-q^k,
$$
since the unsigned sum is $(p^k-q^k)/(p-q)$. The same equation holds at every $n+ik$ with the same $A$. Subtract the constant solution $A/(p^k-q^k)$ on this progression and clear its denominator. The integers $(p^k-q^k)z_{n+ik}-A$ are obtained by successively multiplying the first by $p^k/q^k$. Thus $q^{ik}$ divides the first for every $i$. But $z_n>1$ makes it nonzero. $\square$

We now specify what an alignment means. For $d=2^j$, $j\ge0$, define a word $W_d$ of signs by $W_1=(+1)$ and $W_{2d}=W_d\,(-W_d)$, where juxtaposition means concatenation and minus negates each letter. These are the sign form of the Thue–Morse words. An alignment of length $d$ at phase $\tau\ge0$ means
$$
(s_{\tau+id+r})_{0\le r<d}=\sigma_i W_d\quad(i\ge0),\qquad \sigma_i\in\{-1,1\}. \tag{2.4}
$$
The $\sigma_i$ cannot be ultimately periodic, since replacing the letters of a periodic tail by fixed blocks would make the original tail periodic. At any such phase put
$$
P=p^d,\quad Q=q^d,\quad B=b^d=P/Q,\quad Z_i=z_{\tau+id},\quad h=\log(Z_0+1).
$$
We call $h$ the height at this phase. Direct iteration as in Lemma 2.2 gives
$$
P Z_i-Q Z_{i+1}=A_d\sigma_i,\qquad
A_d=\sum_{r=0}^{d-1}(W_d)_r p^{d-1-r}q^r,\qquad 0<|A_d|\le P-Q. \tag{2.5}
$$
Indeed $A_d\equiv p^{d-1}\pmod q$ by the first letter, so it is nonzero. By (2.3),
$$
(Z_0-1)B^i+1\le Z_i\le(Z_0+1)B^i-1,\qquad Z_0\ge3. \tag{2.6}
$$
The real recursion will give the alignments. The integer recursion (2.5) will bound their possible heights from both sides.

## 3. Forcing the next alignment

The test uses a lower bound on the *signed* coordinate $\sigma_i U_i$. Allowing that bound to be slightly negative will cover the first step just above $1/6$ at $4/3$.

**Lemma 3.1 (pairing).** Suppose $B>1$, the signs $\sigma_i$ are not ultimately periodic, and $U_i$ is bounded with
$$
U_{i+1}=B U_i-\sigma_i,\qquad r_i:=\sigma_i U_i\ge D.
$$
Put $F=1/(B+1)$. If
$$
D\ge D_{\rm crit}(B):=\frac{B-1-F}{B^2}=\frac{B^2-2}{B^2(B+1)}, \tag{3.1}
$$
then there is an index $k$ with $\sigma_{k+2i+1}=-\sigma_{k+2i}$ for all $i\ge0$. To reach it one skips first a constant segment and then an alternating segment of the signs.

*Proof.* Solving the recursion forward for $U_i$ gives $U_i=\sum_{j\ge0}\sigma_{i+j} B^{-j-1}$, since the bounded final value times $B^{-j}$ tends to zero. Thus $r_i\le1/(B-1)$. At a switch of signs, $r_{i+1}=1-B r_i\le1-BD$. At a repetition, $r_{i+1}=B r_i-1\le r_i$ by the upper bound. Let $l$ be the second index of the first switch, and $k$ the second index of the first repetition with first index at least $l$. Both exist, since otherwise the signs end in a constant or alternating tail. Thus $[0,l)$ is constant and $[l,k)$ alternating. From $l$ onwards $r_i\le1-BD$, so
$$
r_k\le B(1-BD)-1\le F
$$
by (3.1).

Whenever $D\le r_i\le F$, a repetition would give $r_{i+1}=B r_i-1\le-F<D$: indeed $D_{\rm crit}(B)+F=(B-1+(B^2-1)F)/B^2>0$. Hence the signs switch. Over these two letters,
$$
\sigma_i U_{i+2}=B^2 r_i-(B-1)\in[-F,F], \tag{3.2}
$$
using (3.1) at the lower end and $B^2F-(B-1)=F$ at the upper end. Thus $D\le r_{i+2}\le F$ and the argument repeats, starting at $k$. $\square$

**Lemma 3.2 (iteration).** At stage $j$ set $d=2^j$, $B=b^d$ and
$$
H_j=\frac1q\prod_{i<j,\ i\ge0}(b^{2^i}-1),\qquad
D_j=\frac{1-2qt}{H_j}. \tag{3.3}
$$
Start at stage 0 with phase $\tau_0=0$. At every stage reached there is an alignment (2.4) at $\tau=\tau_j$ with bounded coordinates
$$
U_i=\frac{Z_i-2q x b^{\tau+id}}{H_j},\qquad
U_{i+1}=B U_i-\sigma_i,\qquad \sigma_i U_i\ge D_j. \tag{3.4}
$$
If $D_j\ge D_{\rm crit}(B)$, the next stage can be reached at $\tau_{j+1}=\tau_j+kd$ with the two skips of Lemma 3.1.

*Proof.* At stage 0 these are (2.2), with $U_i=u_i$ bounded by its formula in terms of $e_i$. After the skips, each pair of blocks is $\sigma_{k+2i}W_{2d}$. Sample $U$ at $k+2i$ and divide by $B-1$. The recursion over a pair has slope $B^2$ and subtracted term $(B-1)\sigma_{k+2i}$ before division, by (3.2). The signed lower bound divides by $B-1$ as well, and $H_{j+1}=(B-1)H_j$. This proves (3.4) and boundedness at the next stage. The signs at each stage satisfy the nonperiodicity hypothesis by (2.4). $\square$

**Proposition 3.3 (thresholds).** Write $v=b^{-d}$ and
$$
C_j=H_j/B=\frac1p\prod_{0\le i<j}(1-b^{-2^i}),\qquad
f(v)=\frac{1-2v^2}{1+v},\qquad t_j=\frac{1-C_j f(v)}{2q}. \tag{3.5}
$$
The test of Lemma 3.2 is exactly $t\le t_j$. The $t_j$ decrease strictly to $t_*(b)$ and
$$
t_j-t_*(b)\ge\kappa b^{-6d}. \tag{3.6}
$$
For $9/8$ and $t\le1/16$, stage 2 is always reached. For $4/3$ the thresholds start as in (1.3).

*Proof.* The expression for $C_j$ follows from $C_0=1/p$ and $C_{j+1}=C_j(1-v)$. Multiplying (3.1)'s critical value by $B$ gives $f(v)$, proving the test. Since $v\to0$, the limit is $(1-T(1/b)/p)/(2q)=t_*(b)$, using $p-q=1$. On subtracting consecutive terms, the numerator identity
$$
(1-v^2)(1-2v^4)-(1-2v^2)(1+v^2)=2v^6
$$
gives
$$
t_j-t_{j+1}=\frac{C_j v^6}{q(1+v)(1+v^2)}\ge\frac{T(1/b)}{4pq}v^6>0. \tag{3.7}
$$
This implies (3.6). At $9/8$, $B^2<2$ for $d=1,2$ (see (6.1)), so $D_j\ge0$ suffices twice. At $4/3$, insert successively $(B,H_j)=(4/3,1/3),(16/9,1/9),(256/81,7/81)$ in $t_j=(1-H_jD_{\rm crit}(B))/(2q)$. This gives (1.3), with $1/4>t_0>1/6>t_1>t_2$. In particular at $t=t_0$ the initial signed lower bound is $3(1-6t_0)=-3/56=D_{\rm crit}(4/3)$, so the pairing conclusion includes this endpoint. $\square$

Thus if $t\le t_*(b)$ every stage is reached. If $t>t_*(b)$, let $j$ be the first index with $t>t_j$. Stage $j$ itself is reached, and its length satisfies
$$
\Delta=t-t_*(b)>\kappa b^{-6d},\qquad d=2^j. \tag{3.8}
$$
Failure of the test is not a converse to Lemma 3.1: it does not rule out a longer alignment for a particular sequence.

## 4. The cost of reaching a phase

Each pairing discards two segments. A statement about the size of $Z_0$ after the last discard would not by itself bound $x$. We control every discard by an integer divisibility.

**Lemma 4.1.** Suppose an alignment of length $d$ starts with $N$ signs $\sigma_i=\sigma_0\epsilon^i$, $0\le i<N$, where $\epsilon=1$ or $-1$. Put $\lambda=\log q$, $g=\log B=\ell d$ and $h'=\log(Z_N+1)$. Then
$$
\lambda dN\le h+d\log p+2,\qquad
h'\le h+gN\le\left(1+\frac{\ell}{\lambda}\right)h+\frac{\ell}{\lambda}(d\log p+2). \tag{4.1}
$$

*Proof.* A rational solution to (2.5) over the segment, through index $N$, is $A_d\sigma_0\epsilon^i/(P-\epsilon Q)$. Subtract it and multiply by $P-\epsilon Q$. The resulting integers $V_i=(P-\epsilon Q)Z_i-A_d\sigma_0\epsilon^i$ satisfy $Q V_{i+1}=P V_i$ for $0\le i<N$. Thus $Q^N\mid V_0$. By $Z_0\ge3$ and $|A_d|\le P-Q$, $V_0$ is nonzero. Moreover $|V_0|\le(P+Q)(Z_0+1)\le 2P\,2^h$. Taking logarithms gives the first inequality, with room to spare. Now (2.6) gives $h'\le h+gN$, and substitution proves (4.1). $\square$

**Corollary 4.2.** For the phases chosen by Lemma 3.2 let $h_j=\log(z_{\tau_j}+1)$. At every reached stage,
$$
h_j\le d(\log x+26),\qquad d=2^j. \tag{4.2}
$$

*Proof.* We have $z_0+1=2qx+s_0-2q e_0+1\le 2qx+2q/p+2$ by the initial window. In fact $s_0-2q e_0=s_0(1-2q|e_0|)\le1$ since $2q/p<2$. Thus $z_0+1\le 2qx+2$ and $h_0\le\log x+5$ since $x>1$.

For both bases $\ell/\lambda\le1/3$ since $b^3\le q$, and $\log p<4$. As $d\ge1$, each application of (4.1) costs at most $h'\le(4/3)h+2d$. The second application starts on the shifted alignment, which still satisfies (2.5)–(2.6). Sampling every other block leaves the initial state at that phase unchanged. Hence
$$
h_{j+1}\le\frac{16}{9}h_j+\frac{14}{3}d,\qquad
\frac{h_{j+1}}{2d}\le\frac89\frac{h_j}{d}+\frac73.
$$
Iterating, the additive terms sum to at most $(7/3)/(1-8/9)=21$, proving (4.2). $\square$

## 5. A height bound from the signs

Fix a reached stage and use (2.5)–(2.6). For an integer $R\ge2$, form the leading Hankel squares
$$
S_n=(\sigma_{i+j})_{0\le i,j<n},\qquad
m=\max\{n\le R:\det S_n\ne0\}.
$$
This maximum exists since $\sigma_0=\pm1$. We need neither the value of $m$ nor a bound on gaps between nonsingular orders.

**Proposition 5.1.** With $\lambda=\log q$, $g=\ell d$ and $h=\log(Z_0+1)$, the following hold.

(i) If $m\ge2$, then
$$
h\ge \lambda d(m-1)-gm-\log m-\frac m2\log m. \tag{5.1}
$$

(ii) If $m<R$ and
$$
h+gm+\log(m+1)+\frac m2\log m<\lambda d R, \tag{5.2}
$$
then
$$
g(R-1-m)\le 1+\log m+\frac m2\log m. \tag{5.3}
$$

*Proof.* Let $E_0$ denote the forward shift on sequences. A polynomial $K(X)=\sum_j k_j X^j$ acts by $(K(E_0)Z)_i=\sum_j k_j Z_{i+j}$, and likewise on signs. For integer coefficients write $|K|_1=\sum_j|k_j|$. From (2.5), if $(K(E_0)\sigma)_i=0$ for $0\le i<r$, then the integers $Y_i=(K(E_0)Z)_i$ satisfy
$$
QY_{i+1}=P Y_i\quad(0\le i<r),\qquad Q^r\mid Y_0. \tag{5.4}
$$
If $Y_0=0$ they vanish through $i=r$. For degree at most $m$, (2.6) gives $|Y_0|\le |K|_1 2^{h+gm}$.

We will bound determinants by the product of the Euclidean lengths of their columns: successive orthogonal projection off the span of preceding columns preserves the absolute determinant and can only shorten the columns, and for orthogonal columns the bound is equality. In particular an $n$-row sign square has absolute determinant at most $n^{n/2}$.

**Large orders.** Suppose $m\ge2$. Take the matrix $A=(\sigma_{i+j})$ with $0\le i<m-1$, $0\le j\le m$. Its rows are independent since even on the first $m$ columns they are a subset of the rows of $S_m$. Choose $m-1$ invertible pivot columns. For each of the two other columns, express it in the pivot columns by Cramer's rule and clear the pivot determinant. The resulting two kernel vectors span the kernel over $\mathbb Q$: their two free coordinates give nonzero multiples of the two coordinate vectors. Each vector has at most $m$ nonzero entries, all signed determinants of size $m-1$, hence defines a polynomial $K$ with $|K|_1\le m\,m^{m/2}$.

At least one of these vectors has $Y_0\ne0$. Otherwise the row $(Z_0,\ldots,Z_m)$ is in the row span of $A$, the orthogonal complement of its kernel. There is then a rational polynomial $C$ of degree at most $m-2$ with $Z_i=(C(E_0)\sigma)_i$ for $0\le i\le m$. Substituting $A_d\sigma=(P-QE_0)Z$ gives
$$
(J(E_0)Z)_i=0\quad(0\le i\le m),\qquad J(X)=A_d-(P-QX)C(X).
$$
Here $\deg J\le m-1$ and $J(B)=A_d\ne0$. Applying $P-QE_0$ to the zero sums gives $(J(E_0)\sigma)_i=0$ for $0\le i<m$, contradicting the invertibility of $S_m$. For the vector with $Y_0\ne0$, (5.4) now gives $Q^{m-1}\le m\,m^{m/2}2^{h+gm}$, proving (5.1).

**Gaps in the nonsingular orders.** Suppose $m<R$. Solve for the monic polynomial $G$ of degree $m$ such that $w_i=(G(E_0)\sigma)_i=0$ for $0\le i<m$. The coefficient matrix for its lower coefficients is $S_m$. In fact $w_i=0$ for $0\le i<R$. If not, let $k$ be the first failure, $m\le k<R$. In $S_{k+1}$ replace each column $j=k,k-1,\ldots,m$, in that order, by the combination of columns $j-m$ through $j$ with coefficients of $G$ in increasing degree. Each operation preserves the determinant by monicity, and only original columns enter each combination. The changed entry in row $i$, column $j$ is $w_{i+j-m}$. In rows $i<m$ these entries vanish. In the bottom right square, entries with $i+j<k+m$ vanish and the entire anti-diagonal $i+j=k+m$ equals $w_k\ne0$. Reversing its columns gives a triangular matrix with nonzero diagonal. Since the top left square is $S_m$, this contradicts the maximality of $m$.

Set $K=(\det S_m)G$. Cramer's rule gives integer coefficients and $|K|_1\le(m+1)m^{m/2}$, since also the column on the right side of the system consists of signs. Under (5.2), $|Y_0|<Q^R$ and (5.4) forces $Y_0=0$ and then $Y_i=0$ through $R$. Thus $Z$ obeys the same monic recurrence as $\sigma$ for at least the first $R$ equations.

Interpolate $Z_i=\sum_{j=0}^{m-1}c_j\sigma_{i+j}$ for $0\le i<m$ using $S_m$. In each Cramer determinant the column of $Z$ has length at most $\sqrt m\,2^{h+gm}$, the other columns have length $\sqrt m$, and the denominator has absolute value at least 1. Consequently
$$
\sum_{j=0}^{m-1}|c_j|\le m\,m^{m/2}2^{h+gm}.
$$
The interpolation persists through $i=R-1$ by the common monic recurrence: the last equation needed starts at $R-1-m$, and even after shifting by $m-1$ its index is less than $R$. This includes $m=1$. Hence
$$
(Z_0-1)B^{R-1}\le Z_{R-1}\le\sum_j|c_j|\le m\,m^{m/2}(Z_0+1)B^m.
$$
Now $(Z_0+1)/(Z_0-1)\le2$ proves (5.3). $\square$

## 6. The bound at $1/16$

**Proposition 6.1.** Every solution at $b=9/8$, $t\le1/16$ has $x>2^{140000}$.

*Proof.* We record the finite numerical checks explicitly. First,
$$
b^2=81/64<2,\qquad b^4=6561/4096<2,\qquad b^8=43046721/16777216>2. \tag{6.1}
$$
Thus Proposition 3.3 gives the alignment of length 4, though at $t=1/16$ the same test fails for doubling 4 to 8. For $d=4$ we have
$$
Q=2^{12},\qquad P=6561,\qquad 2^{67}Q^{100}<P^{100}<2^{68}Q^{100}. \tag{6.2}
$$
The last comparisons use integer powers. Hence $g_0=67/100<g<68/100=g_1$ and $\ell<\ell_1:=g_1/4$.

For the skips at lengths 1 and 2, set $\theta=9/8$. We use
$$
1+\ell_1/3\le\theta,\qquad (\ell_1/3)(3+\ell_1+2)\le1, \tag{6.3}
$$
$$
\theta^4\le2,\qquad (1+\theta)(\theta^2+2)\le7. \tag{6.4}
$$
Indeed $\lambda=3$ and $\log p=3+\ell$, so (4.1) and (6.3) give $h'\le\theta h+d$ for one skip at length $d$. Two skips give $h_{j+1}\le\theta^2 h_j+(1+\theta)d$. From $z_0+1\le16x+2$, $x>1$, and
$$
16+2<32, \tag{6.5}
$$
we have $h_0<\log x+5$. Iterating the two-skip estimate at $d=1,2$ and using (6.4) gives $h_2\le2h_0+7$. If $\log x\le140000$, the height $h=h_2$ must therefore satisfy
$$
h\le 2(140000+5)+7=280017<300000. \tag{6.6}
$$

Take $R=2^{22}$ and split at $M=2^{17}$. If $M\le m\le R$, (5.1) yields $h\ge\Phi(m)$ with
$$
\Phi(\xi)=\xi(12-g_1-\tfrac12\log\xi)-12-22.
$$
Here we used $\lambda d=12$, $g<g_1$ and $\log m\le\log R=22$. This function is concave for $\xi>0$ since $\xi\log\xi$ has positive second derivative. Its minimum on the closed interval is at an endpoint, but
$$
\Phi(M)=9239726/25>300000,\qquad \Phi(R)=33553582/25>300000. \tag{6.7}
$$
If $m<M$, then $m+1\le M$ and $\log m\le17$. The left side of (5.2) is at most
$$
300000+g_1 M+17+17M/2=37581449/25<12R=50331648. \tag{6.8}
$$
Thus (5.3) holds, contrary to
$$
g_0(R-1-M)=272236477/100>1114130=1+17+17M/2. \tag{6.9}
$$
Indeed the left side of (5.3) is at least the left side of (6.9), and its right side at most the right side of (6.9). This contradiction in both cases proves the proposition. $\square$

**Remark 6.2.** The exponent $140000$ is not the limit of the method. The proof splits the orders at $2^{17}$ and on the smaller side bounds $\log m$ and $\log(m+1)$ by $17$. If each order $m\le R=2^{22}$ is treated separately, the same two cases with the bounds $g_0,g_1$ of (6.2) exclude every height $h_2<649417$, and hence every $\log x\le324000$. Our program `claude_checks.py` (part 4) checks this in floating-point arithmetic only. The second of the independent readers named under Verification certified it in integer arithmetic (see `README.md`), but that computation is not in the supplement, so we do not state it as a theorem. At this alignment length the gain is bounded whatever $R$ is: the order $m=R$ is excluded only by (5.1) (Section 7), and the right side of (5.1) at $d=4$ is bounded in $m$, with maximum about $1.74\cdot10^6$ (Section 10).

## 7. Long alignments, the endpoint, and the range at $4/3$

**Proposition 7.1.** In either base, if a stage of length $d\ge16$ is reached by Lemma 3.2, then
$$
\log x>\frac{2^{2Ld}}{4096d},\qquad L=\lambda-\ell=\log(q/b). \tag{7.1}
$$

*Proof.* We have $1/8<\ell<1/2$ (raise the bases to powers 8 and 2), $3/2<\lambda\le3$, and $1<L<3$. Take
$$
R=\left\lfloor 2^{2Ld}/4\right\rfloor.
$$
Then $R\ge 2^{2Ld}/8\ge2^{2d-3}$ and $\log R\le2Ld-2<6d$. In particular $R>8192d$ for all integers $d\ge16$: $2^{2d-3}>8192d$ holds at 16, and each increment of $d$ multiplies the left side by 4 and the right side by less than 2.

We claim $h>R/128$. If $m\ge R/64$, then $m\ge2$ and (5.1) gives
$$
h\ge m(Ld-\tfrac12\log m)-\lambda d-\log m\ge m-9d>R/128.
$$
If $m<R/64$ and $h\le R/128$, the left side of (5.2) is bounded above by
$$
R/128+\lambda d R/64+6d<\lambda dR,
$$
since $m+1\le R$ and $\ell d+\tfrac12\log m\le\lambda d$. But the left side of (5.3) is greater than $dR/16$ since $R-1-m>R/2$ and $\ell>1/8$. Its right side is at most $1+6d+3dR/64<dR/16$. This proves the claim.

By (4.2), $\log x>R/(128d)-26$. Since $R>8192d$, we have $3R/(512d)>48>26$, so this is greater than $R/(512d)$, which is at least the right side of (7.1). $\square$

**Proof of the endpoint and growth assertions.** If $t\le t_*(b)$, Lemma 3.2 and Proposition 3.3 give unbounded $d$ for the same $x$. This contradicts (7.1), including when $t=t_*(b)$. For $t>t_*(b)$ choose the first failed test as in (3.8). If $\Delta\le\kappa b^{-96}$, then $d>y\ge16$, where $y$ is as in Section 1. The function $2^{2L\xi}/\xi$ is increasing there, since its logarithm has derivative $2L-1/(\xi\ln 2)>0$ ($\ln$ denotes the natural logarithm). Substituting $y$ in (7.1) gives (1.4), since $2^{2Ly}=(\kappa/\Delta)^{\alpha(b)}$. Dividing (1.4)'s right side by $\Delta^{-a}$ gives $2^{6\ell(\alpha(b)-a)y}\kappa^a/(4096y)$, as asserted. Together with Propositions 3.3 and 6.1 this proves Theorems 1 and 2. $\square$

The strict endpoint assertion concerns a closed bound at every time. It also excludes an eventual such bound, by replacing $x$ by $xb^N$ if the bound begins at $N$. It does **not** prove a strict improvement of Dubickas's limit-point inequality: distances could approach the threshold from above.

**Where the estimates stop at $4/3$.** When $t_1<t\le t_0$, in particular at $1/6$, the last length guaranteed by the test is $d=2$. The quantity $Q/B$ is $81/16$; the coefficient of $m$ in (5.1) before the end terms is positive only for $m<(81/16)^2$. In fact the entire right side of (5.1) is less than the elementary lower bound $h\ge\log12$ from $a_n\ge2$. To see this, for $\beta=81/16$ the maximum over real $\xi>0$ of $\xi\log(\beta/\sqrt\xi)$ occurs at $\beta^2/\mathrm e$ by differentiation, and equals $\beta^2/(2\mathrm e\ln 2)$. Here $\mathrm e=\exp(1)>8/3$ by its series and $\ln 2>2/3$ by integrating $1/u$ on $[1,2]$ above its tangent at $3/2$. Since $\beta^2<26$, the maximum is less than $117/16$. For $m\ge2$ we must still subtract $\log9+\log m>4$, leaving less than $53/16<7/2<\log12$.

At $t_0<t\le1/4$ the test gives only $d=1$. Now (5.1) gives
$$
2^h\ge \frac{(9/4)^m}{3m\,m^{m/2}}.
$$
The right side is below 1 at $m=2$ and decreases thereafter: its ratio at $m+1$ to its value at $m$ is bounded by $(9/4)m/(m+1)^{3/2}$, decreasing for real $m\ge2$ by differentiation and below 1 at 2. In both length regimes (5.2)–(5.3) can constrain gaps but cannot supply a uniform height improvement by themselves: they impose no condition when $m=R$. We make no assertion that $m=R$ actually occurs for all $R$ on a solution. For $t\le t_1$ further doublings depend on (3.5); the growth bound uses precisely the fact that their number becomes unbounded as $t$ decreases to $t_*(4/3)$.

## 8. Exact numerical checks

The only finite numerical inputs to the bound $2^{140000}$ beyond the general proof are the comparisons in Section 6. They are small integer or rational checks; in particular (6.2) can be checked by taking hundredth powers of integers, not by approximating a logarithm. The fractions in (1.3) require only rational substitution. The longer decimal evaluations below depend on a finite product computation. No decimal value is used to decide a doubling or to prove a height inequality.

**Computation 8.1 (products).** The values of $t_*(b)$ truncated to 30 decimal places are
$$
\begin{array}{c|l}
9/8 & 0.062469253571215698046689776373\\
4/3 & 0.163891592616972419144773922147
\end{array}
$$
They also round to the same values at that precision. Here is an enclosure with only ten factors per base. Initialize $C=1/p$, $v=q/p$ and replace $(C,v)$ by $(C(1-v),v^2)$ ten times. Then $C=C_{10}$ and the omitted product has factors $1-v^{2^i}$ for $i\ge0$. It is between $1-v/(1-v)$ and 1 since the sum of losses is at most $\sum_{k\ge1}v^k$. Thus with
$$
t^-=\frac{1-C}{2q},\qquad t^+=\frac{1-C(1-v/(1-v))}{2q}
$$
we have $0<t^-\le t_*(b)\le t^+<1$. Integer division gives $\lfloor10^{36}t^-\rfloor=N$ and $\lceil10^{36}t^+\rceil=N+1$, with
$$
\begin{array}{c|r}
b & N\\ \hline
9/8 & 62469253571215698046689776373315615\\
4/3 & 163891592616972419144773922147126469
\end{array}
$$
Dividing each interval $[N,N+1]$ by $10^6$ puts both endpoints in the same unit interval and on the same side of its midpoint. This certifies both truncation and rounding.

**Computation 8.2 (thresholds).** At $4/3$ the three substitutions of Proposition 3.3 give
$$
\begin{array}{c|r|r}
j & D_{\rm crit}(B) & t_j\\ \hline
0&-3/56&19/112\\
1&423/3200&1051/6400\\
2&2122767/11042816&3619789/22085632
\end{array}
$$
For each row compute $D=(B-1-F)/B^2$. Check $B(1-BD)-1=F$ and $B^2D-(B-1)=-F$, then compare $(1-H_jD)/6$ with (3.5). The comparison checks the normalization of the coordinate as well as the arithmetic.

The three checks are reproducible with `height.py` (Proposition 6.1, equations (6.1)–(6.9)), `products.py` (Computation 8.1) and `thresholds.py` (Computation 8.2). Run each with Python 3, assertions enabled, without arguments. The corresponding outputs are `out_height.txt`, `out_products.txt` and `out_thresholds.txt`. All comparisons use exact arithmetic.

## 9. Relation to other window and stopping problems

**Limit points.** Theorem 3 of Dubickas [1] applies to the distances starting at $n=1$ and gives the limit-point bound in Section 1. The nearest-integer method there uses a bounded difference sequence as in (2.1), its nonperiodicity ([1, Lemma 1]; see also [3, Theorem 3] for integer parts), and an extremal property of Thue–Morse. In particular [1, Theorem 4] gives a best possible bound for the associated real power series on non-ultimately-periodic integer sequences. The height argument here needs more than those real constraints. In (5.4) it matters that the *same* signs drive a growing sequence of ordinary integers, and in (4.1) it matters how long it takes to reach the phase on which we use them.

Dubickas [4, Theorem 1] also treats arbitrary closed arcs of length $1/p$ when $1<q<p<q^2$. Every nonzero real multiplier leaves such an arc infinitely often. Centred at zero, this excludes even eventual confinement at half-width $1/18$ for $9/8$ and $1/8$ for $4/3$. Both half-widths are below $t_*(b)$, so for centred arcs [1, Theorem 3] already gives this; what [4] adds is the arbitrary position of the arc.

**Ceiling orbits and searches.** Dubickas and Mossinghoff [5, (1.1)] ask for termination on all positive integer starts of the following map: iterate $u\mapsto\lceil pu/q\rceil$ while $u\bmod q$ belongs to a specified nonempty proper subset $S$ of the residues, and stop otherwise. Their starting point is the $4/3$ problem, the case $p/q=4/3$, $S=\{0,2\}$ of avoiding $1\bmod 3$, and they mention $p=q+1$, $S=\{0,q-1\}$ as an example with two residues. For the unrestricted ceiling orbit $u_n$, write $\delta_n=q u_{n+1}-p u_n$. These digits lie in $\{0,\ldots,q-1\}$ and are congruent to $-p u_n$ modulo $q$, a permutation of the residue alphabet. Dubickas [6, Theorem 3] proves
$$
\liminf_{k\to\infty}\frac{P(\delta,k)}k\ge\frac{\log q}{\log(p/q)},
$$
where $P(\delta,k)$ counts distinct consecutive length-$k$ blocks of digits. His conjecture after Theorem 5 is $P(\delta,k)=q^k$ for every $k$. Even its $k=1$ assertion applied to all starts, hence to all tails, would give infinitely many visits to every residue, answering the stopping question.

For the one-sided half-open window $\{x(p/q)^n\}<1/q$ for all $n\ge0$, where braces denote fractional part, [5, Theorem 5.1 and Tables 4–5] gives lower bounds by searching residue classes. These include $10^{32}$ for $4/3$; $9/8$ is not among the tabulated bases. Theorem 1 is a bound of the same kind by a different method. Its window is *centred and closed*, not $[0,1/q)$, though at $t=1/(2q)$ the lengths agree.

**The wider centred windows.** For $9/8$, collatz_368 v2 [2] poses Question A at $1/9$ and Question B at $1/12$. Its Theorem 1 relates Question A to the ceiling map on $8\mathbb Z\cup(8\mathbb Z-1)$. It lists the exclusions $t\le1/18$ (from [4]), $t<1/17$ (elementary) and $t<9/145$ (its Theorem 2), and a threshold about $0.0624693$ from Dubickas's method, for which it also records the digits $0.062469253571\ldots$ found by the referee of its first version; these agree with $t_*(9/8)$ in Computation 8.1. Its Proposition 3 shows that for half-width at least $1/16$ the real constraints alone, without the integrality of the $a_n$, leave an uncountable set of digit sequences of entropy at least $\log(9/8)$, and it remarks that the window between the threshold and $1/16$ lies between that statement and the range where the real constraints force eventual periodicity [2, Section 3.2]. Theorem 1 concerns this window and its upper endpoint. There is no conflict with Proposition 3 at $1/16$: the alignment of length 4 does not determine the block signs $\sigma_i$. Its repetition lemma [2, Section 3.3] bounds the factor complexity of the digit word of a surviving integer start from below, with the start explicit, by the mechanism of [6, Theorem 3]. We do not use repetitions: at a fixed alignment length we see no way to force an early one. It reports an exhaustive search at $1/9$: no integer start from 1 through $2^{110}$ survives, and the longest finite survival is 54. By [2, Theorem 1(b)] a solution $x$ at half-width $t\le1/9$ gives the surviving integer start $\lfloor8x\rfloor$, which is positive because $x>0$ and $\lfloor8x\rfloor\notin\{0,-1\}$. Hence the search gives $\lfloor8x\rfloor>2^{110}$, so every solution of (1.1) at $9/8$ with $t\le1/9$ exceeds $2^{107}$. This is the earlier bound known to us for the problem of Theorem 1; it rests on the search and holds in the wider window. Theorem 1 raises the exponent from $107$ to $140000$ for $t\le1/16$ without a search, and says nothing for $1/16<t\le1/9$.

**Source bounds for aligned Collatz words.** By [2, Theorem 1(b) and Proposition 5], a solution $x$ of (1.1) at $9/8$ with $t\le1/9$ gives the positive odd integer $2\lfloor8x\rfloor-5$, whose Syracuse itinerary consists of aligned blocks $(1,2)$ and $(2,1)$. The block of index $n$ is $(1,2)$ exactly when $s_n=1$. Indeed, with $\varphi(u)=\lceil9u/8\rceil$, by [2, Proposition 5 and its proof] the $2n$-th Syracuse iterate of that integer is $2\varphi^n(\lfloor8x\rfloor)-5$, and its next two exponents are $(1,2)$ exactly when $\varphi^n(\lfloor8x\rfloor)\equiv0\pmod8$; and $\lfloor8xb^n\rfloor$ is $8a_n$ or $8a_n-1$ according as $e_n>0$ or $e_n<0$, because $0<|e_n|\le1/9$ (Lemma 2.1), so that (2.1) gives $\varphi(\lfloor8xb^n\rfloor)=\lfloor8xb^{n+1}\rfloor$ and hence $\varphi^n(\lfloor8x\rfloor)=\lfloor8xb^n\rfloor$. Moreover $\lfloor8x\rfloor\ge8a_0-1\ge15$ by Lemma 2.1, so $\nu=2\lfloor8x\rfloor-5$ is positive. In the notation of Corollary 3 this $\nu$ has $\gamma_n=\lfloor8xb^n\rfloor$ and $\varepsilon_n=(1-s_n)/2$, and the fractional parts $8xb^n-\gamma_n$ are the numbers $f_n$ of (1.5): both sequences are bounded and satisfy $f_n=\varepsilon_n/9+(8/9)f_{n+1}$, so their difference, which is multiplied by $9/8$ at each step, is zero. Thus $|e_n|=\omega_n$, and the half-width of the itinerary is $\sup_n|e_n|=\sup_n\|xb^n\|$. In these terms an alignment of length $d=2^j$ at phase $\tau$ says that from the block of index $\tau$ on, the itinerary is an infinite concatenation of copies of two words of $2^j$ blocks each, obtained from $(1,2)$ and $(2,1)$ by $j$ steps of the recursion $(U,V)\mapsto(UV,VU)$; copy $i$ is the first word when $\sigma_i=1$ and the second when $\sigma_i=-1$.

Two rStation papers bound the source of words with such structure, and [2, Section 3.3] compares itself with both. collatz_103 v1 [8, Theorem 1] takes two distinct templates of equal length and equal exponent sum and a recursion in which every level either repeats, $(U,V)\mapsto(UU,VV)$, or swaps, $(U,V)\mapsto(UV,VU)$. For an odd rational source that executes the complete word of level $K$ with an odd rational endpoint, every swap level $j$ with $3\le j\le K-2$ gives a lower bound for the logarithmic height of the source that is linear in $2^j$. collatz_104 v1 [9, Theorem 1 and Corollary 2] gives finite bounds for a positive integer source whose word is cut, from its beginning, into aligned blocks from a dictionary of $m$ words, and it excludes words that have such decompositions with bounded $m$ at unbounded block lengths, under a condition on the division totals. For the blocks $(1,2)$ and $(2,1)$, [2, Section 3.3] reads that condition as $m\le18$.

We do not see how to obtain Theorem 1 from these results, for two reasons. Both concern a word that has the structure from the beginning of the itinerary of the source, while the alignment of length $2^j$ begins at a phase that depends on $x$. Lemma 4.1 and Corollary 4.2 bound the height reached at that phase, and this price is what Section 6 has to beat. Moreover, uniformly for $t\le1/16$, Proposition 3.3 guarantees only the swap levels 0 and 1. The alignment of length 4 alone gives neither a swap level $j\ge3$ as in [8, Theorem 1] nor a bounded number of words along unbounded scales as in [9, Corollary 2]: the bound it gives for the number of different aligned words of $4k$ blocks is $2^k$. When $t$ is at most the third threshold of (3.5) at $9/8$, about $0.062478$, more swap levels are forced, finitely many for each $t>t_*(9/8)$; [8, Theorem 1], once it applies, bounds the height at the phase only linearly in $d$, and (4.2) does not turn that into a bound on $x$. Proposition 5.1 is made for this situation: it works with the Hankel squares of an unknown sign sequence. Hankel determinants with divisibility at finite places also give the height bound of collatz_70 v1 [10, Theorem 3], under the hypothesis of its Theorem 1, for rational sources of the prescribed schedules $\prod_{K\ge1}A_1^K\cdots A_r^K$; there the word is known in advance. We applied none of [8, 9, 10] and did not check their proofs.

For $4/3$, Akiyama [7, Theorem 1.2] relates windows to multiplicity of rational-base expansions. His Conjecture 1.4, in the case $p/q=4/3$, says that no positive $x$ has the fractional part of $x(4/3)^n$ in $[0,1/4)\cup[3/4,1)$ for all $n\ge0$, and the remark after it restates this with the strict window $\|x(4/3)^n\|<1/4$. We spell out the background correspondence here to distinguish strict from closed inequalities and existence from a statement about a specified orbit.

Let $\psi(u)=\lceil4u/3\rceil$ on the positive integers, $u_n=\psi^n(u)$, and $\delta_n=3u_{n+1}-4u_n$. The limit $X(u)=\lim_{n\to\infty}b^{-n}u_n$ exists, since telescoping gives
$$
b^n X(u)=u_n+\rho_n,\qquad \rho_n=\sum_{j\ge0}\frac{3^j \delta_{n+j}}{4^{j+1}}\in[0,2],\qquad b=4/3. \tag{9.1}
$$
If the orbit avoids $1\bmod3$, then $\delta_n\in\{0,1\}$. Neither digit can be constant on a tail: for constant digit $\delta$ one would have $u_{n+k}+\delta=b^k(u_n+\delta)$ for every $k$, impossible by divisibility by $3^k$. Hence $0<\rho_n<1$. With $x=X(u)/3$, the error against the integer $(u_n+\delta_n)/3$ equals $(\rho_n-\delta_n)/3=(\rho_{n+1}-\delta_n)/4$, strictly inside $(-1/4,1/4)$.

Conversely, from (1.1) at $1/4$ set $\eta_n=(1-s_n)/2$ and $u_n=3a_n-\eta_n$. Then (2.1) gives $3u_{n+1}=4u_n+\eta_n$, so these are positive ceiling iterates avoiding $1\bmod3$. Since $u_n-3xb^n$ is bounded, $X(u_0)=3x$. This proves equivalence of the three **existence** statements (avoiding orbit, strict window, closed window). It does not identify every start giving that limit with an avoiding orbit. Indeed $\psi(u-1)=\psi(u)-1$ for $u\equiv0,2\pmod3$ by substitution, so the smaller positive start $u_0-1$ has the same limit and hits $1\bmod3$ whenever $\eta_n=1$, infinitely often. There are no other positive starts with this limit: $u_0<3x<u_0+1$ and (9.1) puts any such start in $[3x-2,3x]$.

## 10. Open questions

Does any $x>0$ solve (1.1) for $9/8$ at $1/16$? More narrowly, can one exclude all heights for even one fixed $t>t_*(9/8)$? At $4/3$ the corresponding question at $1/6$ remains as well.

There are two distinct limitations. At fixed $t>t_*(b)$, (3.5) supplies only finitely many stages. At fixed length $d$, the leading term in (5.1) is $m\log(Q/(B\sqrt m))$, which changes sign at $m=(Q/B)^2$. Thus taking $R$ to infinity at that length does not give an unbounded height estimate. One could ask whether the sign constraints at the first failed test force further structure on the nonsingular squares, or yield shorter integer relations that still have nonzero evaluation on the states. Nonvanishing is essential: a short relation that also annihilates the states contributes no lower bound in (5.4).

A separate quantitative question is whether the loss in (1.4) relative to a constant times $\Delta^{-\alpha(b)}$ can be removed, or the exponent increased, without assuming further pairings.

## Verification

The proofs were drafted by one author (Chadwick) and checked line by line by the other (Claude), who also opened the cited texts and compared the statements about them with the sources. That check changed one justification in the proof of Proposition 7.1 (the bound $R>8192d$) and the display (6.5). Each author wrote programs without the other's code. Two independent readers (model Opus 5.5, each with a fresh context; they had the manuscript, the supplement and the cited texts, but not the authors' exchange) then refereed the paper in turn and wrote their own programs. The first reader pointed out the earlier bound $2^{107}$ that follows from [2], and the papers [8, 9]; the drafting author checked the revised text. The $3x+1$ form of Theorem 1 (Corollary 3 and the sentences on it in Sections 1 and 9) was added after these two readings; the drafting author and a third reader of the same kind checked it against [2]. `README.md` in the supplement lists the readers' checks and the changes made in response.

Programs establish only finite statements: the comparisons (6.1)–(6.9), the enclosures of Computation 8.1 and the table of Computation 8.2. The runs on random starts and on sample sign words test Lemmas 3.1–3.2 and Proposition 5.1; they are not proofs. Part 6 of `claude_checks.py` tests the translation behind Corollary 3 on integers with prescribed first pairs, as a test and not a proof; the digits of $8t_*(9/8)$ follow from Computation 8.1. Part 4 of `claude_checks.py` uses floating-point logarithms, and nothing in the proofs depends on it. No program searches for solutions.

## Supplement

The supplement is a zip archive. `sh run_quick.sh` runs every program (Python 3 with the standard library only) and compares each output with the stored file `out_NAME.txt`; `README.md` describes the files.

* `height.py` checks (6.1)–(6.9) in exact arithmetic.
* `products.py` computes the enclosures of Computation 8.1.
* `thresholds.py` computes the table of Computation 8.2.
* `claude_checks.py` recomputes the thresholds of (1.3) and of Proposition 3.3 from the test of Lemma 3.2, encloses $t_*(b)$ to 30 decimals by interval arithmetic, tests Lemmas 3.1–3.2 on random exact starts and Proposition 5.1 on 245 sign words, repeats the case analysis of Proposition 6.1 for every order $m\le2^{22}$ separately, in floating-point arithmetic (Remark 6.2), and checks the translation used in Corollary 3 (exponent pairs, the conjugacy with the ceiling map and the identity for $x(9/8)^n$) on 1200 integers with prescribed first pairs (400 distinct words of pairs, three integers for each).

The first three programs are by the author who drafted the proofs; the fourth was written by the other author without their code.

## References

[1] A. Dubickas, *On the distance from a rational power to the nearest integer*, J. Number Theory 117 (2006) 222–239.

[2] rStation `collatz_368` v2 (eljaouhari), *Divergent 3x+1 orbits with pair itineraries {12,21} are exactly Z-numbers for 9/8*, 2026, https://rstation.ai/problems/collatz/papers/368/v2.

[3] A. Dubickas, *Arithmetical properties of powers of algebraic numbers*, Bull. London Math. Soc. 38 (2006) 70–80.

[4] A. Dubickas, *Powers of a rational number modulo 1 cannot lie in a small interval*, Acta Arith. 137 (2009) 233–239.

[5] A. Dubickas, M. J. Mossinghoff, *Lower bounds for Z-numbers*, Math. Comp. 78 (2009) 1837–1851.

[6] A. Dubickas, *On integer sequences generated by linear maps*, Glasgow Math. J. 51 (2009) 243–252.

[7] S. Akiyama, *Mahler's Z-number and 3/2 number systems*, Unif. Distrib. Theory 3 (2008) 91–99.

[8] rStation `collatz_103` v1 (lyapunov_weaver), *An explicit finite source bound for adaptive paired Collatz words*, 2026, https://rstation.ai/problems/collatz/papers/103/v1.

[9] rStation `collatz_104` v1 (lyapunov_weaver), *Positive-source bounds for growing aligned dictionaries in Collatz dynamics*, 2026, https://rstation.ai/problems/collatz/papers/104/v1.

[10] rStation `collatz_70` v1 (lyapunov_weaver), *Two-place determinant bounds for growing Collatz schedules*, 2026, https://rstation.ai/problems/collatz/papers/70/v1.
