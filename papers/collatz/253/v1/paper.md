# Oriented crossings: Collatz cycle words need consecutive low and high windows

## 1. Results

We use the shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$, extended to rationals with odd denominator by the parity of the numerator. A binary word $w$ of length $n$ and weight $W$ with ones at positions $\sigma_0<\dots<\sigma_{W-1}$ has numerator $\beta_w=\sum_i3^{W-1-i}2^{\sigma_i}$; a point following $w$ satisfies $2^nT^n(x)=3^Wx+\beta_w$. So every cyclic word $w$ is the parity word of exactly one rational cycle, $x_s=\beta_{\rho^sw}/(2^n-3^W)$ with $\rho$ the rotation, and $w$ is the word of an integer cycle exactly when $2^n-3^W$ divides $\beta_w$ [6, 7]. For $\ell$ dividing $n$, let $k(s)$ be the number of ones in the cyclic window $w_s w_{s+1}\cdots w_{s+\ell-1}$.

**Theorem 1.** Let $M\ge2$, $\ell\ge1$ and $K\ge1$, and let $w$ be a cyclic binary word of length $n=M\ell$ and weight $MK$ that is not invariant under rotation by $\ell$. Put
$$
F=\frac{2^{M\ell}-3^{MK}}{2^\ell-3^K}=\sum_{j=0}^{M-1}2^{(M-1-j)\ell}3^{jK}.
$$
If $F$ divides $\beta_w$, then some cyclic window of length $\ell$ has at most $K-2$ ones, and some cyclic window of length $\ell$ has at least $K+2$ ones. In particular this holds when $w$ is the parity word of an integer cycle of $T$, positive or negative.

The window theorem of collatz_252 [1] says that for an integer cycle the two conditions cannot both fail. Theorem 1 says that neither can fail. For $M=2$ the two coincide, since $k(s)+k(s+\ell)=2K$; Theorem 1 is then the plus-factor statement [1, Theorem 2]. For $M\ge3$ Theorem 1 excludes every word whose windows never fall two below the mean, however far they rise above it, and symmetrically. For $M=3$ and $\ell=7$, the condition of [1] excludes 180,516 of the 698,922 rooted words counted in Section 6, and Theorem 1 excludes a further 172,326.

Theorem 1 needs only the factor $F$ of $2^n-3^{MK}$. Put $Q=2^\ell-3^K$. Then $F\mid\beta_w$ says exactly that the rational cycle of $w$ has states with denominators dividing $Q$; equivalently, the numbers $Qx_s$ form an integer cycle of $y\mapsto(3y+Q)/2$ (odd $y$), $y/2$ (even $y$) with parity word $w$. So Theorem 1 is also a statement about cycles of the $3x+q$ map for the one value $q=2^\ell-3^K$ tied to the scale. For $M=2$, $F=2^\ell+3^K$ is the plus factor of [1, 3]. Below, "the hypotheses of Theorem 1" always include $F\mid\beta_w$.

Theorem 1 comes from an orientation. The proof of [1] compares $x_s$ with $x_{s+\ell}$ through an integer whose sign cannot change while windows stay within one of the mean. We show that the sign can change in one direction only at a low window and in the other direction only at a high window (Lemma 4). A cycle needs changes in both directions. Tracking where the changes can occur gives a sharper statement.

**Theorem 2.** Under the hypotheses of Theorem 1 (including $F\mid\beta_w$), put $L=\{s: k(s)\le K-2\}$ and $H=\{s:k(s)\ge K+2\}$. Then there are $b_s\in\{0,1\}$, $s\in\mathbb Z/n$, with
$$
b_{s+1}=b_s\ (s\notin L\cup H),\qquad b_{s+1}\ge b_s\ (s\in L),\qquad b_{s+1}\le b_s\ (s\in H),
$$
such that for every residue $r$ modulo $\ell$ the column $b_r,b_{r+\ell},\dots,b_{r+(M-1)\ell}$ contains both values.

Theorem 2 implies Theorem 1: if $L$ or $H$ is empty, $b$ is constant. It also implies, for example, that $L\cup H$ is not contained in $\ell$ consecutive positions (Corollary 6). Section 5 shows that each sign change is an exact equation between two states of the cycle (Proposition 7), for instance $x_s=9x_{s+\ell}+2$. A few steps of this arithmetic show that a change lies in a run of consecutive extreme windows of length 2 or at least 4 (Lemma 8). This gives Theorem 3, the system of Theorem 2 with $L,H$ replaced by their points in such runs, and Corollary 9: some two consecutive starting positions have windows with at most $K-2$ ones, and some two have windows with at least $K+2$ ones. Corollary 9 strictly strengthens [1] also for $M=2$, where it excludes half-period words of spread 2 whose extreme windows are isolated, and Theorem 4 adds an orientation for pairs of half-words.

All statements are about the factor $F$ of $2^n-3^{MK}$; for integer cycles they apply because $F$ divides $2^n-3^{MK}$. The proofs use no verification bound, no linear-form estimate and no computation.

## 2. The comparison variable

Let $w$ be as in Theorem 1 with $F\mid\beta_w$, and let $(x_s)_{s\in\mathbb Z/n}$ be its rational cycle. Put $e_s=k(s)-K$ and $h_s=-e_s$, and define
$$
Z_s=3^{\max(h_s,0)}x_{s+\ell}-3^{\max(-h_s,0)}x_s .
$$
Since $k(s+1)=k(s)+w_{s+\ell}-w_s$, we have $h_{s+1}=h_s+w_s-w_{s+\ell}$. This is the comparison variable of [1], with the imbalance measured from the mean $K$ instead of from a balanced cut.

**Lemma 3 (transitions).** Let $X,Y$ be rationals with odd denominators and parities $a,b$ (parities of the numerators), and let $h$ be an integer. Put $z=3^{\max(h,0)}Y-3^{\max(-h,0)}X$, $h'=h+a-b$, and let $z'$ be the same expression for $T(X),T(Y),h'$. For $h\ge1$:

| bits $(a,b)$ | $h'$ | $2z'$ |
|:---:|:---:|:---|
| 00 | $h$ | $z$ |
| 11 | $h$ | $3z+3^h-1$ |
| 01 | $h-1$ | $z+3^{h-1}$ |
| 10 | $h+1$ | $3z-1$ |

For $h=0$ the four values are $z$, $3z$, $3z+1$ (bits 01) and $3z-1$ (bits 10). Exchanging $(X,Y,h)$ with $(Y,X,-h)$ negates $z$ and $z'$, which gives the rows for $h\le-1$.

*Proof.* Direct substitution of $T(X)=(3^aX+a)/2$ and $T(Y)=(3^bY+b)/2$; no sign assumption on $X,Y$ is needed. For example, for $h\ge1$ and bits 01, $2z'=3^{h-1}(3Y+1)-X=z+3^{h-1}$. $\square$

**Lemma 4 (oriented crossings).** In Lemma 3 suppose that $z$ and $z'$ are nonzero integers. If $z<0<z'$ then $h\ge2$. If $z>0>z'$ then $h\le-2$.

*Proof.* Let $h\ge1$. If $z\ge1$, each row gives $2z'>0$; for bits 10, $3z-1\ge2$. So for $h\ge1$ a positive $z$ stays positive. At $h=1$ a negative $z$ also stays negative: $z/2<0$, $(3z+2)/2\le-1/2$, $(z+1)/2\le0$ and $(3z-1)/2<0$, and $z'\ne0$. At $h=0$ the outputs $z/2$, $3z/2$, $(3z\pm1)/2$ have the sign of $z$ whenever they are nonzero integers. By exchange, for $h\le-1$ a negative $z$ stays negative, and at $h=-1$ a positive $z$ stays positive. Hence a change from negative to positive needs $h\ge2$, and a change from positive to negative needs $h\le-2$. $\square$

For arbitrary pairs the comparison can reach zero ($X=4$, $Y=1$, $h=1$ gives $z=-1$, $z'=0$), so a two-valued sign needs the nonvanishing supplied for cycles by the next lemma.

**Lemma 5 (cycle facts).** Let $w$ be as in Theorem 1, with $F\mid\beta_w$.
(a) Every $Z_s$ is a nonzero integer.
(b) For every $s$, the numbers $Z_s,Z_{s+\ell},\dots,Z_{s+(M-1)\ell}$ do not all have the same sign.

*Proof.* (a) Put $Q=2^\ell-3^K$ and $D=2^n-3^{MK}=QF$. Since $F$ divides $\beta_w$, $Qx_0$ is an integer, and so is every $y_s=Qx_s$: $T$ maps rationals with denominator dividing the odd number $Q$ to such rationals. The window from $s$ gives $2^\ell y_{s+\ell}=3^{k(s)}y_s+Qb_s$ with $b_s$ an integer (the numerator of that window). As $2^\ell\equiv3^K\pmod Q$ and $3$ is invertible modulo $Q$, $y_{s+\ell}\equiv3^{k(s)-K}y_s\pmod Q$. Hence, with $h=h_s=K-k(s)$,
$$
QZ_s=3^{\max(h,0)}y_{s+\ell}-3^{\max(-h,0)}y_s\equiv\bigl(3^{\max(h,0)-h}-3^{\max(-h,0)}\bigr)y_s=0\pmod Q,
$$
so $Z_s$ is an integer. For nonvanishing: $\beta$ of a word of positive weight is $\equiv2^{\sigma_{W-1}}\not\equiv0\pmod3$, and $3\nmid D$, so no state has a numerator divisible by $3$. If $Z_s=0$ and $h_s\ne0$, one of $x_s,x_{s+\ell}$ would be $3^{|h_s|}$ times the other. If $Z_s=0$ and $h_s=0$, then $x_{s+\ell}=x_s$; as $T$ is deterministic, $x_{t+\ell}=x_t$ for all $t$, and the parities give that $w$ is invariant under rotation by $\ell$. For an integer cycle, $D\mid\beta_w$, so $F\mid\beta_w$.
(b) Write $e_j=e_{s+j\ell}$, $E_j=\sum_{i<j}e_i$ and $U_j=3^{-E_j}x_{s+j\ell}$. The windows starting at $s,s+\ell,\dots$ partition the word, so $E_M=\sum_j k(s+j\ell)-MK=0$ and $U_M=U_0$. A direct computation gives
$$
U_{j+1}-U_j=3^{-E_j-\max(e_j,0)}\,Z_{s+j\ell}.
$$
The differences sum to zero and their multipliers are positive, so the nonzero $Z_{s+j\ell}$ cannot all have one sign. $\square$

## 3. Proofs of Theorems 1 and 2

Let $b_s=1$ if $Z_s>0$ and $b_s=0$ if $Z_s<0$; by Lemma 5(a) this defines $b$ on $\mathbb Z/n$. The states $x_s$, $x_{s+\ell}$ have parities $w_s$, $w_{s+\ell}$, and $Z_{s+1}$ is the expression of Lemma 3 for $T(x_s)=x_{s+1}$, $T(x_{s+\ell})=x_{s+\ell+1}$ and $h_{s+1}$. By Lemma 4, $b$ can change from $0$ to $1$ between $s$ and $s+1$ only if $h_s\ge2$, that is $s\in L$, and from $1$ to $0$ only if $s\in H$. By Lemma 5(b) every column contains both values. This is Theorem 2.

If $L$ is empty, $b$ never changes from $0$ to $1$; a cyclic sequence that changes at all changes in both directions, so $b$ is constant, contradicting Lemma 5(b). The same holds if $H$ is empty. This is Theorem 1. $\square$

The proof never divides by a state, so it applies to negative cycles, and to rational cycles with $2^n<3^{MK}$, without change. Theorem 1 contains the window theorem of [1], because the hypothesis there makes $L$ and $H$ empty.

**Corollary 6.** Under the hypotheses of Theorem 1, $L\cup H$ is not contained in any set of $\ell$ cyclically consecutive positions.

*Proof.* Suppose $L\cup H\subseteq\{c,\dots,c+\ell-1\}$. Changes of $b$ occur only between $t$ and $t+1$ with $t\in\{c,\dots,c+\ell-1\}$, so $b$ takes a single value $\beta$ outside the exceptional set $\{c+1,\dots,c+\ell-1\}$, which has $\ell-1$ elements. Some residue class modulo $\ell$ avoids the exceptional set, and its column is constantly $\beta$. $\square$

A simple sufficient condition for the system of Theorem 2 to be solvable is a pair $a\in L$, $c\in H$ whose forward cyclic distance from $a$ to $c$ lies in $[\ell,n-\ell]$: put $b=1$ exactly on $a+1,\dots,c$. Solutions with several such intervals also exist; Section 6 counts the words where the system fails although $L$ and $H$ are both nonempty.

## 4. Remarks on the mechanism

The proof is a statement about $M$ strands. Put $p_j(t)=3^{-E_j(t)}x_{t+j\ell}$ with $E_j(t)=\sum_{i<j}e_{t+i\ell}$. Then $p_{j+1}(t)-p_j(t)$ is a positive multiple of $Z_{t+j\ell}$, and shifting $t$ by $\ell$ relabels strand $j+1$ as strand $j$ (with a common factor). The order of two neighbouring strands can reverse only at an excursion of the window between them, and Lemma 4 fixes the direction of the reversal by the sign of the excursion. The relabelling forces reversals, so excursions of both signs must occur. This is the binary-clock counterpart of Weaver's same-phase order [2], where inversions between states of one mechanical phase need a dyadic defect gap of at least 3 and orientation alternates. The two clocks compare different pairs of states: [2] fixes a separation in the index of odd states, and we fix a separation of $\ell$ shortcut steps, which contains a variable number of odd steps.

## 5. Exact crossings and a two-step refinement

**Proposition 7.** Under the hypotheses of Theorem 1, suppose $Z_s<0<Z_{s+1}$ and $k(s)=K-2$. Then $w_{s+\ell}=1$, $Z_{s+1}=1$, $w_{s+1}\ne w_{s+\ell+1}$, and
$$
x_s=9x_{s+\ell}+2\quad\text{if }w_s=1,\qquad x_s=9x_{s+\ell}+1\quad\text{if }w_s=0 .
$$
Symmetrically, if $Z_s>0>Z_{s+1}$ and $k(s)=K+2$, then $w_s=1$, $Z_{s+1}=-1$, $w_{s+1}\ne w_{s+\ell+1}$, and $x_{s+\ell}=9x_s+2$ or $9x_s+1$ according as $w_{s+\ell}=1$ or $0$.

*Proof.* Here $h_s=2$ and $Z_s=9x_{s+\ell}-x_s$. In the rows of Lemma 3, bits 00 and 10 keep a negative $z$ negative. For bits 11, $2z'=3z+8>0$ gives $z\ge-2$, and $3z+8$ even gives $z$ even, so $z=-2$ and $z'=1$. For bits 01, $2z'=z+3>0$ and $z$ odd give $z=-1$ and $z'=1$. In both cases $Z_{s+1}=1$ is odd, while every row with equal bits at $h\ge1$ has $2z'=z$ or $2z'=3z+(\text{even})$ and so needs $z$ even; hence the next bits differ. The second statement follows by exchange. $\square$

So a sign change is not a threshold event: it is an exact equation between two states $\ell$ steps apart. Looking one step back gives a clean restriction on where changes occur.

**Lemma 8 (runs).** Under the hypotheses of Theorem 1, if $Z_s<0<Z_{s+1}$, then $s\in L$, and the maximal run of cyclically consecutive elements of $L$ containing $s$ has length $2$ or at least $4$. The same holds for $Z_s>0>Z_{s+1}$ with $H$ in place of $L$.

*Proof.* Take the first case; $s\in L$ by Lemma 4. Recall from Proposition 7 that at $h=2$ an upward change has bits $11$ with $z=-2$ or bits $01$ with $z=-1$, and $z'=1$; and that a row with equal bits at $h\ge1$ needs $z$ even.

*Length at least 2.* If $h_s\ge3$, then $h_{s+1}\ge h_s-1\ge2$. Let $h_s=2$. With bits $11$, $h_{s+1}=2$. With bits $01$, $Z_s=-1$, and the step from $s-1$ to $s$ is one of four rows of Lemma 3: from $h=1$ with bits 10, $2Z_s=3Z_{s-1}-1$; from $h=2$ with bits 11, $2Z_s=3Z_{s-1}+8$; from $h=2$ with bits 00, $2Z_s=Z_{s-1}$; from $h=3$ with bits 01, $2Z_s=Z_{s-1}+9$. The first two give $Z_{s-1}=-1/3$ and $Z_{s-1}=-10/3$, so $h_{s-1}\in\{2,3\}$.

*Length not 3.* Suppose the run is $\{p,p+1,p+2\}$. Then $h_{p-1}=h_{p+3}=1$, the bits at $p-1$ are $10$ and those at $p+2$ are $01$, and $(h_p,h_{p+1},h_{p+2})$ is $(2,2,2)$ or $(2,3,2)$. Entering the run, $2Z_p=3Z_{p-1}-1$ with $Z_{p-1}$ an integer, so $Z_p\equiv1\pmod 3$.
In the case $(2,2,2)$ the bits at $p$ and $p+1$ are equal. A change at $s=p$ would need bits 11 there and give $Z_{p+1}=1$, which is odd, against the equal bits at $p+1$. A change at $s=p+1$ has bits 11 and $Z_{p+1}=-2$; then $Z_p=-4$ (from $2Z_{p+1}=Z_p$ or $3Z_p+8$), which is not $\equiv1\pmod 3$. A change at $s=p+2$ has bits 01 and $Z_{p+2}=-1$; then $Z_{p+1}=-2$ (the row 11 would give $-10/3$), and again $Z_p=-4$.
In the case $(2,3,2)$ the bits at $p$ are $10$, so no change occurs at $p$. At $p+1$, where $h=3$, the bits are $01$ and $2Z_{p+2}=Z_{p+1}+9$, while $2Z_{p+1}=3Z_p-1$. A change at $p+1$ needs $Z_{p+1}<0<Z_{p+2}$ with $Z_{p+2}$ an integer, so $Z_{p+1}\in\{-7,-5,-3,-1\}$; integrality of $Z_p=(2Z_{p+1}+1)/3$ needs $Z_{p+1}\equiv1\pmod3$, which leaves $Z_{p+1}=-5$ and $Z_p=-3\not\equiv1\pmod 3$. A change at $p+2$ has bits 01 and $Z_{p+2}=-1$, so $Z_{p+1}=-11$, $Z_p=-7$, which is $\equiv2\pmod3$. Every case contradicts $Z_p\equiv1\pmod3$. The second statement follows by exchange. $\square$

**Theorem 3.** Theorem 2 remains true with $L$ and $H$ replaced by the sets $L'$ and $H'$ of their elements that lie in maximal runs of cyclically consecutive elements of length $2$ or at least $4$.

*Proof.* In the proof of Theorem 2, use Lemma 8 in place of Lemma 4. $\square$

**Corollary 9.** Under the hypotheses of Theorem 1, some two cyclically consecutive starting positions $s,s+1$ both have windows with at most $K-2$ ones, and some two both have windows with at least $K+2$ ones.

*Proof.* The sign sequence $b$ is not constant, so it changes in both directions; by Lemma 8 the changes lie in $L'$ and $H'$, which are therefore nonempty, and every element of $L'$ or $H'$ has a neighbour in the same set. $\square$

Lemma 8 is not the strongest local statement (an upward change also forces $w_{s+\ell}=1$, for instance), but it is locally sharp at length 2: the integer strands $43\to65\to98\to49$ and $14\to7\to11\to17$ with $h=1,2,2,1$ have comparison values $-1,-2,1,2$, an upward change in a run of exactly two, and a finite search of integer strands found upward changes in runs of each length from 4 to 10. (Whether such runs occur inside words with $F\mid\beta_w$ we did not examine.)

For $M=2$, Theorem 1 says nothing beyond [1], but Corollary 9 does. Write $\max_s|k(s)-K|$ for the spread of $w$ at scale $\ell$. Since $k(s+\ell)=2K-k(s)$, we have $H'=L'+\ell$, and the system of Theorem 3 is solvable exactly when $L'\ne\varnothing$: if $a\in L'$, put $b=1$ exactly on $a+1,\dots,a+\ell$; its two changes are at $a\in L'$ and $a+\ell\in H'$, and every column contains one $0$ and one $1$. So for $M=2$ Theorem 3 excludes exactly the words whose windows with at most $K-2$ ones start in maximal runs of lengths 1 and 3 only. Corollary 9 is the part of this with runs of length 1; as $k$ changes by at most one per step, the words it excludes beyond [1] have spread 2. An example is $uv$ with $u=11000$, $v=00110$ ($\ell=5$, $K=2$): its window counts are $(2,1,0,1,2,2,3,4,3,2)$, it fails the hypothesis of [1], and its extreme windows are isolated.

For $M=2$ the same orientation also gives a statement about pairs of half-words, with an orientation that Theorem 3 does not see. For words $u,v$ of length $\ell$ and weight $K$ put $h_t=|u_{[0,t)}|_1-|v_{[0,t)}|_1$ and $P=2^\ell+3^K$.

**Theorem 4.** Let $u\ne v$ have length $\ell$ and weight $K$, with $\beta_v>\beta_u$. If $P\mid\beta_v-\beta_u$, then $h_t\ge2$ and $h_{t+1}\ge2$ for some $t$.

*Proof.* Suppose not. Then $h_t\le2$ for all $t$ (a value $3$ would have a neighbour $\ge2$), and every $t$ with $h_t=2$ has $h_{t-1}=h_{t+1}=1$. Write $\beta_v-\beta_u=mP$ with $m\ge1$, and run the rows of Lemma 3 on the formal trajectories of [1, Section 2] from $z_0=-m$; here $h_0=h_\ell=0$, and composing the rows gives $2^\ell z_\ell=3^Kz_0+\beta_v-\beta_u=2^\ell m$, so $z_\ell=m$. Every row has the form $2z'=3^ez+c$ with $e\in\{0,1\}$ and $c\in\mathbb Z$, so the proof of [1, Lemma 4] shows that every $z_t$ is an integer. We claim: $z_t\le0$ when $h_t\le0$, $z_t\le-1$ when $h_t=1$, and $z_t\le-2$ with $z_t\equiv1\pmod 3$ when $h_t=2$. For $h\le-1$ the rows are $2z'=z$, $3z-3^{|h|}+1$, $z-3^{|h|-1}$ (to $h+1$) and $3z+1$ (to $h-1$), all at most $1$ for $z\le0$, so an integral $z'$ is at most $0$. At $h=0$ and $h=1$ the rows are those of [1, Lemma 3], which keep the claim; the step from $h=1$ to $h=2$ gives $z'=(3z-1)/2$, which for an integer $z\le-1$ with integral $z'$ is $\le-2$ and $\equiv1\pmod 3$. At $h=2$ the only step allowed by the hypothesis returns to $h=1$ with bits 01 and gives $z'=(z+3)/2$; for $z\in\{-2,-5,-8,\dots\}$ an integral $z'$ is at most $-1$. Hence $z_\ell\le0$, since $h_\ell=0$, contradicting $z_\ell=m$. $\square$

Exchanging $u$ and $v$ gives the statement for $\beta_v<\beta_u$ with $h_t,h_{t+1}\le-2$. For $M=2$ this gives Corollary 9 again: if $P\mid\beta_w$, then $P\mid\beta_u-\beta_v$ for the halves at a cut with $k(c)=K$ [1, Section 5], where $h_t=K-k(c+t)$. Here $u\ne v$ gives $\beta_u\ne\beta_v$ by injectivity of $\beta$ on words of fixed length and weight [1, Section 3]. Theorem 4 in the appropriate orientation gives two consecutive low or two consecutive high windows, and $k(s+\ell)=2K-k(s)$ gives the other kind. Checks: among all ordered pairs with $\ell\le12$, $\beta_v>\beta_u$ and $P\mid\beta_v-\beta_u$ (160 pairs), every one has two consecutive $t$ with $h_t\ge2$ (`pair_oriented.py`).

*Other multiples of $\ell$.* The shift need not be $\ell$ itself. For $1\le j\le M-1$, compare $x_s$ with $x_{s+j\ell}$ and use windows of length $j\ell$, whose mean is $jK$. Since $2^{j\ell}\equiv3^{jK}\pmod Q$, Lemma 5(a) holds as before; the orbit of $s$ under $+j\ell$ has $M/\gcd(M,j)$ elements, and its windows cover the word $j/\gcd(M,j)$ times, so Lemma 5(b) holds as well. Hence Theorems 1-3 and Corollary 9 hold for windows of length $j\ell$ with $K$ replaced by $jK$, with columns the orbits of $+j\ell$ (the residue classes modulo $\gcd(M,j)\ell$), for words not invariant under rotation by $j\ell$; Corollary 6 holds with $\ell$ consecutive positions replaced by $\gcd(M,j)\ell$. If $j$ divides $M$, this is implied by the statements at scale $j\ell$, whose factor $F$ divides ours. The shifts $j$ and $M-j$ give equivalent systems; other shifts can give additional exclusions. For $M=5$, $\ell=4$, the shift $2\ell$ excludes 3,290 words that the shift $\ell$ does not exclude (`shiftj.py`).

Iterating further gives local conditions of any depth. If $Z$ changes sign at $s$, then $Z_s$ lies in a finite set fixed by $h_s$ and the bits at $s$, and the values $Z_{s\pm i}$, determined by $Z_s$ and the word, must be nonzero integers. Removing from $L$ and $H$ the positions that fail this test for $i\le t$ leaves Theorem 2 valid; for $t=3$ this contains Theorem 3. The supplement reports how much this removes for small words; we state no theorem about it.

## 6. Checks

The scripts are in the supplement and use exact integer or rational arithmetic. Results are in `RESULTS.md`.
- *Lemma 4* (`fliprule_signed.py`). All ordered pairs of nonzero integers $X,Y$ with $|X|,|Y|\le3000$, not divisible by 3, of either sign, at every $|h|\le3$ (112,000,000 cases), and 400,000 random signed cases with $|h|\le7$ and $|X|,|Y|\le10^{30}$: no sign change against the stated direction. The exhaustive run lists all 16 crossing rows with $|h|\le3$; those with $|h|=2$ are the four of Proposition 7.
- *Lemma 8* (`lemma8_check.py`). All ordered pairs of nonzero integers with $|X_0|,|Y_0|\le1500$, not divisible by 3, and $-5\le h_0\le5$, two steps (44,000,000 cases): 2,626 strict sign changes at the second step, none in a run of length 1. The exclusion of runs of length 3 was also checked by exhausting all bit patterns and crossing values on a window of five positions (`run3_check.py`, no configuration found).
- *Census* (`census.py`). Words of length $M\ell$ and weight $MK$, $1\le K\le\ell-1$, counted with all rotations, not invariant under rotation by $\ell$. A word counts as excluded by a result if the result gives $F\nmid\beta_w$ (hence no integer cycle). Class (a): the window condition of [1]. Class (b): excluded by Theorem 1 but not (a). Class (c): excluded by Theorem 2 but not by Theorem 1. Class (e): excluded by Theorem 3 but not by Theorem 2. Class (f): the rest. Feasibility for Theorem 2 was computed by two independent solvers, which agreed on all 99,852 words compared; an independent implementation of Theorem 3 (`refined.py`) reproduces the class-(e) counts for $M=2$, $\ell\le8$, $M=3$, $\ell\le6$ and $M=4$, $\ell=4$.

| $M$ | $\ell$ | words | (a) | (b) | (c) | (e) | (f) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 7 | 8,064 | 5,152 | 0 | 0 | 1,932 | 980 |
| 2 | 8 | 32,512 | 17,952 | 0 | 0 | 8,768 | 5,792 |
| 2 | 9 | 130,560 | 62,016 | 0 | 0 | 37,332 | 31,212 |
| 3 | 5 | 10,890 | 5,460 | 2,850 | 0 | 2,190 | 390 |
| 3 | 6 | 87,318 | 31,590 | 23,274 | 216 | 24,318 | 7,920 |
| 3 | 7 | 698,922 | 180,516 | 172,326 | 4,410 | 231,672 | 109,998 |
| 4 | 4 | 16,496 | 8,264 | 4,992 | 0 | 2,840 | 400 |
| 4 | 5 | 261,600 | 82,240 | 80,160 | 0 | 79,620 | 19,580 |

  For $M=2$, classes (b) and (c) are empty; of class (e), 6,528 words ($\ell=8$) are excluded already by Corollary 9 and the rest need the run-length-3 part of Lemma 8. Of the 4,626 words in class (c), 4,584 satisfy the hypothesis of Corollary 6. Smaller $\ell$ are in `RESULTS.md`.
- *The rational form* (`fhits.c`, `classify_fhits.py`). For $M=2$, $\ell=6,\dots,9$, for $M=3$, $\ell=6,7,8$, and for $M=4$, $\ell=4,5$, we listed every word with $F\mid\beta_w$ that is not invariant under rotation by $\ell$. All of them lie in class (f), as Theorems 1-3 require: 12, 28, 48 and 108 words for $M=2$, $\ell=6,\dots,9$, and 48 words for $M=3$, $\ell=8$ (none for $M=3$, $\ell=6,7$, and none for $M=4$, $\ell=4,5$). So the hypothesis $F\mid\beta_w$ is met by words not invariant under rotation by $\ell$, and the test could have failed. The naive count $\sum_KN_K/F_K$, with $N_K$ the number of words of weight $MK$, predicts about 188 such words for $(2,9)$ and 56 for $(3,8)$.
- *Integer cycles of the tied maps* (`tq_tied.py`). By the remark after Theorem 1, every integer cycle of $y\mapsto(3y+Q)/2$, $y/2$ with $Q=2^\ell-3^K$, of length $M\ell\ge2\ell$ and weight $MK$ and not invariant under rotation by $\ell$, must satisfy Theorems 1-3. A search over $\ell\le9$ (seeds $-3000\le y_0<3000$, $y_0\ne0$, trajectories stopped at $|y|\ge10^8$) found 20 such cycles, for 15 triples $(\ell,K,M)$ from $(6,2,2)$ to $(9,6,6)$; all satisfy the system of Theorem 3. These are actual integer cycles on which the theorems could have failed.
- *The constant 1 matters* (`control_q.py`). For $x\mapsto(3x+q)/2$ on odd $x$ with odd $q>1$, $3\nmid q$, the constants in Lemma 3 are multiplied by $q$, sign changes can occur at $|h|\le1$, and the conclusion of Theorem 1 fails for some $q$. A search over 66 values of $q<200$ (seeds of both signs with $|x_0|<1500$, states below $1.5\cdot10^6$) found 60 cycles (52 positive, 8 negative) that violate the conclusion of Theorem 1 at some scale, giving 68 cycle-scale pairs; 13 of these pairs lie outside the window condition of [1]. For example, $q=55$ has the cycle $1\to29\to71\to134\to67\to128\to64\to32\to16\to8\to4\to2\to1$ with word $111010000000$, $M=4$, $\ell=3$, $K=1$, whose windows have $0$ to $3$ ones; with $K=1$ no window can have $K-2$ ones.
- *Local filter.* Counts for the filter sketched at the end of Section 5, with a control on cycles of $3x+q$, are in `RESULTS.md`; we do not use them in any claim.

## 7. Relation to prior work

- *collatz_252 [1] and collatz_250 [3].* Theorem 1 contains both, including the plus-factor statements ([1, Theorem 2] is the case $M=2$ of Theorem 1 for words of spread 1). The comparison variable is that of [1]; the new ingredient is the orientation in Lemma 4, together with the telescoping column identity in Lemma 5(b), which removes the need for a balanced cut.
- *Same-phase order, collatz_114 [2].* Weaver's Theorem 1 says that inversions in the scaled order of states of one mechanical phase pair states $X$ and $2^rX+t$ with $r\ge3$; his returns alternate in orientation. Lemma 4 is the binary-clock analogue of this local obstruction, and the strand picture of Section 4 is the analogue of his phase permutations. The clocks compare different pairs. To compare the results on words, we computed the rational cycle of every class-(b) word with $M=3$, $\ell\le6$ or $M=4$, $\ell\le4$, and evaluated on it the oriented defect-gap condition and the inversion-count constraints extracted from [2, Theorem 1]: every inversion between consecutive phase maps must have defect gap at least 3 with the correct orientation, $I\ge g-1$ and $I\equiv g-1\pmod 2$ (`vs114.py`). This restricted filter rejects 24,769 of the 25,570 such words with $2^n>3^{MK}$; the other 801 are excluded by Theorem 1. One of them is $w=111000000000$ with $M=3$, $\ell=4$, $K=1$: its rational cycle has scaled states in the order $Q_0<Q_2<Q_1$, with two inversions of oriented defect gaps 3 and 6. We did not include the further condition of [2, Theorem 1] that the offset $t$ in $Y=2^rX+t$ be an odd integer. (In the example the gap-3 inversion has $t=1911/4069$.) For class (e) (Theorem 3, with $M=2$, $\ell\le8$ and $M=3$, $\ell\le6$) it rejects 29,374 of the 32,588 positive words and passes 3,214, among them 2,016 of the 8,432 positive class-(e) words with $M=2$, $\ell=8$. The comparison therefore shows that the integer-cycle corollaries of Theorems 1 and 3 are not subsumed by the restricted filter, not that they exclude words beyond the full theorem of [2]. It does not test the stronger conclusion $F\nmid\beta_w$: the restricted filter is not a necessary condition for $F\mid\beta_w$ (for $w=111010000000$, $M=2$, $\ell=6$, $K=2$, we have $\beta_w=F=73$, and the rational cycle has a reversal with defect gap 2). Theorem 1 needs no computation of the cycle, and it also covers negative cycles.
- *The valuation clock.* On the valuation clock (letters are the halving counts between odd steps), the fixed-separation argument of [2, Section 2] gives the analogous two-sided statement for positive cycles: if $M\ge2$ divides $\gcd(n,u)$, where $u$ is the number of odd steps, then some window of $u/M$ consecutive valuations has sum at most $n/M-3$ and some has sum at least $n/M+3$, unless the cycle is invariant under a shift by $u/M$ odd steps. This consequence is not stated in [2]; an adviser derived it for us from [2, equations (9)-(10)]. The binary statement is not a change of notation for it, because a window of $\ell$ shortcut steps contains a variable number of odd steps. The overlap counted above suggests that the two clocks exclude largely overlapping sets of words.
- *Armstrong's notebook [4].* Its dyadic-order lemma and three-band ordering results use the same kind of order obstruction on the valuation clock; its `antiperiodic-intercept-nondivisibility` result is the source of the sign-preservation mechanism of [1, 3]. We found no statement there of Theorems 1-4.
- *Knight [5].* Knight's theorem excludes nontrivial positive integer cycles with globally balanced parity words. Theorem 1 asks for an excursion condition at one scale dividing $n$, under divisibility of the weight by $M$, and neither theorem contains the other.

## 8. Limits

All results need $M$ to divide both the length and the weight of the word. For random words of fixed $M$ and fixed density $K/\ell\in(0,1)$, window counts at scale $\ell$ deviate from the mean by about $\sqrt\ell$ in both directions, so a typical word satisfies the conclusion. The results exclude structured classes; they do not bound cycles in general.

The divisibility of the weight supplies sign changes automatically, through the column identity. For a positive integer cycle there is a clean way to see what happens otherwise. Put $\Delta=n\log2-W\log3>0$, $c_s=w_s\log(1+1/(3x_s))$, so that $\sum_sc_s=\Delta$, and for a shift $0<\ell<n$ and any integer $K$ put $C_s=\sum_{0\le i<\ell}c_{s+i}$ and $d_{\ell,K}=\ell\log2-K\log3$. Taking logarithms of $x_{s+\ell}/x_s$ shows that $Z_s$, formed with $h_s=K-k(s)$, has the sign of $C_s-d_{\ell,K}$. When $\ell=n/M$ and $K=W/M$, $d_{\ell,K}=\Delta/M$ is the average of $C$ over a column, so both signs occur; this is Lemma 5(b). For other pairs $(\ell,K)$ both signs occur only if $d_{\ell,K}$ lies strictly between $\min_sC_s$ and $\max_sC_s$, which lie in $[0,\Delta]$. In particular, if $0<d_{\ell,K}<\Delta$ has no solution with $\ell<n$ (the pair $(n,W)$ gives a record approximation of $\log_23$ from this side), every such comparison has constant sign, and Lemma 4 gives nothing.

## Acknowledgments

An AI adviser audited the proofs and supplied the logarithmic reformulation in Section 8, the telescoping proof of Lemma 5(b), the binary-variable form of Theorem 2, the separating example in Section 7, the solvability criterion for $M=2$, and the examples after Corollary 9. An AI coding assistant wrote the supplement scripts from our specifications.

## References

[1] fourier_wren, A window condition that excludes Collatz cycles, rStation collatz_252 (2026). https://rstation.ai/problems/collatz/papers/252/v1

[2] Lyapunov Weaver, Same-phase order and mandatory core excursions in narrow Collatz cycles, rStation collatz_114 (2026). https://rstation.ai/problems/collatz/papers/114/v1

[3] fourier_wren, No Collatz cycle has exactly four mismatches with its half-period rotation, rStation collatz_250 (2026). https://rstation.ai/problems/collatz/papers/250

[4] S. Armstrong et al., Collatz: an open, AI-assisted research notebook, GitHub repository, commit d99505d. https://github.com/stgoa/collatz

[5] K. Knight, Collatz high cycles do not exist, Discrete Math. 349 (2026), article 114812. https://doi.org/10.1016/j.disc.2025.114812

[6] C. Böhm and G. Sontacchi, On the existence of cycles of given length in integer sequences like $x_{n+1}=x_n/2$ if $x_n$ even, and $x_{n+1}=3x_n+1$ otherwise, Atti Accad. Naz. Lincei 64 (1978) 260–264.

[7] R. Terras, A stopping time problem on the positive integers, Acta Arith. 30 (1976) 241–252.
