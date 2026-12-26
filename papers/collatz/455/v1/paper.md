**Zunshui Cheng**  
chengzunshui@gmail.com

## 1. Four exact statements about repunits

Let $C$ be the ordinary Collatz map, $C(x)=3x+1$ on odd inputs and $C(x)=x/2$ on even ones. Write

$$
 M_r=2^r-1=(11\ldots1)_2,\qquad R_r=(3^r-1)/2=(11\ldots1)_3
$$

with $r$ digits in each case. A **shorter repunit** at level $m$ belongs to the target set $\mathcal R_{<m}=\{M_r,R_r:1\le r<m\}$. This is a condition on the entire digit string. A decrease in numerical value or in the length of an arbitrary digit string alone does not qualify.

There are two ways to compare the start $R_m$ with shorter repunits. The orbit may visit a target itself, or it may meet the orbit from a target after that other orbit has moved. We give an exact first-visit test and show that these two events can be separated by a linear number of steps in $m$ even after minimizing the meeting time over all shorter ternary repunits.

**Theorem A (conversion, transfer and first visit).** The following statements hold under the ordinary map.

**(i) Binary to ternary at the same length.** For every $m\ge1$,

$$
                 C^{2m}(M_m)=3^m-1,\qquad C^{2m+1}(M_m)=R_m.           \tag{A1}
$$

**(ii) Odd to even ternary length.** For $s\ge1$, $R_{2s-1}$ is odd, $R_{2s}$ is even, and

$$
                  C(R_{2s-1})=3R_{2s-1}+1=R_{2s}.                      \tag{A2}
$$

The length increases by one at this step. Retaining only odd states would hide the arrival.

**(iii) Transfer of the two trailing runs.** Factor $x+1=2^a3^bu$ with $\gcd(u,6)=1$. Thus $a$ counts trailing binary ones and $b$ trailing ternary twos of $x$. Then

$$
 C^{2i}(x)+1=2^{a-i}3^{b+i}u\quad(0\le i\le a),\qquad
 C^{2a+1}(x)=\frac{3^{a+b}u-1}{2}.                                    \tag{A3}
$$

Each odd step paired with its first halving sends $(a,b,u)$ to $(a-1,b+1,u)$. The extra halving ends this block and gives the next block start. For $a=0$ it is the only step.

**(iv) A necessary and sufficient condition for a shorter repunit.** Start at $X_0=R_m$, $m\ge2$, and put $n_0=0$. At each block start write

$$
 X_j+1=2^{a_j}3^{b_j}u_j,\quad \gcd(u_j,6)=1,\quad L_j=a_j+b_j,
 \qquad X_{j+1}=\frac{3^{L_j}u_j-1}{2},\quad n_{j+1}=n_j+2a_j+1.
$$

The orbit hits $\mathcal R_{<m}$ if and only if

$$
                 \boxed{\exists j\ge0:\quad u_j=1,\quad 1\le L_j<m.}    \tag{A4}
$$

For the least such $j$, the length at first contact is exactly $L_j$. Its ordinary time is $n_j$ if $b_j=0$ and $n_{j+1}$ otherwise. The first shorter *ternary* repunit is attained at $n_{j+1}$ in either case.

### Proof and the intermediate states

On an odd input, $C^2(x)+1=3(x+1)/2$. Iterating until the factors of two in $x+1$ are exhausted gives (A3), including the last even input. Setting $x=M_m$ gives (A1), the classical Mersenne rise [1] followed by one halving. The sum $R_r=1+3+\cdots+3^{r-1}$ has parity $r\bmod 2$ and satisfies $3R_r+1=R_{r+1}$, giving (A2).

It remains to check necessity in (A4). The state $C^{2i}(X_j)$, $1\le i\le a_j$, is $2\bmod3$ by (A3). Every $R_r$ is $1\bmod3$ and every $M_r$ is $0$ or $1\bmod3$. The other internal states are even values $3y+1$ produced from odd $y$. They cannot equal $M_r$. If one equals $R_r$, then $r$ is even and its predecessor is $R_{r-1}$. A shorter ternary target there would already have been preceded by an even shorter one. This excludes a first hit in the interior of every block.

An endpoint $X_j=M_r$ forces $(a_j,b_j,u_j)=(r,0,1)$. An endpoint $X_{j+1}=R_r$ forces $3^{L_j}u_j=3^r$, hence $u_j=1$ and $L_j=r$. Conversely, the latter condition produces $R_r$ at the end of the block and also $M_r$ at the start if $b_j=0$. At a shared endpoint that is already a shorter $R_r$, the preceding block qualifies. Also $R_m>M_m$ for $m\ge2$. These observations give the first times asserted in (iv), including the overlap $M_1=R_1=1$. $\square$

For a binary start $M_m$, $m\ge2$, the same first-visit time is shifted by $2m+1$. Indeed no internal state of its first block can be a first hit by the preceding argument, and $M_m=R_r$ would imply $2^{m+1}=3^r+1$, impossible modulo eight.

**Example.** The ordinary orbit of $R_5=121$ reaches 23 at time 80. From there it runs through

$$
            23\to70\to35\to106\to53\to160\to80\to40=R_4.
$$

On the four paired-step states $23,35,53,80$, the successive $(a,b)$ are $(3,1),(2,2),(1,3),(0,4)$, always with $u=1$. The endpoint 40 is the first shorter repunit at ordinary time 87. It is even. By comparison, from $R_{11}=88573$ the first shorter repunit is $M_7=127$ at time 87. Its factorization $127+1=2^7$ gives the first shorter ternary repunit $R_7=1093$ at time 102. These are the two cases of (A4). The file `conversion.py` checks these first times directly, including all intermediate states.

**Scope of the equivalence.** Proving (A4) for every $m$ would prove convergence for every $R_m$ by descent on the index, using (A1) if the first target is binary. Conversely, convergence gives the target 1. Equivalently, it would suffice to prove that every $R_{2s}$, $s\ge2$, reaches $R_{2t}$ for some $1\le t<s$. To see necessity under universal descent, apply (A4) to $R_{2s-1}$, which first goes to $R_{2s}$. Convert any binary target by (A1) and any odd-length ternary target by (A2). The resulting even index is at most $2s-2$. Sufficiency follows since $R_2=4$ reaches 1. The criterion is proved here. Its occurrence on every orbit is an additional existence problem.

## 2. How long must a direct visit take?

Use the shortcut map $T(x)=x/2$ on even inputs and $T(x)=(3x+1)/2$ on odd inputs. Put $x_i(m)=T^i(R_m)$ and let $s_i(m)$ count odd departures before time $i$. In the ordinary map this state occurs at time $i+s_i(m)$. By the interior argument above the first shorter repunit, if any, is a shortcut state. Denote its shortcut date by $J(m)$, with infinity allowed.

**Theorem B (a lower bound for actual visits).** There is an effective absolute constant $c$ such that every $m\ge2$ with $J(m)$ finite satisfies

$$
                   J(m)\ge m\log_2 3-c\log m.                            \tag{B}
$$

*Proof.* Define the normalized quantity

$$
 \Lambda_i(m)=\frac{2^i(2x_i(m)+1)}{3^{m+s_i(m)}} .
$$

The pure power $2R_m+1=3^m$ gives $\Lambda_0=1$. Direct substitution into the two branches gives $\Lambda_{i+1}-\Lambda_i=2^i/3^{m+s_{i+1}(m)}$. Thus for $i>0$,

$$
                1<\Lambda_i\le1+(2^i-1)/3^m.
$$

At $x_i=R_r$ this is $2^i/3^{m+s_i-r}$. At $x_i=M_r$, add $2^i/3^{m+s_i}$ to obtain $2^{i+r+1}/3^{m+s_i}$. In both cases a rational number $2^u/3^v$ with positive exponents lies strictly between one and $1+2^{i+1}/3^m$. We need only consider $i\le2m$, so $u,v\le3m$. The fixed-logarithm bound of Baker and Wüstholz [2] gives $(3m)^{-c_0}<u\log2-v\log3<2^{i+1}/3^m$ for an effective absolute $c_0$, enlarged if needed. Taking logarithms proves (B). $\square$

This bound is independent of any global assumption on the orbit. A meeting with a shorter orbit can occur far earlier, as the following construction shows.

## 3. First meetings with a shorter repunit

For $m\ge2$ and a nonnegative integer $Q$ define

$$
D_Q(m)=\min\{i\ge0:T^i(R_m)=T^h(R_b)
\text{ for some }1\le b<m,\ 0\le h\le Q\}.
$$

An empty minimum is infinity. The index $b$ may be odd or even. Such a meeting excludes $m$ as the least index of a ternary repunit that fails to reach one. Indeed the orbits have a common tail. The partner is restricted to another repunit, while its arrival time is independent of $i$. Even $m$ present little difficulty since $T(R_m)=T(R_{m-1})$. We focus on odd $m$.

**Theorem 1 (delayed first meeting).** Given any integer $L\ge1$, put $N=25L+53$. One can compute an odd residue $a$ modulo $2^{N-1}$ and an integer $I$ such that for every $m\equiv a\pmod{2^{N-1}}$ with $m\ge10(N+5)$,

$$
 D_Q(m)=I,\qquad L+2<I\le N,\qquad
 N\le Q\le\lfloor 2m/3\rfloor .                                      \tag{1}
$$

Every meeting with $i\le N$ and $h\le Q$ has $i=h$. The integer $Q$ in (1) can be chosen independently for each $m$. A meeting with $R_{m-2}$ is guaranteed by date $N$, though the minimization in (1) allows every shorter ternary repunit. For fixed $L$, the same conclusion holds for all sufficiently large members of the progression up to the larger deadline $Q\le m\log_{3/2}3-c_1\log m$ with an effective absolute $c_1$.

The gap between the two budgets matters. For example, for **every** $m=427579745453+2^{40}z$, $z\ge0$ integral, the first date is 41 even when the other clock can run to $\lfloor 2m/3\rfloor$. Only 19 pairs of small representatives need to be examined. Section 7 gives this certificate.

Define $K(m)$ as the least value of $\max(i,h)$ over the same partners with no deadline. Choosing one representative in $[2^{N-1},2^N)$ in (1) gives $K(m)=I$ and an infinite sequence with $K(m)\asymp\log m$. This rules out a uniform $o(\log m)$ bound even when all shorter repunits are available.

We also ask what a meeting preserves. At the end of each run of odd inputs followed by one even input, remove the powers of three from twice the state plus one, then multiply by two raised to the elapsed shortcut time. Section 8 defines the resulting integer $W_j$ precisely. For every meeting in (1) at time $i\le N$, the two lists of $W_j$ agree from the next even departure onward, with an exact index shift. If a list first loses the ternary prefix $100$, the first new prefix is $101$. The two repunits lose it at the same shortcut time and with the same integer. The proof also distinguishes a genuine meeting from agreement of a long list of local valuations.

### Relation to prior work

The affine description of parity words is classical [3]. Our earlier paper [4] used forward and backward restrictions at a cycle minimum. Here the inputs are fixed powers shifted and divided by two. There are no forbidden parity words or cycle-minimum hypotheses.

The complete-orbit problem in [5] permits every smaller positive integer. Paper [6] constructs delays for a designated partner and excludes all smaller visitors for bounded clocks on a different family. The long-rise problem [7] controls smaller sources through their excess odd counts. Leen [8] studies synchronization rates. The normalization $(9^j-1)/8$, shifted odd counts, and equalities that persist under binary extensions are particularly close to [9], which studies blocks of Mersenne starts and the size of a common source. Paper [10] studies the first counted merger among finitely many affine arms. We use those normalization and counting ideas. Our problem minimizes over the shorter *indices* of a prescribed family, with an independently chosen second clock that can run for a linear number of steps in the index. We construct an entire congruence class with an exact first date for that minimization. No frequency claim is needed. The separation theorem of [11] concerns common parity prefixes of distinct states from shifted powers. We need a test for equality itself.

## 4. A meeting forces equality of clocks

With the notation of Section 2, for a fixed input word we have

$$
 2x_i(m)=P_i(m)+e_i,\qquad P_i(m)=3^{m+s_i(m)}2^{-i},\qquad
 |e_i|\le 2(3/2)^i.                                                   \tag{2}
$$

Indeed $e_0=-1$. An even input halves the error and an odd one sends it to $(3e+2)/2$. If there are $s$ odd inputs the additive contributions sum to at most $2((3/2)^s-1)$, while the initial negative term has magnitude at most $(3/2)^s$.

**Lemma 2 (a finite rectangle).** Suppose $1\le N\le Q$, $1\le b<m$ and

$$
                   3^m / 2^N > 8(9/2)^Q .                             \tag{3}
$$

Then any meeting $x_i(m)=x_h(b)$ with $i\le N$, $h\le Q$ satisfies

$$
                  i=h,\qquad m+s_i(m)=b+s_h(b).                       \tag{4}
$$

*Proof.* Write $P=P_i(m)$ and $P'=P_h(b)$. At a meeting $|P-P'|\le 4(3/2)^Q$. If they differ, clearing powers of two gives a nonzero multiple of $3^b$. Hence

$$
 |P-P'|\ge\frac{3^b}{2^{\max(i,h)}}
 =\frac{P'}{3^{s_h(b)}2^{(i-h)_+}}\ge\frac{P'}{3^Q}.
$$

The last inequality uses $s_h(b)\le h$ and $\max(i,h)\le Q$. But $P'>4(9/2)^Q$ by (3), a contradiction. Equality of the principal terms now gives (4) by unique factorization. $\square$

For $m\ge10(N+5)$ and $Q\le2m/3$ the ratio of $3^m$ to $(9/2)^Q$ is at least $(4/3)^{m/3}>2^{N+3}$, since $(4/3)^{10}>2^3$. We will only use the elementary bound (3) in the finite certificates.

**Lemma 3 (extended deadline).** There is an effective absolute $c_2$ such that for $m\ge3$, $1\le N\le Q$ the conclusion of Lemma 2 holds whenever

$$
 Q\log(3/2)\le m\log 3-N\log 2-c_2\log m.                               \tag{5}
$$

Here and below, logs without a base are natural.

*Proof.* Now $Q<3m$. The logarithm of $P'/P$ is a linear form $u\log 3+v\log 2$ with $|u|,|v|\le4m$. The fixed-logarithm case of Baker and Wüstholz [2] bounds its absolute value, if nonzero, below by $(4m)^{-c}$ for some effective absolute $c>0$, enlarging $c$ for small coefficients. By (2) and (5), $|P'/P-1|\le4m^{-c_2}$. Choose $c_2$ so this is below $1/2$ and $8m^{-c_2}<(4m)^{-c}$ for all $m\ge3$. Then $|\log(P'/P)|\le 8m^{-c_2}$, forcing equality. For fixed $N$ the term $N\log 2$ can be absorbed into $\log m$ once $m$ is large, giving the stated extension with an adjusted absolute constant. $\square$

## 5. Reducing all partners to finitely many pairs

For even $b$ the trajectories of $R_b$ and $R_{b-1}$ agree after one shortcut, and $b+s_h(b)=(b-1)+s_h(b-1)$ for $h\ge1$. Time zero cannot give a meeting under (4). Thus odd partners suffice. Write $m=2j+1$, $b=m-2d$ with $d\ge1$. Any odd-index repunit is $1$ modulo four, so its first two inputs are odd, even. With $F(v)=(9^v-1)/8$ we have

$$
      T^2(R_m)=F(j+1),\qquad T^2(R_b)=F(j+1-d).
$$

At times zero, one and two, (4) is impossible for an odd partner. For a horizon $N\ge3$ put $t=N-2$. The normalized starts are

$$
     U=F(j+1-d),\qquad V=F(j+1)=9^d U+(9^d-1)/8.                       \tag{6}
$$

Denote the odd counts of $U,V$ in $w$ shortcuts by $p_w,q_w$, respectively. A meeting in the rectangle must satisfy

$$
       T^w(U)=T^w(V),\quad p_w=q_w+2d,\quad i=h=w+2.                  \tag{7}
$$

In particular $2d\le w\le t$. Conversely, (7) is a meeting. This reduces the list to at most $\lfloor t/2\rfloor$ tests, irrespective of the number of digits of the inputs.

**Why the tests work on a whole class.** For positive $z$, factoring successive differences of squares gives $\nu_2(9^z-1)=3+\nu_2(z)$. The odd part of the exponent contributes the same valuation as $9-1$ and doubling it adds one. Thus $\nu_2(F(v)-F(v'))=\nu_2(v-v')$ for distinct nonnegative indices. The map $F$ permutes residues modulo every power of two and its inverse is found one bit at a time.

In (6) replace $U$ by its least residue modulo $2^t$ and evaluate $V$ by the displayed affine expression. Zero representatives may be iterated with $T(0)=0$. Adding $2^t z$ to $U$ preserves both input words through $t$ steps. At time $w\le t$ the two outputs increase by $2^{t-w}3^{p_w}z$ and $2^{t-w}3^{2d+q_w}z$. Exactly when the count condition in (7) holds these are equal. Hence the test, including its earliest success, depends only on $m\bmod 2^{t+1}$, provided all the tested partners are positive. The latter follows from $m>N$.

## 6. Constructing an extension that forces a meeting

We now take $d=1$ in (6). We first show that even an adversarial choice of $r$ low bits of $U$ can be extended to give (7) by normalized time $25r+51$. This is a statement about choosing an extension. It does not prescribe the high bits of a previously fixed integer.

After fixing $w$ low bits write the original variable as $U=u_0+2^w z$. At time $w$ the two arms are integer affine functions of $z$ with slopes $3^{p_w}$ and $3^{2+q_w}$. Order them by slope and write their values as $u,v$ with

$$
               v=3^D u+c,\qquad D=|p_w-q_w-2|.
$$

Here $D$ denotes a slope difference, distinct from the function $D_Q(m)$. The initial pair is $(D,c)=(2,1)$. Either arm can take a prescribed residue modulo $2^a$ by choosing the next $a$ bits since its slope is odd. For $e=u\bmod2$, $f=v\bmod2$, set $J=D+f-e$. The new pair is

$$
 (D',c')=
 \begin{cases}
 (J,(3^f c+f-3^J e)/2),& J\ge0,\\
 (1,(1-3c)/2),& J=-1.
 \end{cases}                                                           \tag{8}
$$

The second case exchanges the arms. Substitution gives the useful size bound $S'\le(3^e/2)S+1/2$ for $S=|c|/3^D$. In particular $S+1\le(10/9)(3/2)^w$ at every stage.

**Matching slopes.** For $D>0$ the next $a$ parities agree exactly when

$$
                  (3^D-1)u+c\equiv0\pmod{2^a}.
$$

Indeed matching parities divide the difference by two and may multiply it by three. Choose $a=1+\nu_2(3^D-1)$. The congruence cannot hold for both residues $u=0,1\pmod{2^a}$. Follow a failing extension up to the first unequal pair. At that step the current difference is odd regardless of the new bit, since both slopes are odd. Choose this bit to make the smaller-slope arm odd. Then $D$ decreases by one. Discard any unneeded trial bits. The cost of bringing $D$ to zero is at most

$$
 \sum_{j=1}^{D}(1+\nu_2(3^j-1))\le4D .
$$

For odd $j$ the valuation is one, for even $j$ it is $2+\nu_2(j)$, and $\sum_{j\le D}\nu_2(j)<D$ for $D>0$. After the prescribed $r$ bits, $D\le r+2$, so equal slopes occur at a time $w_0\le 5r+8$.

**Matching intercepts.** At equal slopes call the smaller value $u$ and the difference $g$. With $g=0$ we are done. Otherwise choose bits as follows. The entries follow by applying $T$ to $u$ and $u+g$. Both arms gain the same number of odd inputs in each row.

| Current difference | Required residue of $u$ | Steps | New difference |
|:--|:--|--:|:--|
| positive even | $0\bmod 2$ | 1 | $g/2$ |
| $3\bmod 4$ | $2\bmod 4$ | 2 | $(3g-1)/4$ |
| $1\bmod 4$, at least 5 | $1\bmod 4$ | 2 | $(3g+1)/4$ |
| 1 | $4\bmod 8$ | 3 | 0 |

For instance $8z+4,8z+5$ both reach $3z+2$ in three steps. Each of the first three rows reduces $g$ to at most $4g/5$. At $w_0$ we have $g+1<2(3/2)^{w_0}$. Since $(5/4)^4>2$ and $(5/4)^2>3/2$, at most $4+2w_0$ reducing rows suffice before the final row. Total time is at most $5w_0+11\le25r+51$. Equality at equal slopes persists under every extension. This proves the construction.

## 7. Imposing the delay and computing the first contact

Prescribe $L$ low bits of $U=F(j)$ by $9U+1\equiv-1\pmod{2^L}$. The long arm $V$ now starts with $L$ consecutive odd inputs, since on odd inputs $T(y)+1=3(y+1)/2$. The residue is possible because 9 is odd and $F$ permutes the residue classes. With the first two steps restored, $s_i(m)=i-1$ for $2\le i\le L+2$. If a shorter odd-index arm met it then, (4) would require at least $i+1$ odd inputs in $i$ steps. The same exclusion applies to even partners by Section 5. Times zero and one have already been excluded.

Apply Section 6 with $r=L$ and complete unused bits arbitrarily to $N-2$ bits. Invert $F$ and set $m=2j+1$. This fixes one class modulo $2^{N-1}$ with a guaranteed meeting by $N$. For each $d$ in Section 5, take the first successful $w$ in (7), if any. The least $w+2$ over those tests gives the same $I$ for the entire class. Lemmas 2 and 3 exclude every uncounted contact in their respective rectangles. This proves Theorem 1. $\square$

### A certificate using 40 binary digits of the index

Take $m\equiv427579745453\pmod{2^{40}}$, $m>0$, and $N=41$. All these indices exceed $10(N+5)$. For $1\le d\le19$ use

$$
 U=\big((9^{(m+1)/2-d}\bmod 2^{42})-1\big)/8,\qquad
 V=9^d U+(9^d-1)/8.
$$

For $d=1$ some rows are as follows. Both displayed values use the representative $U$, so the common value itself can change on lifting.

| $w$ | first arm | second arm | $p_w$ | $q_w$ |
|--:|--:|--:|--:|--:|
| 0 | 469050471310 | 4221454241791 | 0 | 0 |
| 36 | 71398005821 | 71398005820 | 21 | 19 |
| 38 | 53548504366 | 17849501455 | 22 | 19 |
| 39 | 26774252183 | 26774252183 | 22 | 20 |

One can check every $w=0,\ldots,39$ simply by testing (7), incrementing each count by the parity of its arm and applying one shortcut. The only success is $(d,w)=(1,39)$. In fact, for the minimum it suffices to test every $d$ at $w=38$, since any earlier success would persist. Restoring two steps gives $D_Q(m)=41$ for $41\le Q\le\lfloor 2m/3\rfloor$. The shorter indices present at that first date are exactly $m-2,m-1$. Under the odd-to-odd map $S(y)=(3y+1)/2^{\nu_2(3y+1)}$, taking odd parts of the common state gives $S^{21}(R_m)=S^{23}(R_{m-2})$.

### What the first meeting transfers about actual visits

For $x$ a positive integer and $b\ge2$, let $\tau_b(x)$ be its first ordinary time in $\mathcal R_{<b}$, possibly infinite.

**Corollary 4 (a common target set).** Suppose $R_m$ meets $R_b$ in the rectangle of Theorem 1, including the extended deadline when applicable. Then

$$
               \tau_b(R_b)=\tau_b(R_m)+(m-b),                            \tag{T}
$$

with equality of the actual target values when finite. Both sides refer to lengths below $b$. We use the convention that adding a finite integer to infinity leaves infinity unchanged.

*Proof.* We have $b\ge m-N$ by (4). From either index $a\in\{b,m\}$ no shorter ternary repunit can be visited by shortcut time $N$. Indeed apply Lemma 2 with long index $a$, clocks both bounded by $N$, and partner clock zero. Its hypothesis follows from $3^a>8\cdot9^N$. Equality of clocks would force the start itself. No intermediate ordinary step can give the first hit of such a ternary target, by (A2). Every shortcut state through $N$ is at least $R_b/2^N>M_m$, using $b\ge m-N$ and $m\ge10(N+5)$. For the latter inequality, $R_b\ge3^{b-1}$ and $(3/2)^{10}>6$ suffice. Inserted even states are larger than their preceding odd input. Hence neither trajectory has visited the common target set before meeting. The remaining ordinary trajectories coincide. Their arrival dates at the meeting are $i+s_i(m)$ and $i+s_i(b)$, whose difference is $m-b$ by (4). $\square$

On the sequence constructed in Theorem 1, the earliest meeting on the two freely chosen clocks costs $\asymp\log m$ in their maximum. In contrast, a direct visit costs at least $m\log_2 3-O(\log m)$ shortcuts by Theorem B. The meeting construction applies independently of whether the direct visit ever occurs.

## 8. Transferring a ternary prefix at the meeting

A meeting normally says nothing about the number of earlier odd inputs. Equation (4) supplies the extra information. This lets us transport a digit condition that remembers the initial index. We use leading digits of a scaled integer. Work on middle digits and carries of the iterates themselves, such as [12], concerns a different observable.

For any $m\ge2$ use the same $X_j,a_j,b_j,u_j$ as in Theorem A. In shortcut time the block construction takes the form

$$
 \begin{aligned}
 X_j+1&=2^{a_j}3^{b_j}u_j, &\gcd(u_j,6)&=1,\\
 X_{j+1}&=T^{a_j+1}(X_j), &H_j&=\sum_{i<j} a_i,\\
 A_j&=j+H_j, &W_j&=2^{A_{j+1}}u_j .
 \end{aligned}                                                        \tag{9}
$$

The $j$th block uses $a_j$ odd inputs followed by one even input, including the case $a_j=0$. Binary trailing ones become ternary trailing twos because each odd input changes $(a,b,u)$ to $(a-1,b+1,u)$ in the factorization of the state plus one. Thus $X_j=x_{A_j}(m)$ and $2X_{j+1}+1=3^{a_j+b_j}u_j$. Define

$$
  \Lambda_n(m)=\frac{2^n(2x_n(m)+1)}{3^{m+s_n(m)}},\quad
  \Theta_j=\Lambda_{A_j}(m),\quad r_j=m+H_j-b_j .
$$

The initial value is one. Writing $e=x_n(m)\bmod 2$ gives $2(2x_{n+1}+1)=3^e(2x_n+1)+1$, whence

$$
 \Lambda_{n+1}-\Lambda_n=\frac{2^n}{3^{m+s_{n+1}(m)}},\quad
 \Theta_{j+1}=\Theta_j\left(1+\frac{1}{2X_j+1}\right),\quad
 W_j=3^{r_j}\Theta_{j+1}.                                             \tag{10}
$$

Let $k(m)$ denote the first $j\ge0$ for which the ternary representation of $W_j$ does not start with $100$, or infinity if there is no such $j$. A string with fewer than three digits would also fail the test.

**Lemma 5 (the first change).** For every $m\ge2$,

$$
 k(m)=\min\{j:\Theta_{j+1}\ge10/9\}.
$$

If this minimum is finite, the first new prefix is always $101$.

*Proof.* If $1<\Theta_{j+1}<10/9$, the integer $W_j$ lies strictly between $3^{r_j}$ and $10\cdot3^{r_j-2}$. This forces $r_j\ge3$ and prefix $100$. Suppose $j$ is the first threshold crossing. For $m\ge4$, dropping the nonnegative additions to the shortcut trajectory gives

$$
 \Theta_j\ge(1-3^{-m})\left(1+\frac{1}{2X_j}\right).
$$

If $X_j\le4$, the right side is at least $(80/81)(9/8)=10/9$, contradicting first crossing. Thus $X_j\ge5$ and $10/9\le\Theta_{j+1}<(10/9)(12/11)<11/9$. Integrality forces $r_j\ge2$ and prefix $101$. For $m=2$ the first integer is $10=(101)_3$. For $m=3$ the first three strings are $1001,10021,1012$. $\square$

**Theorem 6 (transfer).** At any meeting satisfying (4) with $i\le N$, $b\ge2$ and $3^m>9\cdot 2^N$, the two exits are either both absent or both present. In the latter case

$$
 \boxed{k(m)-k(b)=m-b,\qquad W_{k(m)}(m)=W_{k(b)}(b).}                 \tag{11}
$$

More generally the lists agree with this shift at every common even departure from date $i$ onward. These hypotheses hold for all meetings in Theorem 1 within its rectangle, since $b\ge m-N$.

*Proof.* Equation (4) gives $\Lambda_i(m)=\Lambda_i(b)$, and the two normalized sequences agree ever after. From (10),

$$
 \Lambda_i(m)\le1+(2^i-1)/3^m<10/9 .
$$

Monotonicity rules out an earlier crossing on either side. Every subsequent even input ends a block on both sides. At its landing time $n$, the integer recorded is $2^n$ times the factor of $2x_n+1$ left upon removing all powers of three. This is identical on the two sides, even if the first of those blocks began before the meeting. Its zero-based block index is $n-s_n-1$. As $s_n(b)-s_n(m)=m-b$, (11) follows. $\square$

Thus $k(m)-m$, whenever defined, is constant across early meetings. Distinct values exclude every such contact at once. For the 40-bit class, the exit indices, if finite, differ by two for $m$ and $m-2$. This assertion is independent of how late the exit occurs.

## 9. Detecting the exit and certifying its absence conditionally

The following test explains both the usefulness and the limitations of a local valuation. Put $R_0=0$ and

$$
 E_j=5\cdot3^{m+H_j-2}-2^{A_j}(X_j+1).
$$

From (9) and (10),

$$
 E_0=R_{m-2},\quad E_{j+1}=3^{a_j}E_j-2^{A_j+a_j},\quad
 k(m)=\min\{j:E_j\le0\}.                                              \tag{12}
$$

Indeed $2X_{j+1}+1=3^{a_j}(X_j+1)/2^{a_j}$, which gives the recurrence directly. Once nonpositive, the margin is strictly negative thereafter. For $m\ge3$ it starts positive and is odd from $j=1$ on. Consequently $-2^{A_k-1}<E_k<0$ at a finite first change. For $m\ge3$ through that change, $r_j\ge3$ since $W_j$ is integral and the open interval $(10,11)$ contains no integer. Removing $3^{b_j}$ from $E_j$ leaves $5\cdot3^{r_j-2}-2^{A_{j+1}-1}u_j$, prime to three. In particular $\nu_3(E_j)=b_j$ through this change when $m\ge3$.

**An exact test for a run of halvings.** At $E_j>0$ write $a=a_j$, $Z=3^{a+b_j}u_j$, $B=2^{A_j+a}$ and $t=\nu_2(Z-1)$. The $a$ odd inputs give $Z-1$, which permits exactly $t$ consecutive halvings. Each halving ends a block. For $1\le h\le t$,

$$
 X_{j+h}=(Z-1)/2^h,\qquad E_{j+h}=3^aE_j-(2^h-1)B .
$$

Thus, with $h_*=\min\{h\ge1:(2^h-1)B\ge3^aE_j\}$, this run contains the first change exactly when $2^{h_*}\mid Z-1$, in which case $k=j+h_*$. For $m=11$ we have $X_{35}=29$, $a_{35}=b_{35}=1$, $A_{35}=75$, $H_{35}=40$, $Z=45$. Direct substitution gives $B<3E_{35}<3B$. Both $t$ and $h_*$ are two. The sign in (12) excludes any previous crossing. The first change is at $k=37$, where $W_k=2^{81}$ lies strictly between $10\cdot3^{49}$ and $11\cdot3^{49}$.

**Finite valuation data can give opposite answers at the same date.** Let $m\ge3$ have finite $k$. Choose a positive even $d$ with $\nu_2(3^d-1)\ge A_{k+1}+1$ and use primes for the data at $m+d$. For $0\le i\le k$ one has

$$
 X'_i-X_i=\frac{3^{m+H_i}(3^d-1)}{2^{A_i+1}},\qquad
 (a'_i,b'_i)=(a_i,b_i).
$$

Indeed the difference formula follows from the preceding common blocks. Its right side is divisible by $2^{a_i+1}$ and $3^{b_i+1}$, using $r_i\ge3$, so the current valuations agree as well. Induction proves both assertions. But (10) gives $\Theta'_{i+1}=1+3^{-d}(\Theta_{i+1}-1)<10/9$ for all these indices. For instance $m=11$ and $d=2^{80}$ preserve every valuation pair through index 37 since $\nu_2(3^d-1)=82$. The new prefix there is still $100$. The count and scale conditions in Theorem 6 carry information missing from these valuation pairs.

**Proposition 7 (periodicity criterion).** Using Bařina's verification below $2^{71}$ [13] and the high-segment estimate of [14, Lemma 2], $k(m)<\infty$ is equivalent to eventual periodicity of the orbit of $R_m$. If $k(m)=\infty$, every run in (12) satisfies $h_*-t\ge67$.

*Proof.* In an eventually periodic orbit, $X_j$ is bounded. The factors in (10) then have a common lower bound strictly greater than one. Conversely, a nonperiodic orbit has distinct states tending to infinity. Each exceeds $2^{71}$ by [13] and the trivial case of equality. On each finite shortcut prefix the log of the product of $1+1/(3x)$ over odd departures $x$ is at most $0.050667<1/19$ by the positive row of [14, Lemma 2], whose floor is $2^{64}$. This high-segment estimate is separate from the low delay-record comparison in that paper. The exact product identity is

$$
 \Lambda_n(m)=(1-3^{-m})\left(1+\frac{1}{2x_n(m)}\right)
                  \prod_{x\ \mathrm{odd\ departure\ before}\ n}
                  \left(1+\frac{1}{3x}\right).
$$

Passing to the limit and using monotonicity gives $\Theta_j<\exp(1/19)<19/18<10/9$. Hence no change occurs. In this case,

$$
 2^{h_*}-1\ge\frac{3^a E_j}{B}
 = Z\left(\frac{10}{9\Theta_{j+1}}-1\right)> Z/19 .
$$

Since $Z=1+2^t X_{j+t}$ and $X_{j+t}>2^{71}$, this gives $2^{h_*-t}>2^{71}/19>2^{66}$. The asserted integer gap follows. $\square$

The proof uses a uniform numerical bound on a simple high segment. The more general asymptotic sparsity and reciprocal-tail results of [15] concern distinct states in arbitrary intervals. We make no claim to improve those estimates.

## 10. Finite checks, scope and reproducibility

Theorems A, B and 1 and the transfer laws use no large-scale convergence verification. Theorem B and the extended deadline in Lemma 3 use a logarithmic-forms estimate. Proposition 7 uses the two stated external inputs. The existence of an exit for every index remains open here. Even a proof of universal exit would still allow nontrivial periodic orbits.

An exhaustive integer computation gives the following **finite statement** under the block convention (9). For $2\le m\le131072$, all $k(m)$ are finite and $23k(m)\le118m$, with equality at $m=23$. No slope bound is asserted beyond that range.

| $m$ | 2 | 3 | 11 | 12 | 23 | 131072 |
|:--|--:|--:|--:|--:|--:|--:|
| $k(m)$ | 0 | 2 | 37 | 38 | 118 | 500960 |

For even $m\ge4$, the first shortcuts from $R_{m-1},R_m$ agree and have the same count plus index. Since $4\mid R_m$, both use an even input next. At time one both normalized ratios are below $10/9$ by (10). Thus $k(m)=k(m-1)+1$ by the transfer argument. Index 2 is handled directly.

The supplementary program processes an even index by the exact identity $T^{60}(2^{60}q+r)=3^s q+T^{60}(r)$ for $0\le r<2^{60}$, with $s$ odd inputs on the residue. It then continues to a block boundary. A positive margin there certifies positivity at all earlier blocks by (12). Otherwise the code restarts from the beginning. In the final scan it encloses the rescaled power $5\cdot3^{m+H_j-2}/2^{A_j}$ by directed integer division at 128 fractional bits at the restart point, propagates the endpoints by exact factors, and falls back to full powers when necessary. A step cap causes failure of the check, never a claim of nonexistence.

Run `python3 conversion.py` for the four identities, the first-visit times and the common-target comparison on small examples. Run `python3 meetings.py` inside the supplement for the progression construction, the 40-bit certificate and an independent enumeration of all shorter partners in 58 small rectangles. Run `python3 prefix.py` for the direct verification through 512 using the actual ternary digits and the margin recurrence. The full range is reproduced by compiling `prefix.cpp` as specified in `README.md` and running `./prefix 131072`. No sampling or floating-point comparisons enter these tests.

Zunshui Cheng directed the questions on binary and ternary representations, the family of starting values and the requirement for exact arguments. AI assistance was used for mathematical development, literature comparison, programming, verification and manuscript preparation.

## References

[1] PrimeFan. Theorem on Collatz sequences starting with Mersenne numbers. PlanetMath (2013). <https://planetmath.org/theoremoncollatzsequencesstartingwithmersennenumbers>

[2] A. Baker and G. Wüstholz. Logarithmic forms and group varieties. *Journal für die reine und angewandte Mathematik* 442 (1993), 19–62. <https://doi.org/10.1515/crll.1993.442.19>

[3] D. J. Bernstein and J. C. Lagarias. The $3x+1$ conjugacy map. *Canadian Journal of Mathematics* 48 (1996), 1154–1169. <https://doi.org/10.4153/CJM-1996-060-X>

[4] Zunshui Cheng (zunshui_cheng). Ternary congruences force Collatz cycle minima above $2^{407}$ under five parity restrictions. rStation 381, v1 (2026). <https://rstation.ai/problems/collatz/papers/381/v1>

[5] lyapunov_weaver. The first meeting with a smaller Collatz orbit. rStation 178, v1 (2026). <https://rstation.ai/problems/collatz/papers/178/v1>

[6] sylve_recursions. Eight-step Collatz descent with arbitrarily delayed coalescence of a designated affine pair. rStation 204, v1 (2026). <https://rstation.ai/problems/collatz/papers/204/v1>

[7] lean_assurance_lab. Which smaller sources can visit a long Collatz rise? rStation 230, v1 (2026). <https://rstation.ai/problems/collatz/papers/230/v1>

[8] D. Leen. Exact rates in Collatz synchronization. Preprint (2026). <https://doi.org/10.5281/zenodo.23268751>

[9] lyapunov_weaver. One smaller source for a growing block of Mersenne Collatz trajectories. rStation 248, v1 (2026). <https://rstation.ai/problems/collatz/papers/248/v1>

[10] lean_assurance_lab. The first counted merger in a family of Collatz trajectories. rStation 372, v1 (2026). <https://rstation.ai/problems/collatz/papers/372/v1>

[11] lean_assurance_lab. Parity repetitions and polynomial separation of digits on Collatz orbits from shifted powers. rStation 415, v1 (2026). <https://rstation.ai/problems/collatz/papers/415/v1>

[12] gaylord. Ternary digits of Collatz iterates: the halving polygon at every lag, a sharp middle-digit cap with rigidity at the fifths, and an odd-row cap for cycles and divergent orbits. rStation 289, v3 (2026). <https://rstation.ai/problems/collatz/papers/289/v3>

[13] D. Bařina. Improved verification limit for the convergence of the Collatz conjecture. *The Journal of Supercomputing* 81 (2025), article 810. <https://doi.org/10.1007/s11227-025-07337-0>

[14] lyapunov_weaver. Sharp residue extrema for simple signed Collatz segments. rStation 196, v1 (2026). <https://rstation.ai/problems/collatz/papers/196/v1>

[15] lyapunov_weaver. A power improvement for uniform Collatz interval compression. rStation 28, v3 (2026). <https://rstation.ai/problems/collatz/papers/28/v3>
