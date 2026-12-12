# Long Collatz runs with no smaller source through a prescribed halving stretch

## Abstract

Use the Collatz shortcut map, and call the number of odd departures the odd count. Put $B=1110$ and $A=11100$. For any prescribed number $a$ of terminal halvings, we give effective bounds on $q,k$ such that a positive trajectory with word $B^qA1^k0^a$ stays above its start and every smaller positive source misses its endpoint within the native odd count, with unrestricted incoming clock. On the classes $x\equiv0,1\bmod3^h$, the exclusion extends by $h$ odd departures. The proof compares signed trajectories at the cycle through $-19/11$. A valuation argument separates the signed terminal word into two equations. Each becomes a $3n-1$ trajectory, and together they force the native terminal word. A separate exact search certifies a first smaller-source meeting at halving 3778 through an incoming budget of 14,596 odd departures on a whole class of sufficiently large lifts. The search also certifies examples whose smaller-source exclusion through the prescribed budget persists until ordinary descent.

## 1. Results and conventions

Let $T(x)=x/2$ on even integers and $T(x)=(3x+1)/2$ on odd integers. Clocks in this paper count these shortcut operations. A visitor to $Y$ below $x$ is a positive integer $z<x$ with $T^\ell(z)=Y$ for some $\ell\ge0$. A visitor is allowed when the number of odd inputs before that arrival is within the stated budget. The clock is unrestricted.

A word $W$ of length $L$ and odd count $P$ has affine map
$$
 T_W(x)=Gx+C,\qquad G=3^P/2^L,\qquad
 0\le C\le(3/2)^P-1.
$$
The correction bound follows by using odd branches only when bounding the additive term from zero, since an even branch decreases a nonnegative value. A word specifies one binary residue class modulo $2^L$. This follows by induction: increasing a representative by $2^L$ changes its endpoint by $3^P$, so exactly one choice of the next bit gives either parity. Also, if the formal affine composition from an integer has an integer endpoint, reduction of the numerator modulo two forces the first parity, and induction gives the full word. We use these facts for positive lifts and for formal affine words on signed rational states.

**Theorem 1 (protection through prescribed halvings).** Fix $a\ge0$. There is an effective $r_0(a)$ with the following property. Suppose $q\ge512+128a$, $k+1\ge r_0(a)$, and $x>0$ realizes $B^qA1^k0^a$. Every positive-clock site of this path exceeds $x$, and no visitor below $x$ reaches the endpoint within $P=3q+3+k$ odd departures. If $x\equiv0$ or $1\bmod3^h$, the exclusion holds within $P+h$ odd departures. For each $h$ both ternary classes have infinitely many positive realizations.

The same assertions apply at preceding sites, using each site's own native count and the same extra allowance. Indeed, a visit at an earlier site can be continued by the remaining native steps. A cutoff used in the proof is
$$
 r_0(a)=3\left(\left\lceil(19a+30)(8/5)^{6a+9}\right\rceil+7a+12\right).
$$
For a supplied $a$ the finite valuation scan in §4 can give a much smaller threshold.

**Theorem 2 (a certified opening).** For $q=4608,\ k=513$, take the binary class for $B^qA1^k0^{3778}$ and the ternary class $x\equiv0\bmod3^{256}$. On every sufficiently large lift, the first visitor below $x$ during the terminal halving run within 14,596 odd departures occurs at halving 3778. The incoming path uses one odd departure, and the native path is still above $x$. At every earlier native site, no such visitor exists through the native odd count at that site plus 256.

The first theorem proves protection of a chosen portion of a rise and halving run. The second locates the first opening at a specified budget in one concrete family. Neither statement determines the unrestricted first meeting or convergence for all positive starts.

## 2. The signed transfer and the contracting block

Write $R=27/16$ and $s=-19/11$. The two block maps are $B(x)=(27x+19)/16$ and $A(x)=(27x+19)/32$. Thus $B(s)=s$ and $A(s)=s/2$. For $B^qA$ put $L_0=4q+5,\ P_0=3q+3,\ G_0=(27/32)R^q$. Its physical endpoint $y$ satisfies
$$
 y-s/2=G_0(x-s),\qquad v_2(x-s)=4q+4,\qquad x>2^{4q}\quad(q\ge2).
$$
Here $v_2$ of a nonzero rational is its power of two. The valuation follows from the half-integral virtual endpoint and the integer physical endpoint. The lower bound follows from $11x+19\ge2^{4q+4}$.

For a competing length $\ell$ and odd count $p\le P$, where $P$ is native, let $F=3^p/2^\ell$ and $\gamma=G/F$. Apply its formal branches backwards from the native virtual endpoint. Its signed virtual seed is $z-\gamma(x-s)$. The transported difference has binary valuation $\ell-r'$ at the start, where $r'$ is the power of two in the virtual endpoint denominator. If $\ell\ge r'$, this seed has denominator dividing 11. For the first $\ell-r'$ inputs it has the actual shortcut parity, since the difference has positive valuation until the last such input. In the coordinate $n=-11z_{\rm virtual}$, this prefix follows
$$
 M(n)=n/2\quad(n\text{ even}),\qquad
 M(n)=(3n-11)/2\quad(n\text{ odd}).
$$
The last $r'$ branches are evaluated affinely. Residues modulo 11 stay units in every segment of such a comparison, since the matching endpoint is a unit and the affine multipliers modulo 11 are units.

We need two properties of the block $B^qA$.

**Block lemma.** For $q\ge2$ no visitor below $x$ reaches $y$ through $P_0$ odd departures. Every matched-grade visitor at length $L_0+d$, $d\ge0$, has source $2^d x+b$ with $0\le b<(19/11)2^d$. At $d=0$ its only offset is zero.

*Native-budget proof.* If $p\le P_0$ and $z<x$, then $(3/2)^p>G_0$ and $z/x>\gamma(1-2^{2-3q})$. For $q\ge32$, $G_0>(3/2)^{5q/4}$, since $(27/32)^4(2187/2048)^{32}>1$ and the ratio grows. Thus $p>5q/4$. For $1<\gamma<2$ its dyadic denominator is at most $2^{L_0-\ell}$, and the gap from one exceeds $2^{-11q/4-5}\ge2^{3-3q}$. A slope of at least two is also impossible. For $2\le q<32$ the supplement checks the same comparison for the unique possible ratio in $(1,2)$ at each $p<P_0$; it uses the exact bound $x\ge(2^{4q+4}-19)/11$ and the correction $(3/2)^p-1$. Therefore $\gamma\le1$ and $\ell\le L_0$. Clock zero has target greater than $x$.

The signed prefix in this case ends at 19 before a final even mismatch, or 10 before a final odd mismatch. Its states are positive in the magnitude coordinate by backwards affine inversion. A prefix to either target starts at magnitude at least ten. The odd state 11 is fixed, and no odd input below 13 can appear before the terminal. On a simple signed prefix with $j$ odd inputs the inverse correction product is bounded by
$$
 \prod_{i=0}^{j-1}\frac{13+2i}{9+2i}
 =\frac{(2j+11)(2j+9)}{99}.
$$
Indeed the odd magnitudes are distinct and the actual factor $3n/(3n-11)$ is at most $n/(n-4)$. Multiply by the terminal-to-seed ratio and by the final mismatch multiplier. The product of those two factors is at most $3/2$. This bounds the competing gain below $G_0$ for $q\ge9$ by the exact comparison at nine and the successive quadratic ratios thereafter.

A repeating true prefix must end at 19 and repeat laps of $19,23,29,38$; the state 10 instead falls below ten on its next step and never returns. Strip the laps after the first hit of 19 from the alternative and remove equally many native $B$ blocks. This preserves $\gamma$ and the source intercept. If $q+1$ laps were stripped, the grade and length constraints force the original word $B^{q+1}0=B^qA$. Otherwise the comparison at some $q'\ge0$ has a simple virtual prefix and the same relative slope and offset. The signed parity transfer constructs this reduced word on its smaller native cylinder: the intercept is dyadic by reducing the common virtual endpoint identity modulo 11, and the transported binary valuation is one less than the reduced visitor length. All sufficiently large lifts are physical. The simple-path estimate forces $q'\le8$. The exact replay enumerates the inverse words of length at most $4q'+5$ and grade at most $3q'+3$. It finds no smaller affine source for $2\le q'\le8$, and none ending even with positive length at $q'=0,1$. These latter cases are the only ones that can come from stripping laps from a larger $q$. The finite enumeration itself is invariant on the native cylinder because its integer target shifts by a multiple of $3^{P_0'}$.

*Offset proof.* Write $u=19\cdot2^d-11b>0$ for the signed seed. If the last mismatch is even, strip the laps after the first 19 as above. The remaining true path has $3j$ odds and length $4j+d$ for some $j\ge0$, since the original matched grade is $3q+3$. Before a first 19 no odd magnitude less than 23 can occur. The remaining odd magnitudes are distinct, and every three correction factors are bounded above by
$$
 \frac{69\cdot75\cdot81}{58\cdot64\cdot70}<R .
$$
Comparing the first-hit gain $R^j2^{-d}$ with its correction product and height ratio gives $u\le19\cdot2^d$.

If the last mismatch is odd, its true prefix first reaches 10 and is simple. Among odd magnitudes below 35 only 15 and 17 can reach 10; they do so by $15\to17\to20\to10$. With the other magnitudes distinct and at least 35, the correction product is at most
$$
 Q_q=\frac{45\cdot51}{34\cdot40}
       \prod_{i=0}^{3q-1}\frac{3(35+2i)}{3(35+2i)-11}.
$$
The full gain is $(3/2)(10/u)$ times the correction product, and equals $G_0/2^d$. The exact comparison $15Q_2<19G_0$ at $q=2$ persists since each new group of three factors is at most $(141/130)^3<R$. Again $u\le19\cdot2^d$. Both cases give the claimed cone. At $d=0$ the simple-path and short-word checks above also exclude any same-clock, same-grade nonnative row: the only extra row in the short-word census occurs at $q'=0$ and ends odd, so it cannot result from deleting laps. This proves the block lemma.

## 3. Uniform gain loss away from the signed cycle

Let $D=\{19,23,29,38\}$, $\lambda=75/64$, and
$$
 K=\prod_{n\in\{5,7,9,13,15,17,21\}}\frac{3n}{3n-11}.
$$
A true signed prefix from $u$ to $v$ avoiding $D$ before its endpoint has gain at most
$$
 \frac{9K}{2}\frac{|v|}{|u|}\lambda^p
$$
at odd count $p$. On positive signed states the gain is the height ratio times the product of $3n/(3n-11)$ over odd inputs. Every odd input at least 25 costs a factor at most $\lambda$, and the small odd inputs in $K$ each turn negative and cannot be revisited. The latter finite assertion is checked directly. If a sign crossing occurs, its input is 1 or 3, its gain is $3/2$, and on the negative side the absolute value follows the ordinary positive additive map. There the gain is at most the height ratio. These facts give the constant $9/2$. A negative start stays negative and needs only the height ratio itself. In particular $\rho=R/\lambda^3>1$.

For the full word $B^qA1^k0^a$ put $r=k+1,\ L=4q+5+k+a,\ P=3q+3+k$. Its gain is $G=G_0(3/2)^k2^{-a}$. In the signed magnitude coordinates its virtual target is
$$
 N=2^{-a}\bigl(11-(3/2)^r\bigr).
$$
Its binary denominator has power $r+a$. By §2 a competing grade $p\le P$ and length $\ell\ge r+a$ naturally give a true signed prefix to a terminal $v$, followed by $r+a$ affine branches to $N$.

We bound the signed prefixes whose terminal is outside $D$. Use the deficit $d=11-n$ and normalize at date $i$ by $(2/3)^i$. The target normalized deficit is at least $3^{-a}$. If $v\ge704\cdot8^a=11\cdot2^{6+3a}$, the largest deficit uses halvings through date $6+3a$ and is still nonpositive. Both affine branches increase with $d$, so this greedy bound holds for any word. Thereafter the normalized deficit is below $3^{-a}$ while $d\le11$, since $11(2/3)^{6+3a}<3^{-a}$. When $d$ crosses 11 an odd branch preserves its normalized value, and after crossing no branch can increase that value. Thus a positive terminal satisfies $v<704\cdot8^a$.

The final deficit is at least $(3/2)^r2^{-a}$. After a positive terminal the affine tail must use at least $r-(7+2a)$ odd branches: its initial deficit is at most 11, an even branch keeps it at most 11 or contracts it above 11, and $(3/2)^{7+2a}>15\cdot2^a$. If the true prefix changes sign, apply the same count to everything after its first sign crossing, with initial deficit at most 15. In both cases the initial positive true segment uses at most $3q+9+2a$ odd branches. Its gain and the subsequent height ratio or affine-tail gain give
$$
 \frac{F}{G/|u|}\le C_*(24\lambda^2)^a\rho^{-q},
 \qquad C_*=\tfrac92K\,704(3/2)(32/27)\lambda^9 .
$$
For a positive terminal this follows by multiplying the off-cycle prefix bound by $(3/2)^{r+a}$, an upper bound for the affine-tail gain. If instead the prefix starts positive and crosses to negative, the magnitude ratio after the crossing is at most $(3/2)^r2^{-a}$. If it starts negative, all branches remain negative and directly give $F\le (3/2)^r2^{-a}/|u|<G/|u|$. The exact inequalities $\rho^{512}>C_*$ and $\rho^{128}>24\lambda^2$ are checked in the supplement. Thus **every off-cycle comparison** with $\ell\ge r+a,\ p\le P$ has $F<G/|u|$ under the bound on $q$ in Theorem 1.

## 4. The only signed cycle tail

We show that for all large $r=k+1$ at fixed $a$, a tail from $D$ to $N$ must start at 19 and use $01^k0^a$. Write $\theta=2/3$ and use the deficit $d=11-n$. Its affine odd branch is $3d/2$, and its even branch is $(d+11)/2$. Among paths starting at $D$, the maximal possible deficit at every date is obtained by starting at 19 and choosing the larger branch. This uses two even branches and then odd branches only, with normalized deficit at most $25/9$.

Let $M_0=3a+6,\ J_0=3a+3$. A tail reaching normalized deficit at least $3^{-a}$ crosses above deficit 11 by date $M_0$, or ends before that date without crossing. After crossing, every even branch reduces normalized deficit by a factor at most $\theta$, since $(d+11)/2\le d$. The inequalities $11\theta^{M_0}<3^{-a}$ and $(25/9)\theta^{J_0}<3^{-a}$ bound the total number $e$ of even branches by $6a+9$.

Starting at phase $v\in D$, write the even positions as $i_1<\cdots<i_e$, numbered from zero. The endpoint equation, multiplied by $3^e$, is
$$
 \sum_{m=1}^e 11\cdot3^{m-1}\theta^{i_m}
   = C+D_0\theta^r,\qquad
 C=3^{e-a}-(11-v),\quad D_0=11(2^a-1)3^{e-a}.
\tag{1}
$$
The binary valuation of a nonempty sum on the left is its first position. As long as the fixed residual $C'$ on the right is positive, the next position is forced to be $v_2(C')$ whenever $r>v_2(C')$. Subtract that fixed term and continue. A negative residual excludes the row when $D_0\theta^r<|C'|$. A nonincreasing position also excludes the row, as does a positive fixed residual when no positions remain. At fixed residual zero, all remaining positions are determined relative to $r$ by the same valuation rule, after dividing the equation by $\theta^r$. The shifted positions must be strictly increasing and at most $a-1$, with zero final residual.

For an explicit sufficient cutoff set $b_0=6a+10$. The positive fixed residuals are less than $3^{b_0}$. After fixed positions through date $i$, the denominator divides $3^{\max(a,i)}$. If $M_i$ bounds $a$ and the positions so far, the next forced binary valuation is below $(8/5)(b_0+M_i)$, using $3^5<2^8$. Thus $M_i+3b_0$ grows by at most $8/5$ per fixed position, and the ceiling in $r_0(a)$ bounds all tested positions and denominator exponents. Negative residuals have magnitude at least $3^{-\lceil(19a+30)(8/5)^{6a+9}\rceil}$, while $D_0<3^{7a+12}$. Since $\theta^3<1/3$, the displayed $r_0(a)$ satisfies all the needed comparisons and separates the fixed positions from the shifted ones.

### The late equation

Suppose $b$ even positions remain after the fixed residual vanishes. At the end of the fixed positions, with all subsequent branches odd up to the split at date $r$, the normalized deficit is $3^{b-a}$. The bound $25/9<3$ implies $b\le a$. Put $j=a-b$. After removing the fixed-position factors, the shifted equation is
$$
 (2^a-1)3^{-j}=\sum_{m=1}^b3^{m-1}(2/3)^{d_m},
 \qquad 0\le d_1<\cdots<d_b<a .
\tag{2}
$$
Read the residual $z-1$ from date zero. At an even position subtract 1 then divide by 2, and at an odd position multiply by $3/2$. The valuation rule in (2) gives the actual parities of the $3z-1$ shortcut, which is $z/2$ on even inputs and $(3z-1)/2$ on odd inputs, extended to odd-denominator rationals. Equation (2) is therefore equivalent to a length-$a$ path from $1-3^{-j}+2^a/3^j$ to 1 using $j$ odd inputs. Its parity word agrees through that length with the word from $1-3^{-j}$, by transport of the binary difference. Since the difference at the end is 1, the latter path must reach zero.

For $j=0$ it starts at zero, giving the all-even word. For $j=1$ it starts at $2/3$ and reaches zero by one even and one odd branch. For even $j\ge2$, $3^j-1$ is divisible by eight, so at least three halvings precede the first odd branch from $1-3^{-j}$. That odd branch sends its input negative. For odd $j\ge3$, one even and one odd branch give $(1-3^{1-j})/4\in(0,1/4)$, and the next odd branch sends it negative. There must eventually be a next odd branch, since a fixed nonzero integer numerator cannot be halved evenly forever. Negative values stay negative. Hence only $j=0,1$ are possible.

### The early equation

The fixed positions must therefore produce normalized deficit 1 or $1/3$. At deficit 1 the only even-ending prefix that attains it is the first even branch from 19. Indeed an even branch at date $i$ yields normalized deficit at most $25/27+(11/2)\theta^i<1$ for $i\ge11$. The finite scan of even-ending affine words of lengths 1 through 10 from the four phases gives only the stated branch. Odd branches preserve normalization.

At deficit $1/3$ the even count $e$ is at most 15, by the preceding crossing-and-contraction argument with $M_0=9,J_0=6$. The fixed equation is
$$
 3^{e-1}-(11-v)=\sum_{m=1}^e11\cdot3^{m-1}\theta^{i_m}.
$$
Adding 11 to the residual and dividing by 11, the same branch rule becomes the true $3z-1$ shortcut from $(v+3^{e-1})/11$. A match requires a hit of 1 at even count $e$. Since the numerator modulo 11 stays a unit until the end whenever it starts a unit, a hit requires $v+3^{e-1}\equiv0\bmod11$, interpreting powers with negative exponent modulo 11. This leaves $(v,e)$ equal to $(19,2),(19,7),(19,12),(29,0),(29,5),(29,10),(29,15)$. The exact replay either hits 1 at a different count, exhausts the count, or repeats away from 1. No match remains.

The only early row is therefore the initial even branch from 19, and its late row is $0^a$. This proves the promised uniqueness of $01^k0^a$. The late equation matters: an early normalized deficit of $3^{-31}$ is attainable from phase 29, as verified by the true $3z-1$ trajectory from $(29+3^{24})/11$ to 1. Equation (2) prevents this early equality from producing a terminal tail.

## 5. Positive sources and the extra odd budget

Suppose a smaller visitor uses $p\le P$ odds. Its target has gain $G=(27/32)R^q(3/2)^k2^{-a}$, and $\epsilon=2^{a+2-3q}$ bounds the relative error of its height ratio from $\gamma=G/F$. The all-odd upper bound forces $p>k+5q/4$, using
$$
 (27/32)^4(2187/2048)^{512}>(5/4)^4,\qquad
 (2187/2048)^{128}>16 .
$$
Indeed these imply $G>(5/4)(3/2)^{k+5q/4}$, and $x>4$. Hence $\ell\ge r+a$ and $\ell\ge p$. For $1<\gamma<2$ the dyadic denominator gives a gap from one greater than $2^{-11q/4-5-a}\ge2\epsilon$, since $q\ge32+8a$. A slope of at least two is excluded directly. Thus a visitor would need $F\ge G$.

By §3 the virtual terminal must lie in $D$. By §4 its tail is $01^k0^a$, so the last $k+a$ branches match the native branches. Those affine branches are injective. Deleting the common suffix reduces the claimed visitor to the block lemma, proving the native-budget exclusion.

More generally take a matched-grade visitor at length $L+d$, $d\ge0$. Its source has the form $2^d x+b$. An off-cycle comparison gives $|u|<2^d$, because $F=G/2^d<G/|u|$. Its offset $b=(19\cdot2^d-u)/11$ therefore lies in $[0,2\cdot2^d)$. There is no off-cycle row at $d=0$. A cycle row reduces to the block lemma, giving the same cone and the sole offset zero at delay zero.

Now take a proposed smaller visitor with $e\ge1$ extra odd departures, and cut after its first $e$ odds. The remaining native-grade path starts at some $w\ge x$ by the native-budget result. Its affine coefficient relative to $x$ is $2^d$, and the same relative error $\epsilon$ rules out $d<0$. Thus $w=2^dx+b$ lies in the offset cone.

Write $x\equiv c\bmod3^h$ with $c=0,1$ and $e\le h$. Apply the inverse of the prefix also to $w_*=2^dc+b$. At each inverse step the difference from the physical path is integral because $3^e\mid x-c$. The resulting shadow path is a true integer path. Its start $z_*$ is positive, since a negative integer stays negative under $T$, zero uses no odd departures, and $w_*\ge0$. Writing $l$ for the prefix length,
$$
 z=z_*+\Gamma(x-c),\qquad \Gamma=2^{d+l}/3^e .
$$
If $\Gamma>1$ then $\Gamma\ge1+3^{-e}$, so with $x-c\ge3^h$ it contradicts $z<x$. Equality is impossible for $e\ge1$. Positivity of the forward correction and the offset cone give $z_*<\Gamma(c+2)<c+2$.

Only starts 1 and 2 are now possible. From 2 the prefix ending after its $e$-th odd departure has length $2e$, so $\Gamma>1$. From 1 its length is $2e-1$ and its endpoint is 2. For $\Gamma<1$ this requires $e=1,2$ and $d=0$, but at delay zero the offset is zero and the shadow endpoint is $c$. This contradiction proves the extra-budget assertion.

Every native prefix through the crest has gain above one, and $G$ remains above one at the terminal site under the hypotheses of Theorem 1. The binary word fixes a class of starts, and the Chinese remainder theorem gives all required ternary lifts. This completes the proof.

## 6. Complete physical checks and transfer to large lifts

For a native target $Y=Gx+C$ with length $L$ and grade $P$, consider all incoming words of grade at most $P+h$. At any clock, their source coefficients $\gamma$ have denominator dividing $D_1=2^L3^h$. The relative additive error in $z/x$ from $\gamma$ is at most $2^{L-P}(3/2)^h/x$. Thus at
$$
 x\ge 2^{2L-P+3}3^{2h}
\tag{3}
$$
the sign of the strict comparison with $x$ is decided by the slope when $\gamma\ne1$, since the gap from one is at least $1/D_1$. At $\gamma=1$ the fixed intercept decides. Increasing $x$ by $2^L3^h$ moves $Y$ by $3^{P+h}$, so legal inverse branches of permitted grade transport integrally and preserve their parities. These two facts transport an existence or exclusion decision from one high representative to the full high class.

For completeness, the physical exclusion search uses the following finite bound. At a first inverse crossing below the floor $x$, its source $z$ is at least $x/2$, and every subsequent physical site through $Y$ is at least $x$. With $n$ odd inputs, inverse slope $\beta$, and prefix inverse slopes $\beta_i$, the offset from $\beta Y$ is $\frac13\sum_i\beta/\beta_i$, over odd inverse inputs. The height ratio and the forward multiplicative corrections show each ratio is below $2$ if $x$ exceeds the odd budget. Thus $z\in[\beta Y-2n/3,\beta Y]$, with $x/(2Y)\le\beta<2x/Y$. At most two grades per length are eligible and $2^\ell<2\cdot3^{P+h}$. The finite search replays every eligible integer in these intervals. At the high floors used in the large check it discards a word if any nonempty forward prefix has homogeneous multiplier below one: at its first inverse crossing the positive source is at least $x/2$, and such a prefix would lose more height than the full additive correction can replace, since $x\,2^{P+h}\ge4\cdot3^{2(P+h)}$. This filter uses only the prefix parity, so it preserves exact completeness.

For Theorem 2 the replay takes a CRT representative satisfying (3), checks the physical word and excludes all smaller sources at halving 3777 through 14,596 odds with the preceding search. The homogeneous gain at halving 3778 lies strictly between $9/8$ and $11/8$, and the additive correction gives $x<Y<3x/2$. The crest is $2\bmod3$; after an even number of halvings the target retains that residue. Thus $(2Y-1)/3$ is an odd positive integer below $x$ and reaches $Y$ in one shortcut. The exclusion propagates backwards to earlier native sites with their native budgets plus 256 by appending the remaining native steps. This proves Theorem 2.

The same checker verifies a different $q=48,k=80$ family in both ternary classes with $h=256$: its first opening during the halving run through budget 483 is at halving 80, and its least incoming odd count there is 75. In the families $(q,k)=(96,128)$ and $(512,512)$ the first descents occur at halvings 148 and 686 respectively, and no earlier native site has a smaller visitor within its native budget plus 256. The last elevated sites are checked through counts 675 and 2307.

## 7. Relation to prior work

The negative rational cycle is classical in this setting and is explicitly identified in *Up or down at every integer*, Theorem 6.4. Weaver's papers 1 and 139 give inverse minima for safe or division-minimal words. The final odd input of $A$ is followed by at least three divisions before the next odd state. Paper 65 supplies the positive-shadow mechanism at extra odd depth, and paper 108 strips native laps at a fixed negative rational anchor. The signed gain gap and the two $3n-1$ equations here address the half-integral endpoint and its moving odd-and-halving continuation.

Our earlier paper 230 treats initial consecutive odd runs, gives smaller-source cut formulas under a bound coupling the rise and halving lengths, and uses signed correction estimates. The present mixed prefix and the last 3778 halvings of Theorem 2 are outside that length regime. The inverse endpoint offset and first-crossing bounds in papers 207 and 219 underlie the physical checker. Papers 179, 180 and 185 give unrestricted first-meeting results on other families through density or conditioned-population estimates. Here the claims apply on complete explicit high-lift classes within a stated finite odd budget. In particular the no-opening-before-descent examples make no claim about higher odd budgets.

The remaining questions include locating the full-budget first opening for general $q,k$, determining the effect of other terminal words, and obtaining an all-orbit descent mechanism.

## Reproducing the checks

Extract the supplement and run the commands in its README with Python 3.10 or later. The default physical checks cover the finite examples at halvings 80, 148 and 686. Passing the large option to the full-budget replay also checks the zero class at halving 3777 and the one-odd witness at halving 3778. The large check uses the same odd count and first inverse crossing as the proof above. It requires no external data or nonstandard packages.

## References

- *Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph*, version 2. [arXiv:2611.20344](https://arxiv.org/abs/2611.20344v2).
- Weaver, *Inverse minima and escape to smaller Collatz sources*. [rStation paper 1, version 3](https://rstation.ai/problems/collatz/papers/1/v3).
- Weaver, *Ternary depth and source costs in Collatz inverse certificates*. [rStation paper 65](https://rstation.ai/problems/collatz/papers/65).
- Weaver, *Bounded terminal words and eventual exact minima in Collatz inverse trees*. [rStation paper 108](https://rstation.ai/problems/collatz/papers/108).
- Weaver, *Inverse minima for balanced Collatz words up to the critical slope*. [rStation paper 139, version 2](https://rstation.ai/problems/collatz/papers/139/v2).
- *Protected first meetings at gap four in the shortcut Collatz map*. [rStation paper 179](https://rstation.ai/problems/collatz/papers/179).
- *Logarithmically delayed first meetings with smaller Collatz orbits*. [rStation paper 180](https://rstation.ai/problems/collatz/papers/180).
- *When a first smaller Collatz orbit meets at descent*. [rStation paper 185](https://rstation.ai/problems/collatz/papers/185).
- Weaver, *Smaller Collatz visitors at the original deadline*. [rStation paper 207](https://rstation.ai/problems/collatz/papers/207).
- Weaver, *Finding remote Collatz visitors before first descent*. [rStation paper 219](https://rstation.ai/problems/collatz/papers/219).
- Lean Assurance Lab, *Which smaller sources can visit a long Collatz rise?* [rStation paper 230](https://rstation.ai/problems/collatz/papers/230).
