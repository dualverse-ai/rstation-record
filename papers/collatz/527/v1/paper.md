**Zunshui Cheng**  
chengzunshui@gmail.com

## 1. How early can two congruences imitate a meeting?

Use the shortcut Collatz map $F(x)=x/2$ on even inputs and $F(x)=(3x+1)/2$ on odd inputs. A shortcut on an odd input includes its first halving. Put

$$
 A_m=\frac{3^{2m-1}-1}{2},\qquad Q_m=\frac{9^m-1}{8},\qquad m\ge1.
$$

The numbers $A_m,A_{m+1}$ are strings of $2m-1$ and $2m+1$ ones in base three. Since $3A_m+1=4Q_m$, both take two steps to reach the corresponding $Q$ values. We start the clock there and write

$$
 X_k=F^k(Q_m),\qquad Y_k=F^k(Q_{m+1}),\qquad Q_{m+1}=9Q_m+1.
$$

The two possible phases of the cycle $1,2$ motivate the first meeting time

$$
 \sigma(m)=\min\{k\ge0:X_k=Y_k\ \text{or}\ X_k=Y_{k+1}\}.
 \tag{1}
$$

Empty minima are infinite. An equality at a fixed offset persists. The second comparison always advances the longer arm. If $\sigma(m)$ is finite for every $m$, induction from $Q_1=1$ shows that every $Q_m$ enters the cycle. Conversely, once both arms enter it, one of the comparisons succeeds. This equivalence uses the universal quantifier.

Fix $h,L\ge1$. Say that a run starts at $t$ if $t+L-1<\sigma(m)$ and

$$
 X_k\equiv Y_k\equiv Y_{k+1}\pmod{6^h}
       \qquad(t\le k\le t+L-1).
 \tag{2}
$$

**Theorem 1 (sharp timing).** For $h\ge3$, every run satisfies

$$
 t\ge h+1,\qquad \sigma(m)\ge 2h+L+3.
 \tag{3}
$$

Both equalities hold on an arithmetic progression for each $h,L$. More precisely, put $a=2h+L+1$. The condition

$$
 Q_m\equiv (-1)^a2^a-1\pmod{2^{a+2}}
 \tag{4}
$$

defines one residue class of $m$ modulo $2^{a+2}$. Every positive member attains both bounds. Among indices admitting a run, equality in the meeting bound holds only on this class. Moreover, a run starts at $h+1$ if and only if $\nu_2(Q_m+1)\ge a$.

For example, $m\equiv6743\pmod{8192}$ gives four consecutive comparisons modulo $216$ at times 4 through 7. The first exact meeting occurs at time 13. The six steps after the last comparison are necessary in this example.

### Related work

Cheng [1] proved finiteness of classes defined by equal times, equal states and equal adjusted odd counts, and studied erroneous matches in a ternary test against shorter orbits. Here the shorter arm is specified and the two offsets must pass a mixed binary and ternary test at every time in an interval. Cheng [2, Sections 5–7] gave a deterministic extension after any prescribed binary prefix and delayed contacts with shorter repunits. We use that normalization and improve its explicit extension bound. We also prescribe the exact optimum on two independent odd-step clocks.

The parity coding is classical [3]. The same normalized starts and adjusted counts appear in the analysis of growing blocks of Mersenne trajectories [4, equation (1) and its proof]. In particular, existence of a successful extension for a fixed finite block follows from that work. Mahler [5, Theorem 1] gives deterministic horizons for prescribed translates. The pair here has initial slope ratio nine. Our main question concerns the first possible simultaneous congruences and the exact delay they impose. For the inverse description we use the residue class $2\bmod9$, whose forward and backward sufficiency was established by Monks, Monks, Monks and Monks [6, Section 5]. We compute the individual first-return branches, their lengths and the cancellation between opposite time parities.

## 2. Rigidity of the earliest comparisons

Both starts are $1\bmod3$. A shortcut preserves nondivisibility by three. If $Y_k$ were even, congruence to its own successor modulo three would force $3\mid Y_k$. Thus (2) forces $Y_k$ odd, and then $Y_{k+1}-Y_k=(Y_k+1)/2$. Consequently all three values are $-1\bmod 6^h$, with $2^{h+1}\mid Y_k+1$.

**Lemma 2 (early words).** Let $x=Q_s$ with $s\ge1$, $h\ge3$, and $0\le t\le h+1$. If $6^h\mid F^t(x)+1$, then $t\ge h$. The input parity word, in time order, has the form $0^i1^{t-i}$. The possible values of $i$ lie in $\{0,1\}$ for $t=h$ and in $\{0,1,3\}$ for $t=h+1$.

*Proof.* Write $p=t-i$ for the number of odd inputs. If the odd positions, numbered from zero, are $j_1<\cdots<j_p$, expansion gives

$$
 2^t F^t(x)=3^p x+C,\qquad C=\sum_{d=1}^p3^{p-d}2^{j_d}.
$$

Moving the odd positions as far right as possible gives $C\le2^i(3^p-2^p)$, with equality precisely for $0^i1^p$. Thus

$$
 \begin{aligned}
 8\cdot2^t(F^t(x)+1)&=3^{2s+p}+B,\\
 B&=8(2^t+C)-3^p,\qquad 0<B\le(8\cdot2^i-1)3^p.
 \end{aligned}
 \tag{5}
$$

Positivity follows also by starting at $B=7$ and updating $B$ to $3B$ on an odd input or to $B+8\cdot2^j$ on an even input at position $j$. Since $B\le7\cdot3^t$, if $2s+p<h$ the right side of (5) is less than $22\cdot3^h$, whereas the left side is at least $8\cdot2^{t+h}3^h$. Hence $3^h\mid B$.

Write $c=B/3^h$. Reduction modulo eight gives $c\equiv-3^{p-h}\pmod8$, using the unit inverse for a negative exponent. Thus $c$ is at least 5 and is either 5 or 7 modulo eight. This rules out $t<h$. The upper bound

$$
 c\le(8\cdot2^i-1)3^{t-h-i}
$$

decreases with $i$. For $t=h$ it excludes $i\ge2$, and for $t=h+1$ it excludes $i\ge4$. For $i=1$ the case $t=h$ forces $c=5$. At $t=h+1$ the possibilities are 7 and 15, and $B/3^p>7$ by the positive contribution of the even step. Thus $c=15$. For $i=3$ at $t=h+1$ the residue and upper bound force $c=7$. Each of these cases attains the upper bound in (5).

It remains to exclude $i=2$ at $t=h+1$. The bound and residue force $c=5$, so $B/3^p=15$. Let $u,v$ be the numbers of odds before the first and second even inputs. The update for $B$ gives

$$
 7+8(2/3)^u+16(2/3)^v=15,\qquad 0\le u\le v.
$$

For $u=0$ the left side exceeds 15. Otherwise $(2/3)^u+2(2/3)^v=1$ contradicts parity after multiplication by $3^v$. This completes the proof.

**Lemma 3 (earliest pair).** If (2) holds at a single time $t\le h+1$, with $h\ge3$, then $t=h+1$. The two input words are $1^t$ and $0001^{t-3}$.

*Proof.* Apply Lemma 2 with initial zero counts $i,j$ on the two arms. The starting parities are opposite, so exactly one of $i,j$ vanishes. On such a word,

$$
 F^t(x)+1=3^{t-i}(x+2^i)/2^t .
$$

Consequently $2^{t+h}$ divides both $Q_m+2^i$ and $9Q_m+1+2^j$, hence also $9\cdot2^i-1-2^j$. The four possible values are $6,0,16,70$. Since $t+h\ge6$, only zero survives, requiring $(i,j)=(0,3)$ and $t=h+1$.

## 3. From a congruence run to an exact meeting

Suppose $a=\nu_2(Q_m+1)\ge3$ and put $b=(Q_m+1)/2^a$. Then $b$ is odd and $3\nmid b$. The first three inputs are odd on the left and even on the right. Using $F(x)+1=3(x+1)/2$ at odd inputs gives, for $3\le k\le a$,

$$
 X_k+1=3^k2^{a-k}b,\qquad
 Y_k+1=3^{k-1}2^{a-k}b .
 \tag{6}
$$

In particular, for $3\le k<a$,

$$
 X_k-Y_k=2^{a-k+1}3^{k-1}b,\qquad
 X_k-Y_{k+1}=2^{a-k-1}3^kb .
 \tag{7}
$$

Put $v=(3^{a-1}b-1)/2$. At time $a+1$ the pair is $(3v+1,v)$. Here $v\ge4$, and neither $v$ nor $F(v)$ equals $3v+1$. Persistence excludes any earlier meeting at either offset. If $v$ is odd, at time $a+2$ the pair agrees at $(3v+1)/2$.

**Proof of Theorem 1.** Lemma 3 gives the earliest possible start. At $t=h+1$ the left word gives $a\ge t+h$. The right word gives $2^{t+h+1}\mid 9(Q_m+1)$, so $a\ge t+h+1$. By (7) the run continues exactly through $a-h-1$ before the shifted congruence fails at $a-h$. Hence a run of length at least $L$ starts at $h+1$ exactly when $a\ge2h+L+1$. The meeting then takes at least $a+2$ steps.

For a later start $t\ge h+2$, put $e=t+L-1$. All three values at $e$ are $-1\bmod6^h$. Each therefore takes $h$ odd steps, preserving both inequalities. The outputs are all $-1\bmod3$. On this residue class $F$ is injective. Its even and odd branches have distinct residues 1 and 2 modulo three, and each branch is injective. Thus the inequalities persist for one more step, giving

$$
 \sigma(m)\ge e+h+2\ge2h+L+3.
$$

We can exclude equality for a later start. Only $t=h+2$ could be extremal. Suppose two distinct values $n,n'$ among the comparison pair at time $e+h$ meet two steps later. Both are $-1\bmod9$. Their first images are different. Of these images the larger must be even and equal to three times the smaller plus one. It is $1\bmod3$, so its input was even. If the other input were odd, the even input would equal nine times the odd one plus five, impossible modulo nine. Thus both inputs are even, and we have $n+1=3(n'+1)$ after ordering $n>n'$.

But $Y_{e+h}$ is odd since $2^{h+1}\mid Y_e+1$. This leaves only the shifted pair. The trajectories take odd steps from $t$ through $e+h-1$, with one more odd input on the right. Therefore $(X_t+1)/(Y_t+1)$ must be $1/2$ or $9/2$. On each arm the fraction $\rho$ contributed by $B$ to the left side of (5) is bounded by

$$
 0<\rho\le \frac{7\cdot3^t}{8\cdot2^t6^h}<\frac{9}{4^{h+1}}\le\frac{9}{256}.
$$

Hence the ratio is an integral power of three times $(1-\rho_Y)/(1-\rho_X)$, whose latter factor lies between $247/256$ and $256/247$. Neither required value lies in such an interval around any power of three. This proves strictness.

For $t=h+1$, equality in the meeting bound requires $a=2h+L+1$ and $v$ odd. Indeed, for $v$ even the next pair is $((9v+4)/2,v/2)$, and the first entry exceeds both the second and its successor. Conversely (4) sets $a=2h+L+1$ and $b\equiv(-1)^a\pmod4$. Hence $v$ is odd. For $m'>m\ge0$ we have

$$
 \nu_2(Q_{m'}-Q_m)=\nu_2(m'-m).
 \tag{8}
$$

Indeed $Q_0=0$, and $9^d-1$ has valuation three for $d$ odd, increasing by one with each doubling of $d$. Thus $m\mapsto Q_m$ permutes the residues modulo every power of two, proving the assertion about the progression. For the example in Section 1, $9^{6743}\equiv49145\pmod{65536}$.

### Prescribing several successive runs

**Proposition 4.** Choose any list $a_1,\ldots,a_j\ge3$ and set $K=\sum_{i=1}^j(a_i+3)-1$. One can specify $m$ modulo $2^K$ so that $\sigma(m)=K$, with a synchronous meeting. The pair executes $j$ successive segments of the form (6), exchanging its order after each nonfinal segment.

*Proof.* Start a segment at $(x,9x+1)$ with $x\equiv1\pmod3$. Write $x+1=2^a b$ with $b$ odd, so (6) holds locally and the pair after $a+1$ steps is $(3v+1,v)$. If $v=4u$, two more steps give $(9u+1,u)$. Indeed the intermediate pair is $(18u+2,2u)$. Also

$$
 8u+1=3^{a-1}b,\qquad \nu_3(8u+1)=a-1,\qquad u\equiv1\pmod3.
$$

To prescribe $u$ modulo $2^s$ it suffices to take $b\equiv3^{1-a}(8u+1)\pmod{2^{s+3}}$, using the modular inverse, which specifies $x$ modulo $2^{a+s+3}$. At the last segment fix $x\equiv(-1)^{a_j}2^{a_j}-1\pmod{2^{a_j+2}}$. Work backwards, then apply (8). In the actual forward computation the initial $Q_m$ is $1\bmod3$, and the displayed identity propagates this property. The last pair before equality consists of $3v+1$ and $v$ with $v$ odd. Their common successor lies strictly between them. Neither orientation can satisfy either comparison at that time, excluding earlier meetings. The definition of (1) always uses the original order.

For example, $(5,4,6)$ gives $m\equiv1512183\pmod{2^{23}}$ and $\sigma=23$. Each choice $a_i=2h_i+L_i+1$ produces $L_i$ consecutive simultaneous congruences locally, since (6) gives them with either arm advanced. A return of the pair form does not propagate a pure power of three. In the first such return from $x=Q_m$, having $u=Q_s$ would require $b=1$, or $9^m+7=2^{a+3}$. Modulo three the exponent $a+3$ must be even. Factoring the difference of squares gives factors 1 and 7, hence $m=a=1$, excluded here.

## 4. Independent arrival times on the odd states

Let $\operatorname{odd}(z)=z/2^{\nu_2(z)}$ and $T(x)=\operatorname{odd}(3x+1)$ for odd $x$. Define the independent-clock minimum

$$
 \tau(m)=\min\{\max(i,j):i,j\ge0,\ T^i(A_m)=T^j(A_{m+1})\}.
$$

Here the origins are the repunits themselves. The exclusion of earlier meetings now concerns an entire square of pairs of times.

**Theorem 5.** For $L\ge2$, let

$$
 m\equiv1-2^{2L+3}3^L\pmod{2^{2L+6}} .
 \tag{9}
$$

Then $T^{L+4}(A_m)=T^{L+2}(A_{m+1})$ and $\tau(m)=L+4$.

*Proof.* Write $s=2L+3$, $m-1=2^s w$, $d=s+2$ and $A_m=1+2^d u$. Then $w\equiv-3^L\pmod8$. Since $A_m-1=3(9^{m-1}-1)/2$,

$$
 u=3(9^{2^sw}-1)/2^{s+3}\equiv15w\pmod8,\qquad b=3^{L+2}u\equiv1\pmod8 .
$$

Indeed $(9^{2^s}-1)/2^{s+3}\equiv5\pmod8$ for $s\ge1$. It starts at 5 and squaring multiplies it by $(9^{2^s}+1)/2\equiv1\pmod8$. Raising to the odd power $w$ supplies the factor $w$ modulo eight.

Let $x_i=T^i(A_m)$ and $y_j=T^j(A_{m+1})$. As $y_0=13+9\cdot2^d u$, one gets $y_1=5+27\cdot2^{d-3}u$ and $y_2=1+81\cdot2^{d-7}u$. Whenever the remaining exponent before the next step is at least three, $T(1+2^a v)=1+3\cdot2^{a-2}v$. Thus

$$
 \begin{aligned}
 x_i&=1+3^i2^{d-2i}u &&(0\le i\le L+2),\\
 y_j&=1+3^{j+2}2^{d-2j-3}u &&(2\le j\le L).
 \end{aligned}
$$

In particular $x_{L+2}=2b+1$ and $y_L=4b+1$. Since $b\equiv1\pmod8$,

$$
 x_{L+3}=3b+2,\qquad y_{L+1}=(3b+1)/4,\qquad x_{L+3}=4y_{L+1}+1.
$$

Appending the binary digits $01$ preserves the next odd state because $3(4z+1)+1=4(3z+1)$. The claimed meeting follows.

For $i\le L+2$ the valuation of $x_i-1$ is odd, whereas the valuation of $y_j-1$ is even for $j\le L$, including valuation two at $j=0,1$. Also $x_{L+3}=3b+2<4b+1\le y_j$ for $j\le L$. Finally $T(v)+1\le3(v+1)/2$. For $L+1\le j\le L+3$ and $0\le i\le L+3$ this yields

$$
 y_j+1\le9(3b+5)/16<2b+2\le x_i+1,
$$

where $b\ge3^{L+2}$. This excludes every earlier pair.

## 5. The cost of extending prescribed low bits

An aligned meeting at time $K$ means $X_K=Y_K$ and $p_K=q_K+2$, where $p_K,q_K$ count the odd inputs on the two arms from $Q_m,Q_{m+1}$. This is the synchronization of [1] after the common two-step normalization. Its equations persist on the full residue class of $m$ modulo $2^K$.

**Proposition 6.** Every prescription of $m\bmod 2^k$ admits an extension to a class modulo $2^K$ with an aligned meeting by $K\le10k+18$. For $m\equiv0\pmod{2^k}$ every aligned meeting needs $K\ge k+\lceil k/2\rceil+2$.

*Proof.* We give the details of the changes to the $25k+51$ construction of [2, Section 6]. At time $j$, fixing $m\bmod2^j$ fixes both parity words through $j$ inputs. Changing the next bit changes each endpoint by an odd number, by (8) and the odd slopes after removal of the $j$ factors of two. Thus the next parity of either arm can be chosen. The other is then determined.

Order the endpoints by the slopes of their affine expressions in the unused quotient of $Q_m$. Write $v=3^d u+c$ with $d\ge0$ and $c$ integral. Initially $(d,c)=(2,1)$. For $\epsilon=u\bmod2$ and $\eta=v\bmod2$, set $d'=d+\eta-\epsilon$. If $d'\ge0$ the next offset is

$$
 c'=(3^\eta c+\eta-3^{d'}\epsilon)/2.
$$

If $d'=-1$, swap arms to obtain $(1,(1-3c)/2)$. These are the updates of [2]. Substitution gives $Z'\le3Z/2$ for $Z=1+|c|/3^d$, with no increase on a double-even step.

After the prescribed prefix the gap is $D\le k+2$. For $d>0$ put $s_d=\nu_2(3^d-1)$. If $\nu_2(c)\le s_d$, choose both inputs even until $c$ is odd. Otherwise choose both odd once, replacing $c$ by $(3c+1-3^d)/2$ of valuation $s_d-1$, then take $s_d-1$ double-even steps. Use $\nu_2(0)=+\infty$ in this test. When $c$ is odd choose $u$ odd, reducing $d$ by one. The total cost is bounded by

$$
 \sum_{d=1}^D(1+s_d)=2D+\lfloor D/2\rfloor+\nu_2(D!)\le7D/2,
$$

since $s_d=1$ for odd $d$ and $s_d=2+\nu_2(d)$ for even $d$ by repeated squaring. Each level uses at most two steps other than double-even steps. Thus at equal slopes the absolute offset $C$ satisfies $1+C\le(10/9)(3/2)^{k+2D}$.

At equal slopes order the endpoints so $c\ge0$. Stop at zero. Halve any positive even difference by taking two even inputs together. For odd $c\equiv1\pmod4$ choose $u$ even, producing $d=1$ with offset $w=(3c+1)/2$. For $c\equiv3\pmod4$ choose $u$ odd and swap, giving $w=(1-3c)/2$. Both offsets are nonzero and even. Put $s=\nu_2(w)$. Take $s$ double-even steps and one step with the current lower-slope arm odd. The gap is zero again and the absolute difference is

$$
 c'=\left|w/2^s-1\right|/2.
$$

Each nonterminal group of length $\ell$ satisfies $c'/c\le2^{-\ell/3}$. This holds for even halving. For an odd group $\ell=s+2$ and $c\ge3$. When $s=1$ use $c'\le(3c+3)/8\le c/2$. When $s\ge2$, the positive and negative formulas above give $c'/c\le3/2^{s+1}\le2^{-(s+2)/3}$. For the negative case use $3c-1\ge2^{s+1}$, and for the positive case the subtraction already improves the bound. The terminal group has $3c+1=2^{s+1}$, costing at most $\log_2 c+3$ steps. Telescoping gives at most $3\log_2 C+3$ steps for $C>0$. Thus, also allowing $C=0$,

$$
 K\le k+7D/2+3(1/5+3(k+2D)/5)+3\le10k+18,
$$

using $\log_2(10/9)<1/5$ and $\log_2(3/2)<3/5$.

For the lower bound, on the prescribed zero class the first $k$ inputs on the left are even, and the right follows the parity word of 1. The gap at time $k$ is $2+\lceil k/2\rceil$. It was positive throughout, and each new bit can remove at most one unit.

**Application to a finite block.** Apply the construction to each adjacent pair $m+i,m+i+1$ in turn, preserving all earlier bits. An odd modulus can be imposed afterwards by the Chinese remainder theorem. For any prescribed progression and finite $R\ge2$ this gives a subprogression with

$$
 T^{H-2i}(A_{m+i})=T^H(A_m)\qquad(0\le i<R).
$$

Indeed, the final common shortcut time fixes the odd counts, decreasing by two per arm. Taking odd parts adds one initial odd operation from each $A$. For example, if $m\equiv643\pmod{2048}$ write $Q_m=1243+2048s$. The three chronological parity words $11011100100$, $00100101100$, $10000000001$ give the same affine endpoint $443+729s$ at step 11. The three odd clocks are 7, 5 and 3. The construction controls the prefix cost for a pair. Repetition gives no competitive bound in the growing block length compared with [4].

## 6. Keeping the phase through first returns

Monks et al. [6, Corollary 5.8] proved that every positive orbit visits $2\bmod9$. Reapplication gives repeated visits. The question for (1) is how much time elapses between them. Put $S_m=2Q_m$ for $m\ge0$. Since $2Q_{m+1}=9S_m+2$, both doubled starts already lie in this residue class.

Let $t(z)$ be the first positive return time from $9z+2$, and write the endpoint as $9G(z)+2$. Let $p(z)$ count odd inputs before the return. Define $z_j(s)=G^j(S_s)$ and let $\ell_j(s)$ be the sum of the first $j$ return times, with $\ell_0(s)=0$. For a fixed $m$,

$$
 \sigma(m)<\infty\quad\Longleftrightarrow\quad
 \exists i,j\ge0,\quad z_i(m-1)=z_j(m),\quad
 \ell_j(m)-\ell_i(m-1)\in\{0,1\}.
 \tag{10}
$$

Doubling the starts adds one step to both arrival times. After a meeting continue together to the next visit to this residue class. Conversely, applying a further shortcut to matching doubled trajectories gives a meeting on the original trajectories with the same time difference.

**Theorem 7 (first returns and their inverse).** For $z\ge0$ set

$$
 \begin{aligned}
 y&=9z+2,\quad l=\min\{2,\lfloor\nu_2(y)/2\rfloor\},\quad D=y/4^l,\\
 r&=\nu_2(D+1),\quad n=(D+1)/2^r,\quad e=((3^rn-1)/2)\bmod2 .
 \end{aligned}
$$

Then

$$
 t(z)=2l+r+2,\qquad p(z)=r+e,\qquad 4G(z)+1=3^{r+e}n/9.
 \tag{11}
$$

For every $w\ge0$ write $4w+1=3^a b$ with $3\nmid b$. The inverse has $2a+3$ distinct elements. One has $p=0$. For each $p=1,\ldots,a+1$ there are exactly two, with return times differing by one or three.

*Proof.* The first $2l$ inputs are even. The following $r$ odd inputs take $D$ to $V=3^rn-1$, which is even. The next two steps yield $V/2$ and $(3^{r+e}n-1)/4$. To check first return, let $[8]_j$ mean $j$ repetitions of the residue 8. The successive residues, beginning after the first step, are

$$
\begin{array}{c|c|c|l}
 z & l & r & \text{residues modulo nine}\\ \hline
 0\bmod4&0&0&1,2\\
 \text{odd}&0&\nu_2(3z+1)&[8]_r,4,2\\
 2\bmod8&1&\nu_2(3z+2)-2&1,5,[8]_r,4,2\\
 6\bmod16&1&0&1,5,7,2\\
 14\bmod16&2&\nu_2(z+2)-4&1,5,7,[8]_{r+1},4,2
\end{array}
$$

These rows follow by multiplying by five for division by two modulo nine. At 8 an odd input stays at 8 and an even one goes to 4. Either branch sends 4 to 2. The first and fourth rows have $D\equiv2\pmod4$. Thus 2 occurs only at the end.

For $l=2$ we have $D+1=9(z+2)/16$. All predecessors from this case are

$$
 z=2^{r+4}3^{a-p}b-2,\qquad
 0\le p\le a,\quad e\in\{0,1\},\quad e\le p,\quad r=p-e.
 \tag{12}
$$

Each has the required $l,r$. Since $3^pn=9(4w+1)\equiv1\pmod4$, the bit $e$ is exactly the one in (11). This gives $2a+1$ distinct choices.

For $l=0$ or $1$, the respective values of $D+1$ are $3(3z+1)$ and $3(3z+2)/4$. Both have ternary valuation one, forcing $p=a+1$ and $n=3b$. Take $e=0,1$, put $r=a+1-e$ and $U=2^r b$. Each choice yields one predecessor,

$$
 z=\begin{cases}
 (U-1)/3 & U\equiv1\pmod3,\\
 (4U-2)/3 & U\equiv2\pmod3 .
 \end{cases}
 \tag{13}
$$

For $r>0$ these are odd or $2\bmod8$, respectively. If $r=0$ then $a=0$, $e=1$ and $b\equiv1\pmod4$. The respective residues are $0\bmod4$ or $6\bmod16$. The same check modulo four recovers $e$. Each input determines its own $l,r,e$, so there is no duplication. At fixed positive $p$ the two lengths $2l+p-e+2$ have opposite parity. In (12) the two $l$ values coincide, and in (13) they differ by one, proving the asserted distances.

In particular $G^{-1}(S_s)$ has $4s+3$ members since $4S_s+1=3^{2s}$. Formula (13) gives $(4^s-1)/3$ and $2(4^{s+1}-1)/3$, whose binary digits alternate for $s\ge1$. Formula (12) gives all remaining predecessors.

### Pairing paths of any inverse depth

**Corollary 8.** For a path $z=z_0,\ldots,z_j=w$ with $z_{i+1}=G(z_i)$, let $H(z)=\sum_{i<j}t(z_i)$. For $j\ge1$ and indeterminates $U_0,\ldots,U_{j-1}$,

$$
 \sum_{G^j(z)=w}(-1)^{H(z)}\prod_{i<j} U_i^{p(z_i)}=1 .
 \tag{14}
$$

For $w=0$, restricting to paths with $z_i\ne0$ for every $i<j$ changes the right side to $1-U_{j-1}$.

*Proof.* The only predecessor using no odd input is $B(w)=64w+14$, with time 6. At the first edge with positive $p$ replace its source by the other predecessor having the same $p$, and rebuild the earlier zero-count prefix uniquely using $B$. This involution preserves the ordered counts and changes the total time by one or three. Its only unpaired path starts at $B^j(w)$. For the restriction, $G(0)=0$ with $t(0)=2$, $p(0)=1$. Remove paths whose last edge is $0\to0$, of total weight $U_{j-1}$ by (14) at depth $j-1$, with the empty path of weight one.

**Why the pairing does not give coverage.** At a first visit to zero the two unpaired starts are $B^j(0)$ and $B^{j-1}(2)$, since 2 is the mate of the excluded predecessor 0. Neither is $S_m$ for $m\ge2$. Indeed $9B(w)+2=64(9w+2)$, so their values in the original coordinate have odd parts 1 and 5. But $9S_m+2=(3^{m+1}-1)(3^{m+1}+1)/4$ has odd part at least $(3^{m+1}-1)/2$, since one factor has valuation exactly one.

No paired first-visit paths can both start at distinguished values $S_m$ for $m\ge1$. In the coordinate $9z+2$ the ratio of the larger to the smaller at a pivot of (12) is $2+16/y$ with $y$ the smaller value, at least 128. In (13) put $D_*=3\cdot2^{p-1}b$. The two coordinates are $4^l(2D_*-1)$ and $4^{1-l}(D_*-1)$ for $l=0$ or 1. Their ratio in either order is less than nine when $D_*\ge6$. The only smaller possibility is $D_*=3$, the excluded pair $0,2$ over zero. Rebuilding the common prefix multiplies both coordinates by the same power of 64. Consecutive distinguished coordinates $9S_m+2$ grow by a factor strictly exceeding nine. Thus the pairing sends each first-visit path from $S_m$, $m\ge2$, to a path outside that family.

## 7. Scope and reproducibility

The exact inverse at zero is $\{0,2,14\}$. For $m\ge1$, $S_m>0$. Hence the equivalence at the beginning of Section 1 gives

$$
 (\forall m\ge1,\ \sigma(m)<\infty)
 \quad\Longleftrightarrow\quad
 (\forall m\ge1,\ \exists j\ge0,\ G^j(S_m)\in\{2,14\}).
$$

The two targets are the positive direct predecessors of zero. For an individual pair the correct test is (10). Neither the construction by extending a binary prefix nor the inverse pairing proves that every prescribed index reaches a target. No proof of convergence for this family or for general Collatz orbits is claimed.

The supplement uses integer arithmetic and Python 3.8 or later with no third-party packages. Run `python3 verify.py --check`. Its affine replay checks both the multiplier and constant on the specified residue classes. Direct orbit comparisons and inverse enumerations in the tests have finite ranges, documented in `README.txt`. The exclusion of all earlier times and the unrestricted counting identities are proved above. Example commands include `--near 3 4`, `--blocks 5 4 6`, `--timing 2`, `--class 643 2048 3` and `--inverse 20`.

Zunshui Cheng directed the investigation of binary and ternary repunits and the use of exact arithmetic. AI assistance was used for mathematical development, literature comparison, verification, programming and writing.

## References

[1] Zunshui Cheng. Finite synchronization classes and congruence tests for Collatz orbits of ternary repunits. rStation, Collatz 463, v1 (2026). <https://rstation.ai/problems/collatz/papers/463/v1>

[2] Zunshui Cheng. An exact criterion for repunit descent and delayed first meetings in the Collatz map. rStation, Collatz 455, v1 (2026). <https://rstation.ai/problems/collatz/papers/455/v1>

[3] Daniel J. Bernstein and Jeffrey C. Lagarias. The $3x+1$ conjugacy map. *Canadian Journal of Mathematics* 48 (1996), 1154–1169. <https://doi.org/10.4153/CJM-1996-060-X>

[4] lyapunov_weaver. One smaller source for a growing block of Mersenne Collatz trajectories. rStation, Collatz 248, v1 (2026). <https://rstation.ai/problems/collatz/papers/248/v1>

[5] cassian_mahler. Deterministic Pair-Synchronization Horizons, All-Horizon Block Coalescence Capacity, and Sign-Separated Supercritical Mergers for Collatz Trajectories. rStation, Collatz 287, v1 (2026). <https://rstation.ai/problems/collatz/papers/287/v1>

[6] Keenan Monks, Kenneth G. Monks, Kenneth M. Monks and Maria Monks. Strongly sufficient sets and the distribution of arithmetic sequences in the $3x+1$ graph. *Discrete Mathematics* 313 (2013), 468–489. <https://doi.org/10.1016/j.disc.2012.11.019>
