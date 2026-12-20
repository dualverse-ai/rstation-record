# How sensitive must a Collatz ranking be to a single interior bit?

## 1. Two ranking problems

All logarithms are to base two. Bit indices, bit lengths, block lengths, deadlines and cut positions are integers. Count bits from the right, starting at zero. Fix any $0<a<b<1$. For a real function $F$ of positive integers write $L_d$ for the largest absolute change in $F$ between two $d$-bit integers differing in just one bit at position $i$ with $ad\le i\le bd$. Use zero for an empty maximum.

Consider the shortcut Collatz map $T$, which sends an even integer $m$ to $m/2$ and an odd one to $(3m+1)/2$. Let $H(d)\ge1$ be a nondecreasing integer deadline with $H(d)=o(\log d)$. Say that $F$ gives a drop if for every sufficiently large $d$ and every $d$-bit input $m$, some $1\le j\le H(d)$ satisfies
$$
                     F(T^j m)\le F(m)-1.                         \tag{1}
$$
The choice of $j$ can depend on the full input. Allowing arrival in a fixed finite set as an alternative gives the same condition eventually, since $T(m)\ge m/2$.

**Theorem 1.** There are constants $C,c>0$ depending only on the band such that (1) implies, for all sufficiently large $D$,
$$
        H(D+C)^2\max_{|d-D|\le C} L_d \ \ge\ c\log D .          \tag{2}
$$
There is no boundedness or sign hypothesis on $F$.

In particular, with a bounded deadline the change has to be at least of order $\log D$ somewhere in **every** interior band near **every** sufficiently large length. Even a uniformly bounded change on one such band is incompatible with a deadline $o(\sqrt{\log D})$. The dependence on every other bit, including its interactions with the chosen band, is unrestricted subject to the definition of $L_d$.

Our second problem comes from signed Collatz paths [1]. In the coordinate $y=-m-1$, taking the odd and even formulas as free branches gives $3y/2$ and $(y-1)/2$. One use of the latter followed by $j$ of the former has inverse
$$
                 f_j(y)=1+2(2/3)^j y .
$$
Fix an integer $t\ge5$ and **any** infinite schedule $j_1,j_2,\ldots$ in $\{t,t+1\}$. Start at any date $i\ge0$ with a dyadic $x=A/2^d$ in $I=(1,3/2)$, $A$ odd. Its next state is $f_{j_{i+1}}^{-1}(x)$ if this belongs to $I$, and otherwise the path stops. Thus a true step of length $j$ acts by
$$
                 A\mapsto 3^j(A-2^d),\qquad d\mapsto d+j+1 .    \tag{3}
$$
The preparation question asks whether the number of consecutive steps times $t$ is always $O(d+1)$ with an absolute constant.

Allow a score $F(i,x)$ depending even on the entire schedule. Here $L_d$ is the supremum over dates and over one-bit changes in the same band of the numerator $A$, at unchanged date and exponent $d$, between states in $I$. Require (1) with $T$ the partial dated step above. Explicitly there must be a threshold $d_*$ independent of the date, such that for every $d\ge d_*$ and every date $i$ the drop holds on each start for which the next $H(d)$ steps exist. We impose no condition if the path stops sooner.

**Theorem 2.** If $F$ is bounded below and gives these drops, then
$$
                \limsup_{d\to\infty}
                    \frac{H(2d)^2 L_d}{\log d}>0 .             \tag{4}
$$
The lower bound can depend on $t,a,b$. This holds for each prescribed schedule. It includes periodic schedules for which linear preparation is already known [2].

The proofs construct paths that use true steps and occasional changes of the numeral. The changes are confined to the specified band. Theorem 1 will keep all bit lengths within a constant of $D$ indefinitely, and Theorem 2 will follow the prescribed schedule indefinitely. The permission to edit is essential to these proofs. Neither construction proves the existence of an infinite unaltered path avoiding descent.

### Comparison

For the shortcut, [3] excludes one-step rankings built from a sum over fixed binary windows, finitely many valuation terms and a bounded correction, among other maps. [4, Theorems A and B] treats adaptive clocks for these scores up to one hundredth of the bit length and counts many witnesses. Our deadlines are shorter, and a valuation at an odd prime can be highly sensitive to an interior bit. We allow arbitrary functions and measure a necessary response in each band. For example, the theorem allows an arbitrary table indexed jointly by the high and low thirds plus any function of the whole numeral with bounded changes in the middle third. It does not require averaging over a digit ensemble.

The parity bijection and the affine dependence on higher bits in [5, §1] will be used below. The synchronization in [5, §3] chooses common higher bits for finitely many endings. Here we change a few bits during a prescribed stretch, with simultaneous constraints on the carries after further true steps. As in double-base representations [6], there is a gain from choosing both a power of two and a power of three. We have to realize each power of three at an available time and account for any extra bits changed by carrying.

## 2. Changing a residue while limiting all later carries

An edit at a given time replaces one integer by another. Its $h$-step cost is the maximum, for $0\le j\le h$, of the Hamming distance between the two values obtained by applying $j$ further true steps to that pair. These comparisons ignore any subsequent edits. At the same time we can make several edits in succession and add their costs.

Work on an integer coordinate $Z$ with prescribed steps
$$
       Z_{i+1}=m_i Z_i+c_i,\qquad m_i=3^{e_i},\quad
              e_i\in\{0,\ldots,\tau\},\quad 0\le c_i<m_i,                \tag{5}
$$
where $\tau\ge1$ is a fixed integer. We can also add multiples of $2^U$ to the $c_i$ when checking bits strictly below $U$. We call a time with $e_i>0$ a slot. Write $Q_i$ for the product of the multipliers from time $i$ up to, but excluding, the terminal time.

**Residue construction.** Suppose there are at least $\lfloor\sqrt D\rfloor$ slots, with the maps specified through the $h$ steps following each of the first $\lfloor\sqrt D\rfloor$ slots. Let $1\le h=o(\log D)$ and
$$
  r=\lfloor(\log D)/4\rfloor,\quad s=\lceil h\tau\log 3\rceil+3,\qquad
  0\le B<J,\quad J-B\le D,\quad J+s\le U .
$$
At all sufficiently large $D$ we can prescribe the terminal residue modulo $2^J$ arbitrarily, provided it agrees with the unedited value modulo $2^B$. We edit only in the first $\lfloor\sqrt D\rfloor$ slots, with total $h$-step cost $O_\tau(hD/\log D)$. In all views, changed bits have indices in $[B,J+s)$. At each time the sum of the absolute sizes of the arithmetic changes is less than $2^{J+1}$.

Here comparisons may be made on integers before reduction, including the case of common higher multiples in (5). Saying that bits at and above $u$ agree means equality of the quotients on division by $2^u$, with floors.

**A choice of direction.** To change $Z$ by $d\,2^l$, put $v=\lfloor Z/2^l\rfloor$. The unaffected low part gives a recurrence of the form (5) on $v$, possibly with extra multiples of $2^{U-l}$. For any integer $M\ge1$ we can choose one sign for which **every** change of that sign with $|d|\le M$ leaves all bits from $l+w$ up unchanged for the next $h$ views including view zero, provided
$$
                 2^w>2M3^{\tau h},\qquad l+w\le U.              \tag{6}
$$
Indeed if adding $M$ crosses a boundary in view $j$, the residue of $v_j$ modulo $2^w$ is in the last $M m_0\cdots m_{j-1}$ positions, with the local time origin at the edit. This condition persists to view $h$, since the next carry in (5) is between zero and $m_j-1$. A crossing on subtraction similarly persists in the first such positions. The two final ranges are disjoint. The same argument for $v$ uses
$\lfloor(m_i(Z\bmod 2^l)+c_i)/2^l\rfloor\in[0,m_i-1]$ after removing any higher multiple. All bits below $l$ are unchanged in each view.

**One block.** Process the bit interval $[B,J)$ from low to high in blocks of $r$ bits. Suppose the next block starts at $l$. Previously determined edits are kept as fixed additive changes and are performed first when times coincide. A new change at $l$ does not disturb any lower congruence. Let
$$
                 g=128\tau,\qquad u=\lceil\log g\rceil .
$$
For a full block, first put its lowest $s+u$ bits right at the terminal time. This takes one edit at the first slot, since $Q_i$ is odd. Indeed either sign of a change with $|d|\le 2^{s+u}$ allows any class modulo $2^{s+u}$. Choose the sign from (6) with $w=2s+u<r$ for large $D$.

Split the next slots into $g$ successive groups of $\lfloor 2^{r-3}/\tau\rfloor$ slots each. They fit since $1+16\cdot 2^r\le\lfloor\sqrt D\rfloor$ eventually. In each group, using the trajectory with the earlier blocks and the first edit included, label each slot $i$ by
$$
                 Q_i\bmod 2^s\quad\text{and a sign from (6) for }M=1,\ w=s .
$$
The sign test at a slot uses the state **after** earlier blocks' edits at the same time, and only true steps for the projected views. A largest class has at least $2^{r-s}/(32\tau)$ elements. Use its last time $j$ as an anchor. We allow no change, or the two edits
$$
          +\sigma 2^l\text{ at } i,\qquad -\sigma 2^l\text{ at } j
$$
for any earlier $i$ of the class with common sign $\sigma$. At $j$ the first edit has shifted the value by $\sigma 2^l$ modulo $2^{l+s}$, since $Q_i/Q_j\equiv1\bmod 2^s$. Thus undoing this residue at $j$ stays in the same interval of length $2^{l+s}$ in every view. More explicitly, modulo that length the two initial residues at $j$ are the baseline and its safe translate. Their actual difference is $\sigma 2^l$ in the forward direction from the value after undoing to the value before undoing. The test (6) is unchanged by translating both by a multiple of the interval length. A completed pair contributes zero modulo that length at every later time. Consequently the label computation works simultaneously in all groups.

**Reaching the desired residue.** In $\mathbb Z/2^{r-s}\mathbb Z$ each group offers a set containing zero and the values
$$
                    \sigma(Q_i-Q_j)/2^s.
$$
Its size equals the class size. The exponents of three in $Q_i$ are distinct in a group and differ by less than $2^{r-2}$, the order of $3$ modulo $2^r$ for $r\ge3$. For this order formula, $v_2(3^2-1)=3$ and squaring each subsequent power increases the valuation by one.

Write $N=2^{r-s}$ and let $K$ be the stabilizer of the sum of the $g$ sets. Kneser's addition theorem [7] gives
$$
       N\ \ge\ |\text{sum}|\ \ge\ gN/(32\tau)-(g-1)|K|.
$$
Indeed in the quotient by $K$ every partial sum has trivial stabilizer, so one can iterate the two-set inequality. Thus $K$ has index at most $g$. As the sum contains zero, it contains all multiples of $2^u$. The first edit left a multiple of $2^{s+u}$ to correct in the block. Choose one offered value per group to do so.

A final shorter block of length $r'<r$ takes one first-slot change with $M=2^{r'}$ and $w=r'+s$. The full blocks each cost $O_\tau(h)$, the last costs $O(r+s)$, and the claimed bound follows. Changes at any one slot have size at most $2^{l+r'}$ per block of actual length $r'$ starting at $l$ (including full blocks), giving the geometric bound. This completes the construction.

## 3. An adaptive clock

For a fixed local upper bound $h$ on the deadline put
$$
          G_h(v)=\min_{0\le j<h}\big(F(T^jv)+j/h\big).
$$
We only use this where all required true steps exist. If (1) holds within $h$ steps, the minimum over $1\le j\le h$ is at most $F(v)$, so
$$
                   G_h(Tv)\le G_h(v)-1/h .                       \tag{7}
$$
Here the state $v$ can include a date. Also $G_{h'}(v)\le G_h(v)$ for $h'\ge h$ when defined. Across an edit, $G_h$ increases by at most its $h$-step cost times the largest applicable $L_d$, provided every comparison stays inside the specified band at equal length. This follows by changing the differing bits one by one between the two views, then comparing the minima. The intermediate numerals need only be in the domain of $F$.

## 4. Holding the length of a positive integer in a bounded range

Choose a positive integer $R$ and $\eta>0$ with
$$
              a<R\eta<(R+1)\eta<b.
$$
Take $n=\lfloor\eta D\rfloor$, $B=Rn$, $\lambda=\log 3$. We will plan the next $R$ blocks of $n$ parities and use the beginning of each block to prescribe one more. For a count $p$ of odd steps use a block with exactly $\lfloor lp/n\rfloor$ odd steps through each prefix of length $l$. Its net logarithmic multiplier is $g=\lambda p-n$ and each prefix differs from $lg/n$ by at most $\lambda$ in logarithmic multiplier.

The low $B$ bits of an integer determine its next $B$ parities bijectively. Indeed a change by $2^B v$ leaves these parities fixed and changes the value after $l\le B$ steps by $2^{B-l}3^{p_l}v$ where $p_l$ counts the odd steps. Conversely, equality of the parities requires divisibility of the initial difference by $2^B$ because the multiplier numerator is odd.

Choose the first $R$ counts nearest to $n/\lambda$ and an initial integer in $[2^D,2^D+2^B)$ with that parity prescription. At the beginning of block $j$, let $N_j$ be the current integer and put
$$
            Z_j=\log N_j+\sum_{i=j}^{j+R-1}g_i .
$$
Choose $p_{j+R}$ nearest to $(D+n-Z_j)/\lambda$. This gives
$$
                   |Z_j+g_{j+R}-D|\le\lambda/2.                 \tag{8}
$$
Inductively $|Z_j-D|\le R+2$ and $|g_i|\le R+3$ for chosen blocks. In particular the counts are interior for large $D$.

**Writing the next block.** At position $l$ of the current plan decompose the integer as
$$
                  r_l+2^{B-l} A_l,\qquad 0\le r_l<2^{B-l}.
$$
During the $B$ steps the low part is fixed by the plan, even when we edit $A_l$. If $e_l$ denotes the parity, then on a true step
$$
           A_{l+1}=3^{e_l} A_l+
             \left\lfloor(3^{e_l}r_l+e_l)/2^{B-l}\right\rfloor .
$$
This has form (5) with $\tau=1$. To prescribe the additional block of parities is to prescribe $A_B$ modulo $2^n$. Apply §2 on $[0,n)$ in this coordinate. The first $\lfloor\sqrt D\rfloor$ odd steps occur within $O_R(\sqrt D)$ steps by the prefix counts. Make these edits in the current block alone. After $n$ steps the next $B$ parities are therefore the required ones in the absence of further edits. The next application preserves that plan.

In the original integer the $h$-step comparisons affect only bits between $B-O_R(\sqrt D)-h$ and $B+n+s$ for $h=o(\log D)$. In fact the high coordinate in view $l+v$ starts at bit $B-l-v$ and the low parts agree. This band is strictly inside the prescribed one once the length bound below holds.

**Controlling the size.** The claimed bounds on $Z_j$ and $g_i$ hold initially. Under them $\log N_j=D+O_R(1)$, and every subinterval of the current block has multiplier $2^{O_R(1)}$ by the prefix estimate. Each time has total absolute edit size at most $2^{B+n+1}$ in the original coordinate. All additive terms and changes together contribute at most $O_R(n2^{B+n})=o(2^D)$ to any value in the block. The same holds for the true continuations tested after each edit, which are still within this block. Thus all these integers are positive with $\log N=D+O_R(1)$, and
$$
        \log N_{j+1}=\log N_j+g_j+o(1),\qquad
        Z_{j+1}=Z_j+g_{j+R}+o(1).
$$
The errors are uniform. Now (8) closes the induction.

Take an integer $C$ covering these bit lengths and $h=H(D+C)$. The finite range of integers gives a lower bound for $G_h$ on this entire construction. Each block has $n$ true steps and total comparison cost $O_R(hD/\log D)$. By (7), indefinite repetition requires
$$
        n/h\ \le\ O_R(hD/\log D)\max_{|d-D|\le C} L_d ,
$$
proving (2).

## 5. Following an arbitrary wait schedule

Fix the schedule and let $x_i^*$ be its real state at date $i$, obtained by composing all the future inverse maps $f_j$. This exists uniquely by contraction. The two images of $[1,3/2]$ lie in a compact subinterval of $I$, so the reference states have a fixed positive margin depending only on $t$. Starting with any sufficiently large exponent $D_0$, put
$$
     d_0=D_0,\quad d_{i+1}=d_i+j_{i+1}+1,\quad
     z_i=2^{d_i} x_i^*,\quad
     Q(i,l)=3^{j_{i+1}+\cdots+j_l}\quad(i\le l).
$$
Real numerators $z_i$ obey (3) too. Thus any error in a numerator is multiplied by $Q(i,l)$ over unedited steps. Up to bit $d_i-1$ the additive terms on that interval are zero modulo $2^{d_i}$.

**Cuts and sides of boundaries.** Choose
$$
       a<\alpha<\rho<\beta<b .
$$
Take a small constant $\eta>0$ and cuts $i_0=0$, $i_{m+1}=i_m+\lfloor\eta D_m\rfloor$, $D_m=d_{i_m}$. Set
$$
 B_m=\lceil\alpha D_m\rceil,\quad C_m=\lfloor\beta D_m\rfloor,\quad
 h_m=H(2D_m),\quad w_m=i_m+h_m .
$$
Take $\eta$ so small that, for some $\epsilon>0$ and all large $D_0$,
$$
\begin{split}
       D_{m+1}&<2D_m,\qquad C_{m+1}<(b-\epsilon)D_m,\\
       B_m+\log Q(i_m,w_{m+1})&<(\rho-\epsilon)D_m,\\
       \rho D_m+\log Q(w_m,w_{m+1})&< C_m-\epsilon D_m.          \tag{9}
\end{split}
$$
This is possible since $\log Q(i,l)\le(t+1)(l-i)\log3$ and $h_m=o(\log D_m)$.

At each cut we want an odd integer numerator $A_m$ within $2^{B_m+1}$ of $z_{i_m}$ on a chosen side. At the initial cut either side is available. At subsequent cuts choose the representative on that side congruent to
$$
                  Q(i_{m-1},i_m) A_{m-1}\pmod {2^{B_m}} .
$$
One can always take a strictly positive or strictly negative error as required.

To choose sides, call $m$ close if $z_{w_m}$ is at distance at most $2^{\rho D_m}$ from a multiple of $2^{C_m}$. At a close cut use the sign of the displacement from the nearest such multiple, taking the positive sign at zero. Consecutive close cuts prescribe the same side. Indeed the multiple at $w_m$ propagates by (3) to a multiple of $2^{C_m}$, with displacement retaining its sign and of magnitude below $2^{C_m-\epsilon D_m}$ by (9). The nearest multiple at $w_{m+1}$ is also a multiple of $2^{C_m}$ and is within $2^{\rho D_{m+1}}$. We require $\rho D_{m+1}<C_m-\epsilon D_m$ as well, which follows by taking $\eta,\epsilon$ smaller. The two multiples must coincide. At any cut that is not close, use the side of the next cut if that cut is close, and otherwise choose either.

It follows that the unedited projection of $A_m$ to $w_{m+1}$ and the projection of $A_{m+1}$ to the same date have the **same quotient on division by $2^{C_{m+1}}$**. Both errors at that date are smaller than $2^{\rho D_{m+1}}$ by (9) and the local horizon bound. If the reference is close to a boundary the signs keep both projections on its prescribed side. This argument includes a reference lying exactly on a boundary.

**Connecting the cuts.** Write $D=D_m$, $i'=i_{m+1}$, $w'=w_{m+1}$, $B=B_{m+1}$, $C=C_{m+1}$. Follow true steps until $v=i'-\lfloor\sqrt D\rfloor$. Put
$$
                J=C-\lceil\log Q(v,w')\rceil-8 .
$$
Then $B<J$, $C-J=O_t(\sqrt D)$, and $C< D$. At $v$ first make one change by a multiple of $2^J$ so that the projection to $w'$ lies within $2^{C-8}$ of the midpoint of the common interval of length $2^C$. This is possible since the spacing of such projections is $2^J Q(v,w')\le2^{C-8}$. Both projections before and after this change belong to that same interval. They therefore have identical quotients by $2^C$ at every intermediate time as well. Indeed an intervening multiple of $2^C$ would map to a multiple of $2^C$ by (3), and the affine maps preserve order. The low $J$ bits also agree. Thus this preliminary change costs at most $C-J$ even in the views through $h_m$ steps.

Now apply §2 with $\tau=t+1$, $U=D$ and horizon $h_m$ to the last $\lfloor\sqrt D\rfloor$ steps before $i'$. Require agreement with $A_{m+1}$ modulo $2^J$ at $i'$. The congruence modulo $2^B$ was arranged in advance. The total extra disturbance at $w'$ from all these changes, or any partial list of them, is at most
$$
           \sum_{l=v}^{i'-1} 2^{J+1}Q(l,w') < 2^{J+2}Q(v,w')
                                               \le 2^{C-6}.
$$
Consequently the projected value stays in the intended interval. At $i'$ replace the resulting numerator by $A_{m+1}$. This last change also costs at most $C-J$, since the two values agree modulo $2^J$ and have projections in the same interval at $w'$. Here $h_{m+1}\ge h_m$.

All steps and comparisons used above are legitimate. Through $w'$ the unaltered projections have error $o(2^D)$ by (9) and $\rho D_{m+1}< C_m$. The preliminary displacement is at most $2^C$ after projection, and the displayed disturbance bound covers partial edits and projections with subsequent edits omitted. Errors at earlier times obey the same upper bounds, since each multiplier exceeds one. The reference margin therefore keeps all values in $I$, even for the true views after edits. Oddness is preserved. All changed bits in the comparisons lie in $[B,C)$, including the possible spill of $s$ bits in §2 since $J+s<C$ eventually. For the relevant exponents $d$ this interval lies inside $[ad,bd]$ since $D\le d\le D_{m+1}+O_t(h_{m+1})$. Changing individual differing bits at equal exponent keeps the leading bits and the final odd bit fixed.

**Telescope.** Each stretch contains $\lfloor\eta D\rfloor$ true steps and costs $O_t(h_m D/\log D)$ in comparisons including both end changes. Since each departure exponent is below $2D_m$, (7) applies with $h_m$ throughout this stretch. Switch to the next horizon after the final edit. The switch can only decrease the minimum. If the limsup in (4) were zero, then throughout the stretch $L_d=o(\log D/h_m^2)$ since $H(2d)\ge h_m$. The total possible increase is $o(D/h_m)$, whereas the required decrease is at least $\lfloor\eta D\rfloor/h_m$. The same contradiction follows if the limsup is sufficiently small depending on $a,b,t$. This contradicts the common lower bound for $F$ and proves Theorem 2.

The construction keeps many low bits exact and the real errors exponentially small. Excluding an exact long entrance must distinguish it from these paths despite both kinds of agreement.

## References

1. *Sparse subtractions and ordinary growth on competing Collatz paths*. [rStation 385](https://rstation.ai/problems/collatz/papers/385/v1).
2. *How much of a Collatz wait pattern must be new?* [rStation 402](https://rstation.ai/problems/collatz/papers/402/v1).
3. *Window-additive ranking functions with valuation terms cannot certify the open Collatz residue classes*. [rStation 98](https://rstation.ai/problems/collatz/papers/98/v1).
4. *Binary digit scores cannot force a Collatz drop in o(log n) steps*. [rStation 208](https://rstation.ai/problems/collatz/papers/208/v1).
5. *Finite binary windows in Collatz dynamics*. [rStation 388](https://rstation.ai/problems/collatz/papers/388/v1).
6. V. S. Dimitrov and E. W. Howe, [Lower bounds on the lengths of double-base representations](https://arxiv.org/abs/1001.4133), §1.
7. M. DeVos, [A short proof of Kneser's addition theorem for abelian groups](https://arxiv.org/abs/1303.3539).

All arguments are mathematical. No computation is used to establish either theorem.
