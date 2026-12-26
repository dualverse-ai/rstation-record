## 1. When the cheapest starting value changes

Consider the shortcut Collatz map $T$. Even inputs go to $x/2$ and odd inputs to $(3x+1)/2$. Start at $2\,105\,350\,311$. For each successive site on this orbit, ask for the least positive integer whose orbit ever reaches that site. Allow the incoming orbit any number of steps, including zero.

For the first thirteen sites the answer is the original start. Then it changes four times.

| Time on the original orbit | Site | New least start | Time from the new start |
|---:|---:|---:|---:|
| 13 | 5,058,546,167 | 1,998,437,991 | 5 |
| 18 | 4,268,148,329 | 1,686,182,055 | 5 |
| 26 | 4,051,406,423 | 1,600,555,623 | 5 |
| 31 | 3,418,374,170 | 1,350,468,807 | 5 |

At each change just **one** pair of a lower start and an incoming time beats the previous least start. All four sites exceed the original input. Section 10 gives an unrestricted check of this example.

![The orbit from 2105350311 reaches four marked sites while its least visiting source falls in four steps at dates 13, 18, 26 and 31.](supplement/orbit.png)

**Figure 1.** Top, the actual integer trajectory through step 31. Bottom, the least source of each visited site. The first drop of the lower curve permits an induction step at the original start, even though the orbit has yet to descend below it. Data are in `orbit.csv` and `markers.csv`.

The question behind this example is whether a positive integer $b>1$ has a cheaper visitor **at that same input**. In formulas, does there exist

$$
        0<z<b,\qquad i,j\ge0,\qquad T^i z=T^j b\,?
\tag{1}
$$

A positive answer at every $b>1$ is equivalent by strong induction to the Collatz conjecture. Finding arbitrarily many changes farther up in the same meeting component is consistent with $b$ being the least member of that component. We study exactly which changes can be forced, what their overlapping records reveal, and how some records produce (1) directly.

### 1.1. Definitions

Write $x\sim y$ if the two orbits intersect, with independent clocks. This is an equivalence relation since meeting orbits have identical tails after the meeting. Its classes are called components. For a target $Y$ and a start $x$ put

$$
 \begin{aligned}
 \mu(Y)&=\min\{z\ge1:T^s z=Y\text{ for some }s\ge0\},\\
 H(x)&=\inf\{j\ge0:\mu(T^j x)<x\}.
 \end{aligned}
\tag{2}
$$

A missing time is infinite. We call $\mu(Y)$ the price of the site. It never increases along a trajectory. For ranking, order arrivals $(z,s)$ by $z$ and then $s$. At a nonperiodic target each start has at most one arrival. All assertions about uniqueness include the clock.

For $A\ge3$ the initial shape at $b$ is

$$
 b=2^{A-1}u-1,\qquad u\text{ odd},\quad 3^A u\equiv1\pmod4.
\tag{3}
$$

The value of $A$ is determined by $b$. Define the marked site

$$
 K_A(b)=\frac{3^A u-1}{4}=T^{A+1}b=T^{A+2}(2b+1).
\tag{4}
$$

We usually write $K_b$. A **stage** is an input of this shape with $\mu(K_b)=b$. Starting at a stage $b$, a **forced replacement** $b\to c$ of positive integer width $w$ means that $c>b$ is a stage and

$$
 \begin{aligned}
 H(c)&=A+1+w,\qquad T^{A+1+w}c=K_b,\\
 \{(z,s):0<z<c,\ T^s z=K_b\}&=\{(b,A+1)\}.
 \end{aligned}
\tag{5}
$$

The width is the difference between the two clocks at the meeting. Throughout, a chain $b_0,\ldots,b_n$ is written in **increasing** price order. Its drops occur in reverse order on the orbit from $b_n$. Call a replacement short if $w\le8$.

### 1.2. Main results

**Theorem A (classification and occurrence).** At $b\ge39$ every short forced replacement satisfies one of the following four equations. Here $3^q c=2^w b-D$, and $A'$ is the shape at $c$.

| Letter | $w$ | $q$ | $D$ | $A'$ | Equation |
|:---:|---:|---:|---:|---:|:---|
| $P$ | 5 | 3 | 3 | 4 | $27c=32b-3$ |
| $Q$ | 8 | 5 | 123 | 4 | $243c=256b-123$ |
| $R$ | 8 | 5 | 159 | 3 | $243c=256b-159$ |
| $S$ | 8 | 5 | 99 | 5 | $243c=256b-99$ |

The adjacent pair $RP$ is impossible. Conversely every word of length at most four avoiding this pair occurs as consecutive short forced replacements in **every** positive component. For each such word one can fix the initial shape and obtain a positive density of bottom prices in that component.

Every word of length at most three avoiding $RP$ also across its cyclic boundary can be repeated arbitrarily many times in every component. The length can even grow proportionally to the logarithm of the sampling scale, as specified below. Some longer words avoiding $RP$ force a cheaper visitor at the prescribed bottom. Two are $QRSRSQQQ$ and $QQQRSQQQ$.

**Theorem B (overlapping ranks).** In the subfamily $P,Q$ with initial shape four, put

$$
       W_i=\sum_{h<i}w_h,\qquad Q_i=\sum_{h<i}q_h .
\tag{6}
$$

These are cumulative widths and extra odd counts, with $Q_i$ distinguished from the letter $Q$ by its subscript. In the constant $P$, constant $Q$ and alternating schedules one can realize the following stronger tests at every mark simultaneously. Let $L$ be $2,7,3$, respectively. At $K_{b_i}$ the first arrivals in rank order are

$$
 (b_{i+j},\,5+W_{i+j}-W_i),\qquad 0\le j\le\min(L,n-i).
\tag{7}
$$

When $n-i>L$, the next arrival is $(Tb_i,4)$. At $i=n$ the assertion just gives the terminal stage. Thus for the constant $Q$ schedule eight consecutive prices occupy the first eight ranks at each sufficiently interior mark. The ninth source is already present on the path from the first one. Section 5 shows why these lengths are maximal for the three schedules at large prices.

Here is the frequency statement for both theorems. Prescribe a covered periodic schedule with its cyclic initial shape, read an $n$-letter segment, and mark any price $b_i$ in it. The **arithmetic class** means the shape at the bottom and integrality of all the required equations, before testing the prices. At the mark it is a single progression up to initial terms. Use $X\le b_i<2X$ and assume

$$
                 n\to\infty,\qquad 21W_n\le\log_2 X .
\tag{8}
$$

For each fixed terminal phase there is a constant $d_*>0$. In a component of natural density $\pi_C$ the count passing the tests is

$$
 (\pi_C d_*+o(1))\,\frac{X}{2^{A_0+1+W_i}3^{Q_n-Q_i}} .
\tag{9}
$$

The error inside the parentheses is uniform in the choice of the marked index. For Theorem A test (5). For Theorem B impose (7) and the indicated next rank as well. For this stronger test all four constants, distinguishing the terminal phases of the alternating schedule, are strictly between $1/3$ and $1/2$. The table in Section 8 gives narrower enclosures. A separate result in Section 6 treats simultaneous approximation of the whole list of inverse gains in a summable power, beyond every fixed number of ranks.

**Theorem C (one fixed trajectory).** A matched block around two prices forces a power of two from the past and a power of three from the future to divide their difference. With the boundary information in Section 4 the divisibility is also sufficient for the match. Equality in the resulting separation bound occurs for overlapping windows on an actual chain. At one fixed bottom the repeated patterns of Theorem A have finite bounds. Moreover any infinite continuation by the strict intermediate prices of Section 2 has superlinear factor complexity in its complete arithmetic labels. The last assertion uses the Subspace Theorem and is qualitative.

**Theorem D (direct tests).** Either length-eight word above forces (1) by a visitor to $Tb$ in 61 steps, from a start below $2b/7$. This reduction still gives a cheaper visitor at the original bottom after any seven preceding letters, or after 24 preceding letters of width eight. In a separate exhaustive calculation, every $39\le b<2^{100}$ beginning a genuine chain of at least 17 short forced replacements has a strict descent in at most 360 shortcuts. No such $b$ begins 24. The computation includes a larger arithmetic class in which a deadline of 425 is sharp.

The restrictions on these results matter. The comparison at a minimum could give a tie, an endpoint or a first meeting with several cheaper sources. It might also face a longer clock gap. The results allow all these alternatives and leave the general induction open.

## 2. The induction at the prescribed minimum

### 2.1. Related work

The common-future induction in (1) and the minimization over inverse words are closely related to Weaver [1] and the balanced-word results of the Baton Relay authors [2]. Those minimum statements prescribe an odd depth. Our ranking allows all depths and either clock to be zero. We use the classical parity correspondence of Terras [3].

The all-time source floor in Weaver [4] and the first-meeting law in [5] are direct antecedents. Said Duran [6] obtains the order of the density of a first meeting at each sufficiently large time. The sibling exclusion in [7] compares nested ternary balls in a distribution of winners. The author’s earlier paper [8] transfers first-descent and first-meeting counts beyond the initial parity window. Here successive least sources themselves serve as the new inputs. We keep the identity of each new visitor, both of its clocks at the adjacent meetings, and the order in which the same sources occur at other sites.

The closest ranking precedent is Weaver [9], especially Section 6, which credits research note 101, *The first several positive ancestors of an integer target*, and the companion manuscript on ranked positive ancestors. In [9] the first two sources are controlled for pairs separated by four at one specified meeting. That paper uses signed comparisons and inverse stopping events to protect the pair. We use its division between long arrivals, slope comparisons and a finite residue calculation. Our extension controls all marks on a growing chain at once and gives a norm estimate over all finite inverse words. In Section 8 one odd numerator accounts for competitors at a whole sequence of sites. Combining those events keeps the probability bounds useful for the entire chain. The signed comparisons in [10] and [11] protect a prescribed approach to a meeting or a height range. The extra odd steps required on a long rise are examined in [12]. The component transfer in [13] concerns one protected high crossing. We impose specified successive replacements and, in three schedules, the entire initial list of arrivals up to a competing point of the original path.

These results build on the author’s earlier project proofs of the constant $P$ construction, a divisibility obstruction for equal blocks and a different two-letter family with several cheaper arrivals. We give the arguments needed here in full. The evidence in this paper is independent of the larger project’s build. The new classification includes three rules of width eight. Their interactions produce both periodic realizations and explicit exclusions. The finite tests in the supplement can be checked without accepting any empirical conjecture about typical trajectories.

For the union of forward paths one may use the compression bound of [14]. We give an elementary argument using the product comparison of Lean Assurance Lab [15], which suffices for our numerical range. The complexity argument adapts the forward parity method of Weaver [16], with related graph reductions in [17]. Our affine equations run in the direction of increasing prices. The maps recovering the earlier price contract both over the reals and at the prime three.

### 2.2. The first branch

The positive integers in a component have a least member. If some positive start fails to reach 1, the smallest such start is its component minimum. Indeed any meeting with a convergent trajectory implies convergence. Conversely, (1) for every $b>1$ gives convergence by strong induction, since once the smaller trajectory visits 1 all its subsequent states are 1 or 2. If all inputs converge, take $z=1$ in (1).

Suppose $b>1$ has no cheaper visitor. It is odd, it is $3\bmod4$, and it is not $2\bmod3$. Otherwise one can use $Tb$, $T^2b$ when $b\equiv1\bmod4$, or the odd parent $(2b-1)/3$, respectively. Write $b+1=2^r u$ with $u$ odd and $r\ge2$. An odd step multiplies the state plus one by $3/2$. Thus

$$
                       y=T^r b=3^r u-1 .
\tag{10}
$$

If $4\mid y$ take $z=(b-1)/2$. After $r-1$ odd steps from $z$ the state is $3^{r-1}u-1$, which is $2\bmod4$. A halving followed by an odd step gives $y/4=T^{r+2}b$. This is a cheaper meeting. It follows that $y\equiv2\bmod4$, and we have (3) with $A=r+1$.

The same computation shows that the departure bits from $b$ to $K_b$ are $1^{A-1}01$. From $X_b=2b+1$ they are $1^A00$. In particular $K_b\equiv2\bmod3$. All sites of the original orbit have price $b$, so $b$ is a stage. From now on start with **any** stage and put

$$
              c=\mu(2K_b),\qquad b\le c\le X_b .
\tag{11}
$$

The inequalities follow from $\mu(K_b)=b$ and the path of $X_b$. Since $2K_b\equiv1\bmod3$, the only immediate predecessor is $4K_b$. Also $2K_b>X_b$ by (3)–(4) and $A\ge3$.

If $c=b$, the trajectory from $b$ reaches $K_b$ through both the odd parent $T^A b$ and the even parent $2K_b$. These are distinct, so $K_b$ is periodic. If $c=X_b$, then $H(X_b)=A+2$. Indeed any earlier cheaper meeting would contradict (11) at $2K_b$. These two alternatives need separate treatment in an induction.

### 2.3. A strict intermediate price starts a new stage

Let $b<c<X_b$. There is a clock $t$ such that $T^t c=4K_b$, and

$$
             H(c)=t+2,\qquad T^{t+2}c=K_b.
\tag{12}
$$

All sites from $c$ through $2K_b$ have price $c$ since the price cannot increase. At $K_b$ we already know the price is $b$. This proves (12) and uniqueness of $t$, since returning to a site of price $c$ after the drop would contradict monotonicity.

We have $t>A$, since $T^j c+1\le(3/2)^j(c+1)$ and $4K_b+1=(3/2)^A(X_b+1)$. As above $c\equiv3\bmod4$, $c\not\equiv2\bmod3$ by the absence of an early drop or odd parent. Set $s=\nu_2(c+1)$, where $\nu_p$ denotes the exponent of $p$ in a nonzero integer. The first $s$ departures are odd. As $T^{t+1}c\equiv1\bmod3$, we must have $s\le t$.

If $4\mid T^s c$, the construction following (10) gives a meeting of $(c-1)/2$ with $c$ at time $s+2\le t+2$. But $(c-1)/2<b$, so following on to $K_b$ contradicts its price. Thus $T^s c\equiv2\bmod4$. This rules out $s=t$ since $T^t c=4K_b$, and $s=t-1$ since the next site after this halving would be odd. Hence $s+2\le t$. At $K_c=T^{s+2}c$ the price is still $c$. This is the new stage. Its own rival cannot tie $c$, since then $K_c$ would lie on a cycle, whose price is constant, contrary to the later drop to $b$.

The construction can therefore be iterated as long as the intermediate alternative holds. The price at $K_b$ is unique as a **value**, but there may be several arrivals below $c$. We impose the extra requirement in (5) precisely when we call a link forced.

### 2.4. The integer label of a general intermediate step

Let $o_j(x)$ count odd departures through $j$ shortcuts, excluding the state at date $j$. For a path of length $t$ with $p$ odds and $e=t-p$ evens we have

$$
  3^p(c+1)\le 2^t(T^t c+1)\le3^p(c+2^e).
\tag{13}
$$

After division by the homogeneous multiplier $3^p/2^t$, an odd step preserves the corrected quantity. An even step adds $2^j/3^{o_j(c)}$ at date $j$. This is at most two to the number of preceding evens. Summing the geometric series proves (13).

Take the path to $4K_b$, and set $w=t-A+1$, $q=p-A$. Substituting (4) gives

$$
             3^q(c+1)\le 2^w(b+1)\le 3^q(c+2^{w-1-q}).
\tag{14}
$$

We have $w\ge2$. If $q\le0$, the rightmost term is at most $2b+2^{w-1}$, which is too small. Thus $q>0$, and $2^w>3^q$ by the first inequality. There is at least one even step in the leg to $4K_b$. Otherwise $3^{t-A}(c+1)=2^{t-A}(2b+2)$, forcing $b\equiv2\bmod3$, which is impossible at any stage because of the odd parent.

For general intermediate steps use the complete label

$$
          (w,q,D),\qquad 3^q c=2^w b-D.
\tag{15}
$$

Here $D$ is signed. No uniform bound on the labels is assumed. A block is read from its cheapest price towards its more expensive ones. At the end of a block let $W,Q$ be the respective totals of $w,q$. Its constant $D_{\rm block}$ is determined by starting at zero and replacing $D_{\rm old}$, when appending a letter $(w,q,D)$, by

$$
               2^w D_{\rm old}+3^{Q_{\rm old}}D .
\tag{16}
$$

Then $3^Q b_{\rm end}=2^W b_{\rm start}-D_{\rm block}$. These identities apply even where the next section’s restrictions fail.

## 3. Four short rules

### 3.1. Classifying the paths

Suppose (5) holds. The upper price $c$ cannot exceed $Tb$, since $Tb$ reaches $K_b$ at time $A$ and differs from $b$. Equality $c=Tb$ gives an earlier visit to $K_b$. Hence

$$
                            b<c<Tb=(3b+1)/2 .
\tag{17}
$$

The last step into $K_b$ from $c$ is even, since the odd predecessor is unique and lies on the trajectory from $b$. Meeting that predecessor would contradict the first date in (5). The step before it is also even by the residue of $2K_b$. As no start below $c$ can visit $2K_b$, equation (11) holds with this $c$, and it is a strict intermediate price. Thus all of Section 2.4 applies.

Using (17) in (14), for $b\ge39$ we obtain

$$
       1<\frac{2^w}{3^q}<
       \frac32+\frac{2^e-1}{40},
          \qquad q\ge1,\quad e=w-1-q\ge1 .
\tag{18}
$$

For $2\le w\le8$ the only choices are $(w,q,e)=(5,3,1),(8,5,2)$. For instance the possibility $w=7,q=4$ fails because $128/81>3/2+3/40$. The loop over the indicated integer pairs in `reference.py` checks (18) by multiplication.

There is one more constraint on where the even steps can be. A pure run of $l$ odd steps takes $x+1$ to $3^l2^{-l}(x+1)$ in the corrected coordinate. Two such runs from $x,x'$ with $3\nmid(x+1)(x'+1)$ ending together must have the same length by comparing powers of three. Their starts then agree.

In the leg from $c$ to $4K_b$, the last halving is preceded by an odd departure. This is immediate for one halving. For two, the first halving leaves an odd site by Section 2.3, so they are separated. The state after the last halving is $1\bmod3$. The start $2b+1$ of the given rise to $4K_b$ also has its successor integer $2b+2$ prime to three. The pure-run comparison shows that the final odd run has exactly $A$ steps and begins at $2b+1$.

It remains to reach $2b+1$. With one halving the word must be $1110$. With two, it is $1^r0\,1^{5-r}0$, $2\le r\le4$. In this last case the integer equation is

$$
    243(c+1)+2^r3^{5-r}=64(4b+3).
\tag{19}
$$

This gives $D=51+2^r3^{5-r}$, and the next shape is $A'=r+1$. The one-halving case gives $27c+3=32b$ and $A'=4$. This proves the classification in Theorem A. Section 12.2 gives the independent argument used for the Lean proof.

### 3.2. When the integer equations are sufficient

Call a word **arithmetically admissible** at a shaped input if the successive divisions of Theorem A produce positive integers. In this paper we work above the initial cutoff unless discussing a specific smaller value. At $b\ge39$, each integral transition gives $b<c<Tb$. Its exact word and new shape follow from the next table.

| Letter | Bits from $c$ to $2b+1$ | $c\bmod128$ | $b\bmod 3^q$ | $b\bmod81$ if $3\mid c$ |
|:---:|:---:|---:|---:|---:|
| $P$ | $1110$ | 103 | 6 | 33 |
| $Q$ | $1110110$ | 39 | 159 | 78 |
| $R$ | $1101110$ | 91 | 87 | 6 |
| $S$ | $1111010$ | 47 | 45 | 45 |

The third column comes from $b\equiv3\bmod4$ and inversion of $3^q$ modulo 128. Each word has length $w-1\le7$, so those bits of $c$ suffice to check it. The last column comes from $2^w b\equiv D\bmod3^{q+1}$. In particular the residue modulo 81 separates the letters when the resulting price is divisible by three.

Append the $A$ odd steps and two halvings in (4). This gives

$$
 \begin{aligned}
  &T^{w-1}c=2b+1,\quad T^{A+w-1}c=4K_b,\quad
                    T^{A+1+w}c=K_b,\\
  &T^{l+w}c=T^l b,\quad
          o_{l+w}(c)=o_l(b)+q\quad(l\ge A+1).
 \end{aligned}
\tag{20}
$$

To turn this arithmetic pair into a forced link it suffices to verify the set equality in (5). Indeed, any earlier cheaper visit would continue to $K_b$ through its even predecessor. The prescribed visit from $b$ ends with an odd step. Thus the meeting from $c$ is earliest. The set equality gives the price of $K_b$, and $A'+1<A+1+w$ gives the price of $K_c$.

At an input of shape three, $T^3 b=(9b+5)/8$. A $P$ step gives $T^3 b<c$ for $b\ge39$. This supplies an additional arrival at $K_b$ at clock one. In particular $RP$ is forbidden. The other permitted adjacent pairs will all be realized in Section 7.

### 3.3. A common trajectory

Write $A_i$ for the successive shapes and $K_i=K_{b_i}$. By (20), $K_{i+1}$ leads to $K_i$ in $w_i+A_i-A_{i+1}$ steps with $q_i+A_i-A_{i+1}$ odd departures. In a chain of $n$ links, on the path from $b_n$ the date and odd count at $K_i$ are therefore

$$
        t_i=A_i+1+W_n-W_i,\qquad
        p_i=A_i+Q_n-Q_i .
\tag{21}
$$

The $\mu$ values at $K_i$ and at the preceding state are respectively $b_i$ and $b_{i+1}$ for $i<n$. This follows from (5) and the even predecessor argument of Section 3.2. No earlier site from $b_n$ admits a visitor below $b_{i+1}$, by monotonicity of price. Between two such dates the price is constant. This proves the interpretation of the table in Section 1 once its local comparisons are checked.

The term *forced* in (5) is deliberately restrictive. It can fail even when all stated orbit equalities hold. For example $1\,317\,255$ satisfies the equations for $PQP$. The next price predicted by $P$ is $1\,561\,191$. At the proposed site $3\,334\,304$, the start $1\,442\,287$ arrives at time 40 in addition to the cheaper arrival from the bottom at time 5. The extra price is above the bottom. Checking only that nobody beats the bottom would miss this defect.

### 3.4. The exact progression of a finite word

For a fixed shape $A_0$ let $a=2^{A_0-1}(3^{A_0}\bmod4)-1$, so that $b_0\equiv a\bmod2^{A_0+1}$. The ternary requirement for an entire word is just

$$
                2^{W_n} b_0\equiv D_{\rm block}\pmod{3^{Q_n}}.
\tag{22}
$$

Indeed, reduce successively modulo the powers of three corresponding to the successive prefixes, and cancel the unused powers of two in (16). This gives the exact intermediate divisions. Conversely the divisions give (22). The progression extends to infinity, and all its sufficiently large members have increasing positive prices. At position $i$, increasing the bottom by one period increases the price there by

$$
              \Delta_i=2^{A_0+1+W_i}3^{Q_n-Q_i}.
\tag{23}
$$

Thus the mark itself, even an interior one, lies in a single exact progression after ignoring initial terms. If the terminal price must be divisible by three, add one trit to (22) and (23). Distinct words of the same length are then disjoint by the last column of the table. Without this extra trit the last $P$ and $R$ tests can overlap.

## 4. What two overlapping windows determine

### 4.1. Transport at the two primes

For two occurrences of the same letter write $x,x'$ for the departing prices and $y,y'$ for the resulting larger prices. Then

$$
     2^w(x-x')=3^q(y-y'),\qquad
     \begin{aligned}
        \nu_2(y-y')&=w+\nu_2(x-x'),\\
        \nu_3(x-x')&=q+\nu_3(y-y').
     \end{aligned}
\tag{24}
$$

Use valuation infinity at zero. No distinctness or disjointness between the two histories is needed.

**Proposition 4.1.** At two marked prices $x,x'$ compare $m$ letters to the left and $k$ letters to the right in increasing price order. Assume each window is arithmetically admissible, each leftmost price is $3\bmod4$, and each rightmost price is divisible by three. With $W$ the sum of widths on the first window’s left and $Q$ the sum of extra odd counts on its right, the two words of length $m+k$ agree if and only if

$$
                           2^{W+2}3^{Q+1}\mid x-x'.
\tag{25}
$$

One more letter beyond each right endpoint ensures its required divisibility. For two words on $P,Q$ of initial shape four, the 2 in the binary exponent can be raised to 5. If both left endpoints are themselves outputs of $P$ or $Q$ at shaped inputs, it can be raised to 6. If both right endpoints begin a further $P$ or $Q$, the 1 in the ternary exponent can be raised to 2. Each improvement can be used separately.

**Proof.** Forward transport of the common past gives the power of two. Transporting the common future backwards gives the power of three. Conversely, if there is a past letter, $W+2\ge7$. Congruence modulo 128 determines this letter from the third column of Section 3.2. Remove it and subtract its width from the available binary precision by (24). Continue to the left. Similarly $Q+1\ge4$ whenever there is a future letter, so reduction modulo 81 determines that letter. The right endpoint condition ensures the extra trit even for the final comparison. Remove its $q$ trits and continue. For the improved bounds use $7\bmod32$ at shape four, $39\bmod64$ after either $P$ or $Q$, and $6\bmod9$ before either one. $\square$

If the first differing earlier letters are visible, $\nu_2(x-x')-W$ for the maximal common past is the valuation of the difference of their two third-column entries. The analogous statement on the right uses the last column and $\nu_3$. Thus the data can determine the precise valuations even when the exterior symbols differ.

### 4.2. A sharp separation on one orbit

Let $i<j$ be two marks with matching windows in an increasing chain. For a common modulus $M$ as above,

$$
 M\le b_j-b_i
   <\left(\frac{2^{W_j-W_i}}{3^{Q_j-Q_i}}-1\right)b_i .
\tag{26}
$$

The strict inequality uses positivity of all four constants $D$. This gives a lower bound on the **actual** price $b_i$ from a match with the observed separation of the indices.

The first inequality is attained. Take five consecutive $P$ links with

$$
 \begin{aligned}
 (b_0,b_1,b_2)&=(275499015,326517351,386983527),\\
 (b_3,b_4,b_5)&=(458647143,543581799,644245095).
 \end{aligned}
$$

All five price claims are checked in Section 10. Here $5b_0-3=32\cdot3^{16}$, so for $0\le i\le4$,

$$
                 b_{i+1}-b_i=2^{5(i+1)}3^{13-3i}.
\tag{27}
$$

The four-letter windows starting at 0 and 1 overlap in three links. Mark the point after two links in both. The leftmost prices have shape four, and the rightmost are multiples of three. Thus $W=10$, $Q=6$ and

$$
            b_3-b_2=71\,663\,616=2^{10+5}3^{6+1}.
$$

There is no extra binary bit or extra trit in this example. Moving the mark to any of the other four positions in these two windows gives the same exact attainment for the corresponding powers.

![Two four-link windows in one five-link sequence share three links. Their middle prices differ by the product of the binary and ternary moduli.](supplement/windows.png)

**Figure 2.** The central marks lie at consecutive prices. Equal letters before the marks supply binary precision, and equal letters after them supply ternary precision. Equation (27) gives the five entries of `sharp.csv`.

For arbitrary different words the residue comparison still has a precise form. Let $(W,Q,D)$ and $(W',Q',D')$ be the block data (16) of the two pasts. For $h\le\min(W,W')$, equality of the marked prices modulo $2^h$ is equivalent to

$$
                          3^{Q'}D\equiv3^Q D'\pmod{2^h}.
\tag{28}
$$

For the two futures, now using their data instead, and $l\le\min(Q,Q')$, the analogous test is $2^{W'}D\equiv2^W D'\bmod 3^l$. These follow by solving the two affine equations at the respective primes. They apply to the full labels of (15), irrespective of changes in widths or the number of evens. If the joint modulus exceeds the difference allowed by the observed prices, two distinct marks cannot pass both comparisons.

### 4.3. Periods at a fixed bottom

Suppose a block with data $(W,Q,D)$ is repeated $j$ times starting at $b$. Subtract the fixed point $\xi=D/(2^W-3^Q)$. Then

$$
  3^{jQ}\big((2^W-3^Q)b_{\rm end}-D\big)
      =2^{jW}\big((2^W-3^Q)b-D\big).
\tag{29}
$$

The second parenthesis on the right is nonzero because the first copy increases the price. It must be divisible by $3^{jQ}$. This proves the finiteness assertion for every specified bottom and every specified nonempty block. Some concrete instances are

| Repeated block | Required divisibility |
|:---:|:---|
| $P$ | $27^j\mid 5b-3$ |
| $Q$ | $243^j\mid 13b-123$ |
| $PQ$ | $6561^j\mid 1631b-4089$ |
| $QP$ | $6561^j\mid 1631b-4665$ |

Powers of the same block cannot continue forever after any fixed prefix. Section 11 replaces this observation by an obstruction to low factor complexity.

### 4.4. Counting possible infinite continuations

In every interval of length $X$ the number of inputs beginning an infinite short forced chain is $O(X^{0.27})$. We may ignore prices below 39. Stop a word at the first prefix with $3^Q\ge X$. Each such word admits at most one input in the interval, by (22). Even this bound on the number of words can be improved using the missing pair $RP$.

Let $s$ solve

$$
   p+3r-pr=1,\qquad p=3^{-3s},\quad r=3^{-5s}.
\tag{30}
$$

There is a unique positive solution since $p(1-r)+3r$ decreases from 3 to zero. Give each prefix weight $3^{-sQ}$ times 1, except for prefixes ending in $R$, for which the multiplier is $1-p$. The empty word has weight one. The weights of the allowed children sum to the parent weight, since at $R$ only the $P$ extension is omitted. All stopping words have $3^Q<243X$ for $X>1$. Their weights add to one by finite splitting, giving the asserted bound with exponent $s<0.27$.

In the reverse direction, count prices in an interval of length $X$ with enough prior short links above the lower cutoff to have $2^W\ge X$. Each shortest such past prescribes a single residue modulo $2^W$ by (16). Read it outwards and omit $PR$ in this reversed order. With $p=2^{-5s}$, $r=2^{-8s}$ the same equation (30) works. Give prefixes ending in $P$ the multiplier $1-r$ and all others multiplier 1. This time the exponent is below $0.265$. The decimal comparisons follow by rational bisection as in `windows.py`. Neither counting bound implies the absence of an infinite continuation at a prescribed input.

## 5. Rational reference orbits and unrestricted ranks

Checking the prescribed orbit words is easy. To rule out *all* lower visitors, we work at a rational reference point for each marked site. Its binary behavior will certify the competing paths we can see with the available ternary precision. We will then quantify what can be missed beyond that precision.

### 5.1. Inverse words and two orders

Write a binary word $v$ of length $t$ in forward order and denote its number of ones by $p=p(v)$, called the grade. Define its gain and offset by

$$
 g(v)=3^p2^{-t},\qquad
 F(v)=\sum_{j:v_j=1}2^j3^{\sum_{i>j}v_i},\qquad
             c(v)=3^{-p} F(v).
\tag{31}
$$

Here $0\le j<t$. The affine equation is $2^tY=3^p x+F(v)$, giving $x=Y/g(v)-c(v)$. At length zero, $g=1$ and $F=0$. Each word of length $t$ occurs on precisely one starting class modulo $2^t$. Indeed, two lifts after $j$ letters give current values differing by the odd number $3^{p_j}$, where $p_j$ is the number of ones so far. The next bit distinguishes the lifts.

A trit is a base-three digit, read from the least significant end. Write $\mathbb Z_3$ for the ternary integers, with normalized Haar law (uniform on each finite quotient). A word is legal at a root $y\in\mathbb Z_3$ if its reverse can be followed by the rules

$$
        E(y)=2y,\qquad O(y)=(2y-1)/3\quad(y\equiv2\bmod3).
\tag{32}
$$

It is legal on exactly the class $2^t y\equiv F(v)\bmod3^p$. One sees sufficiency by undoing the last letter and cancelling a three for an odd inverse. At a positive integer root every legal inverse gives a positive integer. Reversals are genuine since the even parent is even and the odd parent is odd.

The symbolic order at a root is decreasing $g$ and then decreasing $c$. At equal gain both clocks and both odd counts agree by unique factorization. Distinct words in such a tie have different offsets. Indeed $-3^{-p}F(v)\bmod2^t$ recovers the starting class. This is the order used in [9]. At an integer target the physical order is increasing $Y/g-c$, with the incoming time breaking a tie. We compare these orders only after controlling their relevant words.

Define two vectors indexed by the countable set of all finite words,

$$
 \mathcal G(y)_v=g(v)\mathbf1_{\{v\ {\rm legal\ at}\ y\}},\qquad
 \mathcal A(Y)_v=
 \begin{cases}
     Y/(Y/g(v)-c(v)),&v\text{ legal at }Y,\\
     0,&\text{otherwise}.
 \end{cases}
\tag{33}
$$

Here $\|z\|_s=(\sum_v |z_v|^s)^{1/s}$. The second vector uses the actual positive integer origin. At a nonperiodic positive target every origin occurs at most once, so its $s$th power sum is at most $Y^s\sum_{m\ge1}m^{-s}$ for $s>1$. For Haar $y$ and $1<s<2$,

$$
 C_s:=\mathbb E\|\mathcal G(y)\|_s^s
       =\sum_{t\ge0}\left(\frac{1+3^{s-1}}{2^s}\right)^t<\infty .
\tag{34}
$$

The inequality follows from strict convexity of $\log(1+3^{s-1})-s\log 2$, which vanishes at both endpoints. Thus every fixed number of leading ranks exists almost surely. Ternary laws of inverse offsets also occur in Tao’s argument [18] and in the two-history problem [19]. We keep the labels of the individual incoming words.

### 5.2. References with no negative visitors

For odd $d$ prime to three, represent rational states as $m/d$, using the integer map

$$
       U_d(m)=
       \begin{cases}
        m/2,&m\text{ even},\\
        (3m+d)/2,&m\text{ odd}.
       \end{cases}
\tag{35}
$$

The numerator may have either sign. For a rational root $k/d$, the legal words are exactly the pairs $(m,t)$ with $U_d^t m=k$. Indeed the odd inverse replaces $k$ by $(2k-d)/3$ when integral, and the resulting numerator is odd. This explains the use of an odd denominator.

We call $k/d$ a positive reference if $k>0$ and no nonpositive numerator ever reaches $k$. The condition on nonpositive inputs needs a check. A passage from negative to positive must take some $-h$, $h$ positive odd with $3h<d$, to $(d-3h)/2$. Zero is fixed. It suffices to rule out visits from this finite set, with no deadline on those visits.

For $m>0$ write $g_t=3^{p_t}/2^t$ on the path from $m$. Then

$$
 \frac{U_d^t m}{g_t}
    =m+\frac d3\sum_{0\le j<t,\ U_d^j m\ {\rm odd}}g_j^{-1}.
\tag{36}
$$

It is nondecreasing. In particular a hit of $k$ has $g_t\le k/m$. Subsequent hits from the same origin, if any, are spaced by the period of $k$ and multiply the gain by a fixed $\lambda<1$, by (36) on a positive lap. With $\lambda=0$ in the nonperiodic case, every positive reference satisfies

$$
 \|\mathcal G(k/d)\|_s^s\le \frac{k^s}{1-\lambda^s}
                                    \sum_{m\ge1}m^{-s}
                     \quad(s>1).
\tag{37}
$$

This elementary summability property is the reason for choosing the reference orbits carefully.

### 5.3. Certifying the ranks

At an intended link choose positive rational starting values $m/d,m'/d$ related by the letter equation. Use the correct initial shape on the numerator, meaning $m+d=2^{A-1}u$, $u$ odd and $3^A u\equiv d\bmod4$. Then $k=(3^A u-d)/4$ is the marked numerator. Require the two arrivals to $k$ with the words of (4) and (20). A sufficient symbolic test for the first two ranks is that **all** hits of $k$ with

$$
                        g_t\ge G_2:=\frac{3^{A+q}}{2^{A+1+w}}
\tag{38}
$$

are exactly $(m,A+1)$ and $(m',A+1+w)$. The first has greater gain by $2^w/3^q>1$. Each positive reference can be tested as follows. Only $1\le x\le k/G_2$ need be started, and each path can be discarded as soon as (36) exceeds $k/G_2$. A finite certificate must either reach the cutoff or justify the rest of the orbit. We make no assumption that an arbitrary positive rational orbit repeats.

For a periodic schedule the starting rational is the fixed point in (29). Advance the successive price equations, taking the shape at each price from the preceding cyclic letter. The result is a cyclic family of rational marks. The pair $PQ$, for example, has price numerators $4089,4665$ at denominator $1631$ and marked numerators $14071,15529$. Under $U_{1631}$ the marked numerator $15529$ reaches $14071$ in five steps, and $14071$ returns to $15529$ in eight. The cycle here is auxiliary.

For the four phases of Theorem B we can go further. The departure at $Tb_i$ supplies a competing source with clock four and gain $27/16$. The following table lists **every** signed arrival with gain at least $27/16$ at the reference mark. Pairs give the numerator and clock, ordered by gain. In each row the last pair is from the first successor.

| Schedule beginning here | $d$ | $k$ | All pairs down to gain $27/16$ |
|:---|---:|---:|:---|
| Constant $P$ | 5 | 19 | $(3,5),(3,10),(3,15),(7,4)$ |
| Constant $Q$ | 13 | 341 | $(123,5+8j)$ for $0\le j\le7$, then $(191,4)$ |
| Alternating, $P$ first | 1,631 | 14,071 | $(4089,5),(4665,10),(4089,18),(4665,23),(6949,4)$ |
| Alternating, $Q$ first | 1,631 | 15,529 | $(4665,5),(4089,13),(4665,18),(4089,26),(7813,4)$ |

For reproducibility, test the positive numerators through $11$, $202$, $8338$ and $9202$, respectively. With the test in (36) the last cut occurs by time $16$, $292$, $119$ and $123$, respectively. For the negative crossings the largest number of states before the first repeat is respectively $3$, $10$, $319$ and $319$. Section 12 describes the two independent implementations. The table’s exclusions are kernel checked. The claimed inclusions can also be verified just by forward iteration.

The ratio of the $j$th following price to the current one tends to the product of the first $j$ slope ratios as the current price tends to infinity. Put $p=32/27$ and $r=256/243$ here. Then

$$
 p^2<3/2<p^3,\quad r^7<3/2<r^8,\quad
                    p^2r<3/2<(pr)^2 .
\tag{39}
$$

Thus at sufficiently large prices $Tb_i$ must enter the ranking before the next chain price beyond the lengths $2,7,3$. The table shows how far one can get without any earlier interruption.

### 5.4. Which words have been certified?

The finite tests for Theorem A use (38). They are separate from the analytical argument that transfers them to arbitrarily large integer prices.

- All four single letters and the five primitive pairs $PQ,PS,QR,QS,RS$ pass. The denominator is 13 for $R,S$, 1631 for $PS$, and 6487 for $QR,QS,RS$. The complete data are in `atlas.csv`. As a negative control, repeating $PR$ places a $P$ after an $R$. At its marked numerator 1555 with denominator 233 the extra pair $(959,1)$ spoils (38).
- Up to cyclic rotation there are 16 primitive length-three schedules avoiding $RP$ cyclically. They all pass. Their denominators are $84997$, $502829$ and $2428309$. The checks use 48 marked positions, listed by schedule in `cyclic.csv` and reconstructed by `systems.py`.
- For a finite word we need no periodicity assumption on the reference. We give one rational input and initial shape for each of the 209 four-letter words avoiding $RP$ in `numerators.csv`. They all pass (38) at all four marks. This includes words such as $PQQR$ whose cyclic repetition is forbidden. Every shorter permitted word extends to such a word, for instance by appending $Q$ as necessary.

Here is a way to find the finite inputs. Let $a$ be the least positive arithmetic representative for the desired word and initial shape, and let $M$ be its period in (23) at $i=0$. Seek $(m,d)$ with $m\equiv ad\bmod M$. Short vectors in the lattice spanned by $(M,0),(a,1)$ give candidates. We used two-dimensional reduction with squared length $m^2+64d^2$, nearby integer combinations, and positivity and coprimality tests. This is a search procedure. The proof uses only the displayed records and their verification.

The last two families were tested by the C check in `periods.c`. For each denominator and group of marks take an integer $M$ strictly above the largest $k/G_2$ in that group. At each $1\le x\le M$ start the upper bound $B_0=2^{20}M$ and use $B_{t+1}=\lceil3^{\epsilon_t} B_t/2\rceil$, where $\epsilon_t$ is the departure bit. Stop once $2^{20}U_d^t x>B_t$. This is safe by (36) since $B_t\ge 2^{20}M g_t$. Retain every earlier hit at a marked site and compare its gain exactly in Python. The three batches of periodic checks include $34\,668\,104$ positive starts. The four-letter checks include $463\,071\,703$. The negative tests mark visited small states and otherwise detect a cycle by advancing one copy at twice the speed of another, checking a whole lap after the two meet. The supplement gives the bounds and retained hits.

## 6. From reference orbits to integer visitors

A congruence through finitely many trits decides the legality of inverse words with a bounded number of odd steps. It puts no time limit on a visitor. This section supplies the needed uniform estimate. It also gives a way to retain the entire vector (33) far enough from the expensive end of the chain.

### 6.1. A common random variable for the marks

Take one of the certified finite words or a segment of a certified periodic schedule. Denote the rational prices by $r_i$ and their rational marks by $y_i$. The rows to be tested are $0\le l<n$. No positive reference assumption is needed on the terminal mark at $l=n$. Sample the integer progression (23) uniformly in $X\le b_i<2X$ at one specified index $i$. Write

$$
 N=X/\Delta_i,\qquad W=W_n,\qquad u=b_n,\qquad Y_l=K_{b_l}.
$$

There are $N+O(1)$ consecutive progression indices. In this section constants may depend on the finite reference family. For a growing segment assume (8). Since $3^{Q_n-Q_i}\le2^{W-W_i}$, in either case

$$
         2^W\ll N^{1/20},\qquad n=O(\log N).
\tag{40}
$$

Comparing the affine equations with those at the reference gives the exact identities

$$
 \begin{aligned}
 b_l-r_l&=\frac{\Delta_l}{\Delta_i}(b_i-r_i),\\
 Y_l-y_l&=\frac{3^{p_l}}{2^{t_l}}(u-r_n),\\
 B_l&=2^{A_0-A_l+W_l}3^{p_l},\qquad Z_l=NB_l .
 \end{aligned}
\tag{41}
$$

Here $p_l,t_l$ are from (21), $B_l$ is the step between consecutive values of $Y_l$, and $Y_l\asymp Z_l$. The exponent of two in $B_l$ is nonnegative, with equality at $l=0$. We have $N\ll Z_l\ll N2^W$. All integer prices go to infinity uniformly, which justifies ignoring the initial part of each progression. In (41) the grades $p_l$ are strictly decreasing, since $q_l+A_l-A_{l+1}\ge1$.

Substitute a single Haar trit variable $U$ for $u$ in (41), and denote the resulting roots by $\mathcal Y_l$. In particular $\mathcal Y_l\equiv y_l\bmod3^{p_l}$. Given $U\equiv r_n\bmod 3^h$, $\mathcal Y_l$ is uniform on the ball of $p_l+h$ trits about $y_l$. We use the same $U$ at every mark. Independence between marks would give a different problem.

**Cut estimate.** Write $a_y(m)$ for the sum of $g^s$ over words legal at the positive reference $y$ with exactly $m$ ones. If $\mathcal Y=y+3^m V$ with $V$ Haar and $m\ge1$, then for $1<s<2$,

$$
 \mathbb E\sum_{v:\ p(v)>m}\mathcal G(\mathcal Y)_v^s
                         \le C_s a_y(m).
\tag{42}
$$

Indeed, stop a reversal precisely at its $m$th odd step. Every such initial reversal is legal at $y$. If its length is $t$, the current ternary value differs from the corresponding signed value by $2^t V$, hence is uniform. Gains multiply under concatenation. Sum (34) over the possible initial reversals. Including even those words of grade $m$ which do not start with an odd forward step only increases the upper bound. By (37), $\sum_m\max_y a_y(m)$ is finite for our finite family. This summability, together with distinct $p_l$, removes a potential loss proportional to the length of the chain.

### 6.2. Rare long arrivals

Use

$$
 J=\lfloor\log_2 N\rfloor,\qquad
 R_0=\lfloor\log_3(N/(\log N)^4)\rfloor,\qquad
 \delta=\tfrac32-\log_2(1+\sqrt3)>\tfrac1{20}.
\tag{43}
$$

The last inequality is equivalent to $(1+\sqrt3)^{20}<2^{29}$. For large $N$, all $p_l\le R_0$. The variable $u$ advances by a power of two, so its first $R_0$ trits have total variation distance $O(3^{R_0}/N)$ from uniform. Couple these trits to those of $U$ with this probability of disagreement. Equality makes all legalities through grade $R_0$ agree simultaneously by (41).

We need two estimates outside this comparison. First, among all words of length below $J$ the number with grade above $R_0$ is at most

$$
           3^{-R_0/2}\sum_{t<J}(1+\sqrt3)^t
                      \ll N^{1-\delta}(\log N)^2 .
$$

Each word is legal at $O(1+Z_l/3^{R_0})$ different positive targets of size $O(Z_l)$. Even after summing over $l$, (40) and (43) give probability $o(1)$ that any of our targets admits such a word. We used only distinctness within a row.

Second, we bound how many targets one long trajectory could account for. For a union $\mathcal U$ of $M$ positive forward orbits, to which we may add all periodic states, we claim

$$
       \#(\mathcal U\cap[1,Z])
          \ll Z^{1-\delta}+(1+M)(\log(2Z))^3 .
\tag{44}
$$

Here is a proof following the product method of [15]. Keep all cycles whole. Add the other paths one at a time up to the first point already present or the first point on a cycle. The resulting simple strings are disjoint. Put $k=\lceil\log_2 Z\rceil$, taking $Z\ge2$. Remove the final $k$ sites of each finite string, or the whole string if shorter. For each $0\le j\le k$, $T^j$ is now injective on the retained starts, with images in $\mathcal U$. This also holds on the cycles. Remove starts having any of these iterates below $k$, costing at most $k(k+1)$ more.

Let $m$ starts $x\le Z$ remain and let $D$ be the number omitted below the cutoff. The product of their $T^k x$ is at least the product of the $m$ smallest members of $\mathcal U$, hence is at least $Z^{-D}$ times the product of the starts. The correction from replacing $T^k x/x$ by its gain is a factor at most $(1+1/(3k))^k$ for each start. If $m>D\log Z$, the geometric mean of the gains is therefore bounded below by a positive constant. The starts have distinct $k$-bit words. Applying the arithmetic-geometric mean inequality to their square roots gives

$$
             m\ll\sum_{|v|=k}g(v)^{1/2}
                     =((1+\sqrt3)/\sqrt2)^k\ll Z^{1-\delta}.
$$

The other case follows from $D\le Mk+k(k+1)$. This proves (44).

Fix $c>0$ and $C>0$. Except with probability $o(1)$, simultaneously in all rows the targets are nonperiodic and there is **no** arrival of length at least $J$ from a start $z\le CZ_l$ satisfying

$$
                      T^j z\ge cz\qquad(0\le j\le J).
\tag{45}
$$

To see this, count all $z\le\sqrt{Z_l}$ directly. The larger starts in (45) have $J$-step gain bounded below in terms of $c$, since the multiplicative correction is at most $\exp(J/(3cz))$. Summing square roots over parity classes modulo $2^J$ counts $O(Z_l N^{-\delta})$ such starts. Apply (44) with these paths and all cycles. Divide by $N$ and sum over the rows. Both $Z_l N^{-\delta}/N$ and $Z_l^{1-\delta}/N$ decay by a fixed power of $N$ by (40), even allowing the logarithms in (44).

### 6.3. Simultaneous ranks

**Proposition 6.1.** For any fixed integer $a\ge1$ we can couple the sample and $U$ so that the first $a$ physical words at $Y_l$ and the first $a$ symbolic words at $\mathcal Y_l$ agree for every $l$, with probability tending to one.

**Proof.** For the symbolic order first keep only grades through $R_0$. The $a$ even-only words of lengths $0$ to $a-1$ give the floor $\eta=2^{1-a}$ on the chosen gains. Their selected competitors have clocks below $J$ since $3^{R_0}/2^J=o(1)$. Every forward prefix of a selected word has gain at least $\eta$. Otherwise the remaining suffix, with zero through $a-1$ even steps prepended, gives $a$ words of strictly larger gain.

For the physical order, the $a$ starts obtained by repeatedly doubling the least source give the bound $z\le\mu(Y_l)/\eta$ for each selected start. Every state en route is itself an ancestor and hence at least $\eta z$. Apply (45) with $c=\eta$ and a sufficiently large $C$. All selected words have time below $J$, then grade through $R_0$ by the first estimate of Section 6.2. We also exclude all $z\le\sqrt{Z_l}$ reaching these targets, as in the proof of (45). The forward prefix gains on physical selections are consequently at least $\eta/2$ for large $N$.

Now $c(v)=\sum_{j:v_j=1}1/(3g(v_{<j}))$ by (31), with $v_{<j}$ the prefix of length $j$. Thus the offsets on both lists are $O_a(J)$. Distinct inverse slopes $1/g$ through grade $R_0$ differ by at least $3^{-R_0}$, giving a separation in source of order at least $N3^{-R_0}\gg J$ before offsets. Exact slope ties use the same offset order. On the coupled trits every word on either list is available to both. Comparing the union of the two lists proves agreement.

Finally discard the symbolic truncation. At rows with $p_l\ge L$ the probability of any omitted gain at least $\eta$ is bounded by

$$
                \eta^{-s} C_s\sum_{m\ge L}\max_y a_y(m)
\tag{46}
$$

by (42). At $p_l<L$ there are only finitely many relevant balls for fixed $L$, and the expected tail past $R_0$ tends to zero by (34) under each such conditioning. First let $N$ grow, then $L$. This proves the proposition. $\square$

### 6.4. All ranks in the interior

**Proposition 6.2.** For any $L=L(N)\to\infty$ and $s>3/2$ we have, in probability,

$$
       \max_{0\le l\le n-L}
          \|\mathcal A(Y_l)-\mathcal G(y_l)\|_s\longrightarrow0 .
\tag{47}
$$

Take the maximum as zero for an empty set. If $W=o(\log X)$ this holds for every $s>1$. The sum defining a distance is allowed to be infinite on an exceptional sample.

**Proof.** By norm monotonicity it suffices first to take $3/2<s<2$. On the symbolic side all words through grade $p_l$ agree. The omitted reference mass tends to zero uniformly by (37). For the new mass, sum (42) over the distinct $p_l\ge L$, as in (46). This proves the symbolic version of (47). It also bounds the largest symbolic gain by a constant, with probability tending to one. By the rank proof the least physical start at every interior row therefore satisfies $\mu(Y_l)\ge c_0 Z_l$ for a fixed $c_0>0$.

At times below $J$, the physical gain differs from $g$ by a relative $O(J/Z_l)$ since every ancestor on the path is at least $c_0 Z_l$. Outside the high-grade exception, every such physical word lies within the coupled grades. The extra symbolic mass beyond $R_0$ is negligible by (42) since $R_0\ge p_l$. The symbolic tail at times at least $J$ is small by the symbolic version of (47) and (37).

It remains to bound the long **physical** tail. Within one row retain targets satisfying the lower bound on $\mu$ and the exclusion (45), with $C$ larger than the upper bound for $Y_l/Z_l$ and $c\le c_0/C$. Any single trajectory has at most $J$ visits to retained targets, counting dates. Otherwise an earlier target would be a start for a later one at distance at least $J$, and every intermediate site would be at least $c_0 Z_l$, contradicting the exclusion.

For starts $z\in[B,2B)$, $B\gg Z_l$, reaching any retained target after at least $J$ steps, the first $J$ steps must have gain $\gg Z_l/B$. As before, the correction is bounded using the ancestor floor. Summing square roots over the $J$-bit words gives $O(B N^{-\delta}(B/Z_l)^{1/2})$ possible starts. Group $B$ by doubling from $c_0 Z_l$. The mean long mass of the retained targets in this row, with denominator $N$, is bounded by a constant times

$$
        J N^{-\delta}\frac{Z_l}{N}
             \sum_{B}(B/Z_l)^{3/2-s}.
\tag{48}
$$

This is still $o(1)$ summed over all rows. Markov’s inequality completes the proof under (8).

For the slower growth condition choose $0<\theta<s-1$ sufficiently small. Use the $\theta$th power of gain in the last count. The saving exponent is $1+\theta-\log_2(1+3^\theta)>0$ for small $\theta>0$ by differentiation at zero. Now $Z_l/N=N^{o(1)}$ and the power in (48) becomes $1+\theta-s<0$. The other estimates are unchanged, using $1<s<2$ and norm monotonicity as necessary. $\square$

## 7. Occurrence in each component

### 7.1. Separating a component from a trit condition

For a component $C$ let $\pi_C$ denote its ordinary density among positive integers. We use Valbuena’s natural-density theorem [20]. Another derivation for component labels is Proposition 5.1 of [21] at exponent zero, with powers of two then restored. In particular the component masses sum to one. Each $\pi_C$ is positive. The component contains an integer $a$ prime to three, for instance the successor of any odd member. All predecessors of $a$ belong to $C$, and their positive lower density follows from Wren’s Theorem 1 in [22] or Mazur [23]. This also explains the restriction on summability in Section 6. At every positive integer target prime to three the physical sum with $s=1$ diverges by partial summation over its predecessors.

We need a uniformity statement because the progressions themselves are growing.

**Lemma 7.1.** Let $I\subset [cZ,CZ]$ be an interval of length comparable to $Z$, with fixed positive comparison constants. For $3^e\le Z^{0.051}$, every class $a\bmod 3^e$ and every invariant function $|f|\le1$, $f(Tx)=f(x)$, we have uniformly

$$
 \frac{3^e}{|I|}\sum_{\substack{x\in I\\ x\equiv a\bmod3^e}} f(x)
        -\frac1{|I|}\sum_{x\in I} f(x)=o(1).
\tag{49}
$$

Sums over intervals are over integers and $|I|$ is the real length.

**Proof.** We specify the analytic input from [8], since a comparison for fixed ternary depth alone would be insufficient. Put $\gamma=\log_2 3$, take $m$ divisible by four within four of $0.8\log_2 Z$, and $d_0=\lfloor(1-\gamma/2)m\rfloor$. Use a fair binary word $v$ of length $m$, $r=p(v)$, $\beta_v=F(v)/2^m$. Use rational residues with denominators prime to three. Let $\nu_r$ be the unnormalized law at count $r$ of

$$
            \beta_v+3^r 2^{-m}a\bmod3^{r+e}.
$$

Write $[\nu_r]_r$ for its projection to $r$ trits followed by a uniform lift. The low range of the fair-word estimate in Sections 15.2, 15.4 and 16.1–16.2 of [8] gives, for every fixed $B$,

$$
         \sum_r\|\nu_r-[\nu_r]_r\|_1\ll_B m^{-B},
            \qquad \gamma e\le d_0/2 .
\tag{50}
$$

For clarity, here is the specialization of that proof. Use $d_0$ for its scale $n$. At depth $r+l$, $1\le l\le e$, telescope the lifts as in Section 15.2 of [8]. In the squared Fourier sum (47) there, the factor from the fixed input $a$ has modulus one at fixed $r$. Thus the low-range expression is exactly the one with $Z_l=1$ there, with no random initial segment or record. Use the fair block counts and prefix cuts of that section, paying $O_B(m^{-B})$ in discarded mass. For each allowed count list, $r=m/2+O(m^{2/3})$. The first reverse block has length $d_0/100+O(1)$ and the later ones have lengths below $d_0/1000$. In particular

$$
          m-d_0/100-\gamma(r+l)\ge 0.48d_0
$$

for all sufficiently large $m$. By the second assertion of Section 15.4 of [8] and its interval bound (30), some later block factor at each primitive frequency has modulus less than $m^{-B'}$ for any fixed $B'$, once $m$ is large. Otherwise the covered length exceeds $\gamma(r+l)$ by a linear amount. The low-range sample separation of Section 16.1 of [8] applies after omitting that block, since the same slack holds for its removal and the first-block inequality (46) there is unchanged. Section 16.2 bounds the sum of the squared products of the remaining factors by a polynomial in $m$ independent of $B'$. Taking $B'$ large after fixing the cuts absorbs the number of lists and depths and the square root in Parseval. This gives (50). No high-range estimate from that proof is needed. Here $\gamma e\le0.051\log_2 Z<d_0/2$ eventually.

For a fixed $v$, the starts in $I$ in the required class with that word form one class modulo $2^m3^e$. Their outputs are exactly the stated residue on the interval $3^r2^{-m}I+\beta_v$ with step $3^{r+e}$. This follows from the affine equation and the parity correspondence. By invariance sum $f$ there. Removing the translation costs $O(1+\beta_v/3^{r+e})$ per word. The average of $\beta_v$ is $m/4$, since a new fair bit has mean multiplier one and mean additive term $1/4$. After normalization the total error is $O(3^e2^m(1+m)/Z)=o(1)$.

The sum on the untranslated interval in any one class, multiplied by $2^m3^e/|I|$, is bounded in absolute value by $1+O(2^m3^e/Z)$. Thus (50) permits the uniform lift. Averaging over the high trits exactly cancels the factor $3^e$, leaving the law of $\beta_v\bmod3^r$ on the same interval. Reversing the translation estimate with $e=0$ gives the unrestricted average. This proves (49). $\square$

### 7.2. Which tests pass at the expensive end?

For each position $l<n$ prescribe the first two words of Section 5.3, or the stronger list of Theorem B in its three schedules. In either case the words are determined by (20) and concatenation. In the symbolic experiment at $\mathcal Y_l$ require precisely these words as the first ranks in the stated order. Call the intersection of the requirements $E_n$.

At the positive references all tests pass. Moreover every prescribed word at $l$ has at most $p_l$ odd steps. In the stronger test the word from $Tb_l$ has three odd steps. Let $\rho>0$ be a common lower bound for the gains of all prescribed words. Such a bound exists by the finite lists. Condition on $U\equiv r_n\bmod3^h$. All prescribed words and their order persist through grade $p_l+h$. The probability of any failure under this conditioning is at most

$$
     \rho^{-s} C_s\sum_{m\ge h+1}\max_y a_y(m)
\tag{51}
$$

by (42) and the distinct grades. Choose $h$ so that this is below $1/2$. It follows that $\Pr(E_n)\ge3^{-h}/2$, uniformly in the length.

For a periodic schedule specify the phase of the next letter **after** the terminal price. Counting positions backwards from that price, the requirements already imposed at distances $1,\ldots,n$ stay the same when another link is added at the cheap end. The affine trit roots in (41) also stay the same. Thus, on the single space of $U$,

$$
        E_{n+1}\subseteq E_n,\qquad
        d_*=\Pr\Big(\bigcap_{n\ge1}E_n\Big)>0 .
\tag{52}
$$

This argument allows a prescribed competitor at rank nine without paying for a new independent event at every mark. In fact (42) bounds the cost of deleting all requirements at distances greater than $J_1$ by $\rho^{-s} C_s\sum_{m\ge J_1}\max_y a_y(m)$, which tends to zero uniformly in $n$.

### 7.3. Counting the integer chains

Use Proposition 6.1 with $a=9$, or $a=2$ for the basic test. For all sufficiently large integer samples the prescribed words give the actual listed sources and times by (20). The first two physical ranks are equivalent to (5) outside the negligible periodic exceptions, by Section 3.2. All required ranks therefore agree with the symbolic test except on a set of relative size $o(1)$.

Fix finitely many requirements nearest the terminal price. Approximate their symbolic event in probability by a union of residue classes of $U$ through a fixed depth $h'$. Indeed, for the finitely many roots we can omit all sufficiently high grades by (34) under the fixed ball laws. Among the remaining words only finitely many have gain above the positive floor needed for the ranks. This approximation can be made arbitrarily accurate before $X$ grows.

Each class in this approximation selects the bottom mark $Y_0$ on an interval of scale $Z_0$ with step

$$
                3^{A_0+Q_n+h'}\ll_{h'} N^{1/20}
                      \le Z_0^{0.051}
\tag{53}
$$

for all sufficiently large $N$, by (40)–(41). In fact $u$ advances by a power of two and $B_0=3^{A_0+Q_n}$. Apply (49) with the indicator of $C$. The unrestricted interval has density $\pi_C$ by existence of the ordinary mean. All prices have this same component label, since all reach $Y_0$. The coupling error and the approximation error can only decrease in absolute mass upon intersection with a component.

For a fixed finite word this gives the count $(\pi_C\Pr(E_n)+o(1))X/\Delta_i$. The dyadic interval statement gives the same density on initial intervals by summing over successively halved scales. For growing words pass from any fixed number of terminal requirements to (52) using (51) or (46). This proves (9), uniformly in the marked index because the bounds in (40)–(41) were uniform. The same proof with $f=1$ omits the component factor.

This completes the occurrence assertions of Theorems A and B. The finite hypothesis for Theorem A consists of the verified certificates in Section 5.4. In particular the positive density is obtained separately in each component, however small its mass.

### 7.4. Conditional continuation at a common mark

Use the same sampled integer at the mark and extend a long segment by one full period. Suppose the extended segment still satisfies (8). At the cheap end this changes the mark index by the length of the period. At the expensive end the index stays fixed. The extended successes form a subset of the old successes in both cases, also for the longer lists in (7). The terminal phase and hence $d_*$ are unchanged. Dividing (9) gives the following limiting fractions, in every fixed component as well as without a component condition.

| Period | Extend towards lower prices | Extend towards higher prices |
|:---:|---:|---:|
| $P$ | $1/32$ | $1/27$ |
| $Q$ | $1/256$ | $1/243$ |
| $PQ$ or $QP$ | $1/8192$ | $1/6561$ |

In general the two costs are $2^{-W_{\rm period}}$ and $3^{-Q_{\rm period}}$. These limits refer to sampling growing intervals of prices. At a fixed integer there is no random continuation, and (29) remains in force.

## 8. Computing the four limiting probabilities

We now enclose $d_*$ in (52) for the **stronger** test of Theorem B. A union bound over all individual sites loses too much. The useful observation is that the same signed origin recurs at later sites with exactly the same dependence on the terminal trits.

### 8.1. One event per odd numerator

Index the marks by distance $j\ge1$ backwards from the expensive end. Write $w(j),q(j)$ for the width and extra odd count of the last $j$ links. Let $k_j$ be the numerator of this mark at the reference, with common denominator $d$, and $r$ the rational price at the terminal phase. Put

$$
 p(j)=4+q(j),\qquad t(j)=5+w(j),\qquad
 G_j=\max\left\{\frac{27}{16},\frac{3^{p(j)}}{2^{t(j)}}\right\}.
\tag{54}
$$

This is the last prescribed gain at that mark by (39). The signed ranking and (41) settle every competitor of grade at most $p(j)$. A failure requires a word of higher grade with gain strictly greater than $G_j$. A tie would require the same grade as the last prescribed word.

Reverse such a word through exactly $p(j)$ odd inverses, stopping immediately at the last of them. At the reference this gives an odd positive numerator $m$ with $U_d^t m=k_j$ in some time $t$ and with exactly $p(j)$ odd departures. At the actual trit root the new state and the required gain for the remaining reversal are

$$
 \begin{aligned}
       V_m&=m/d+2^e(U-r),\qquad e=t-t(j),\\
       A_m&=\frac{2^t G_j}{3^{p(j)}}
          =2^e\max\left\{1,\frac23\frac{2^{w(j)}}{3^{q(j)}}\right\}.
 \end{aligned}
\tag{55}
$$

Here $A_m\ge1$. A larger gain than $G_j$ for the stopped part would already contradict the reference list at grade $p(j)$. Conversely a legal further reversal of gain above $A_m$ gives an unwanted arrival, since it must contain an odd step.

For each odd $m$ it suffices to keep its **first** eligible $j$. Once a marked numerator is reached, the marked numerators on the reference cycle are traversed in their specified order, with increments in time and grade equal to the corresponding $w,q$. This is checked by forward iteration of the four small cycles in Section 5.3, including the absence of an intermediate marked numerator. To implement the rule, extend $w(j),q(j)$ periodically by increments to all integer $j$. At the first hit of any marked numerator with grade $p$, solve $p=4+q(j)$ in that phase. This is one division by the total odd count of a lap after subtracting the phase offset. If there is no integer solution, further visits cannot become eligible. Otherwise advance through the marked numerators until $j\ge1$. Each further visit increases $j$ by one and keeps $e$ and $V_m$ fixed. The threshold in (55) is nondecreasing since each slope ratio exceeds one. We have proved the exact representation

$$
       1-d_*=\Pr\left(\bigcup_m
          \{\text{some legal word at }V_m\text{ has gain }>A_m\}\right),
\tag{56}
$$

over the eligible odd numerators. Each $V_m$ is Haar. All depend on the same $U$.

### 8.2. Pricing the omitted events

We use Weaver’s first-crossing argument from Section 7 of [4], also used in [5] and [9]. At a uniform trit root the probability that some inverse gain exceeds $A\ge1$ is at most $A^{-2}$. Stop each binary reversal at its first gain above $A$. No stopped word is the beginning of another in reverse order. Give the even and odd choices probabilities $1/4,3/4$, respectively. A stopped word with $p$ odds in $t$ steps has tilted weight $3^p/4^t$ and trit probability $3^{-p}$, related by

$$
                 3^{-p}=\frac{3^p}{4^t}g^{-2}
                              \le A^{-2}\frac{3^p}{4^t}.
\tag{57}
$$

The tilted weights sum to at most one. More precisely, if an enumerated set of first crossings has tilted mass $h$, the other crossings cost at most $(1-h)/A^2$. This argument needs no disjointness of the trit events.

By (36) and (55), $A_m^{-1}\le16\max_j k_j/(27m)$. For even $M$, the cost of all odd $m\ge M$ is thus at most

$$
             \frac1{2(M-1)}\left(\frac{16\max_j k_j}{27}\right)^2
\tag{58}
$$

by the integral comparison on intervals of length two. We use $M=2^{18},2^{24},2^{31}$ for $d=5,13,1631$. The largest table covers $1\,073\,741\,824$ odd origins. Of these, $2\,289\,226$ reach a marked numerator and $1\,071\,452\,598$ avoid both. All three censuses classify every odd origin below their respective cutoffs.

The program `origins.c` computes a histogram of first hits by numerator phase, clock and grade. Below $2^{20}$ it handles starts in increasing order, using earlier answers after a strict descent and detecting repetitions. Above that cutoff it uses six-step blocks whenever safe. No intermediate step can hit a marked numerator in such a block, since $2^{20}/2^6>\max_j k_j$. The computation enforces height and time limits and aborts if a bound is exhausted. The histogram gives the initial charge $B=\sum_{m<M}A_m^{-2}$ over all eligible origins.

A useful check on the height guard occurs at $d=1631$, $m=1\,894\,616\,481$. The numerator reaches $331\,370\,481\,666\,749\,416$ at time 101. It repeats $70\,123$ at times 457 and 470 without hitting either mark. The six-step code allows inputs below $2^{59}$, with each update below $729\cdot2^{53}+2^{30}<2^{63}$. The entire example is also checked with unbounded integers.

### 8.3. Joint finite computation

For odd $m<\min(M,2^{19})$ and $A_m\le64$ we recompute the hitting path individually. Enumerate all first crossings of $A_m$ through grade 16. There is no need to go past time 25 since $3^{16}<2^{26}$. For each crossing pull the legal trit class in (32) back through (55) to a class of $U$. Take their union modulo $3^{16}$, of size $D$. Write $h_m$ for the tilted mass enumerated at this origin. Set $H=\sum h_m/A_m^2$ on the selected origins, and $B'$ equal to (58). The rigorous interval is

$$
       1-\frac D{3^{16}}-(B-H+B')\ \le\ d_*\ \le\
                       1-\frac D{3^{16}}.
\tag{59}
$$

The subtraction in the lower bound uses (57) separately for all omitted portions. The upper bound uses the union itself. The table rounds outwards, with phase the next outgoing letter at the terminal price. The number of cuts counts the origins with a nonempty enumerated event.

| Period | Phase | Cuts | First crossings | $D$ out of $43\,046\,721$ | Strict enclosure for $d_*$ |
|:---:|:---:|---:|---:|---:|:---:|
| $P$ | $P$ | 37 | 396,136 | 22,436,681 | $(0.4087,0.4788)$ |
| $Q$ | $Q$ | 49 | 301,978 | 22,129,041 | $(0.4281,0.4860)$ |
| $PQ$ | $P$ | 64 | 459,085 | 23,245,688 | $(0.3470,0.4600)$ |
| $PQ$ | $Q$ | 65 | 513,019 | 22,841,113 | $(0.3533,0.4694)$ |

![Four rigorous intervals lie above one third and below one half. The alternating schedule has a wider enclosure at both terminal phases.](supplement/frequency.png)

**Figure 3.** Fraction of the arithmetic class that passes all the indicated ranks in the limit (8). The widths measure the allowance for unexamined competitors in (59). There is no statistical sampling error.

The exact fractions are in `bounds.csv`. A second calculation obtains $D$ from the shortest times needed for each grade at each residue. With $d_0(x)=0$, let $d_p(x)$ be the least time to undo $p$ odds at $x\bmod 3^p$, allowing infinity. It satisfies

$$
 d_p(x)=1+\min\left\{d_p(2x),\
                  d_{p-1}((2x-1)/3)\text{ if }x\equiv2\bmod3\right\}.
\tag{60}
$$

For $p\ge1$ multiples of three have infinite cost. On units doubling runs round one cycle, since two generates the units modulo $3^p$ (use $\nu_3(4^{3^a}-1)=a+1$). Two reverse passes propagate every possible first odd choice. Values beyond the useful time range need only be distinguished from values through 25. The code verifies the recurrence and unions the resulting strict tests in the $U$ coordinate. For the credits, subtract from $\binom tp$ the extensions of all earlier first crossings when $3^p>A_m2^t$. Each earlier first crossing of length $l$ and grade $q$ accounts for $\binom{t-l}{p-q}$ such extensions. This independently gives the counts and weights by grade and time. Both comparisons agree exactly for all four rows.

## 9. Words that provide a cheaper visitor at the given input

The arguments so far explain how a large chain can be made. We turn now to the opposite use of its arithmetic. A word imposed at one integer can reveal a cheaper visitor at the *first successor of that integer*, before any assumption about the ranking is tested.

### 9.1. A search with a specified information budget

Suppose an odd $b$ satisfies (22) for a word with total extra odd count $Q$. Its class modulo $2\cdot3^Q$ specifies $Tb$ modulo $3^{Q+1}$. Ask whether these trits alone permit a legal inverse with

$$
                       p\le Q+1,\qquad g=3^p/2^t>3/2 .
\tag{61}
$$

Such an inverse saves in the leading coefficient of $b$. We may take its source odd by dropping any initial forward halvings. For an odd source the offset $c(v)$ is at least $1/3$. Thus the source $(3b+1)/(2g)-c(v)$ is strictly below $b$. Legality gives positivity. A prescribed start with (61) already satisfies (1).

There is a small exhaustive test. Read the reversal in gaps of $l-1$ even steps followed by one odd step. Each gap takes $y$ to $(2^l y-1)/3$ for $l\ge1$, with the congruence requiring $l$ odd at $y\equiv2\bmod3$, even at $y\equiv1\bmod3$ and impossible at multiples of three. At $p$ gaps of total length $t$ test $2^t<2\cdot3^{p-1}$. Put $P_0=Q+1$ and $T_0=\lfloor\log_2(2\cdot3^{P_0-1})\rfloor$. No continuation can succeed after $t-p>T_0-P_0$, since the allowed excess of time over grade is nondecreasing with grade and each further gap costs at least one. This proves exhaustiveness of the finite loop. We count only inverses with odd source, including successes with earlier successful prefixes.

| Length | Letter strings tested | Strings passing (61) | Passing without $RP$ | Successful pairs of a string and an inverse |
|---:|---:|---:|---:|---:|
| 1–7 | 21,844 | 0 | 0 | 0 |
| 8 | 65,536 | 37 | 30 | 102 |

The length-eight recursion visits $434\,235\,819$ nodes including its roots. Independent integer implementations in C and Python give the same counts, the same list of strings and the same best gains. The 37 strings and one explicit witness for each appear in `witnesses.csv`. The minimal length here concerns only (61) with the stated trits and target. For example, $RP$ fails a different test at length two.

### 9.2. Two classes with a 61-step visitor

For either of the following eight-letter words let $x$ be an odd input satisfying its arithmetic equations. The table gives $a$ and $v$.

| Word | $a$ | $v$ |
|:---:|---:|---:|
| $QRSRSQQQ$ | 104,428,928,763,751,263 | 29,709,245,927,250,079 |
| $QQQRSQQQ$ | 7,737,936,779,405,467,311 | 2,201,384,898,517,391,519 |

Both have $W=64$, $Q=40$. Evaluating (16) modulo $3^{39}$ yields $x\equiv a\bmod3^{39}$. The last available trit of $x$ is unnecessary. In each case $a$ is odd and $0<a<2\cdot3^{39}$. Direct iteration gives $T^{61}v=Ta$, $o_{61}(v)=40$ and $7v<2a$. Hence

$$
 \begin{aligned}
 x&=a+2\cdot3^{39}k,\qquad z=v+2^{61}k,\qquad k\ge0,\\
 T^{61}z&=Tx,\qquad 0<7z<2x .
 \end{aligned}
\tag{62}
$$

Indeed, increasing a source by $2^t k$ preserves $t$ bits and increases the endpoint by $3^p k$. Here $7\cdot2^{61}<4\cdot3^{39}$. This proves a uniform assertion for the two full odd residue classes. At a stage $x$ the cheaper visitor would continue to $K_x$, which is impossible.

More generally let a preceding arithmetic word go from a shaped $b$ to $x$ with totals $W',Q'$, allowing the empty word. The constants $D$ are positive. If $2\cdot2^{W'}\le7\cdot3^{Q'}$, then

$$
 \begin{aligned}
       z&<\frac27 x\le\frac27\frac{2^{W'}}{3^{Q'}}b\le b,\\
       T^{61+A_0+W'} z&=T^{A_0+1}b=K_b .
 \end{aligned}
\tag{63}
$$

The second line follows from (20) and (62). Thus this test acts at the prescribed bottom even when the triggering arithmetic is observed higher up. In particular all preceding words of length seven work, all length-eight words except possibly $P^8$ work, and every word of at most 24 letters drawn from $Q,R,S$ works. The three inequalities are

$$
  2(32/27)^7<7,\qquad 2(32/27)^7(256/243)<7,\qquad
  2(256/243)^{24}<7.
$$

For either trigger separately the seven-letter extension gives $4^7=16\,384$ disjoint bottom classes at any fixed initial shape. At the first differing letter the two resulting prices would both have to be divisible by three, contrary to the residue table of Section 3.2. All classes exist by (22). These are arithmetic inputs, with no assumption that the seven earlier links are themselves forced.

For a second check of the first row, use the full condition $x=a+2\cdot3^{40}k$. Then $z'=39612327903000105+2^{63}k$ has $T^{63}z'=Tx$ and $13z'<5x$ by the same calculation, now with 41 odd steps. Even this witness suffices for five arbitrary earlier links.

### 9.3. An exclusion using only the two shape-four letters

The absence of an eight-letter success on $P,Q$ does not extend to all lengths. The 36-letter word

$$
                      QQQPQQ\,P^{27}\,QQP
\tag{64}
$$

has $Q=122$. Use the following integers, grouped by spacing for readability,

$$
 \begin{aligned}
 a&=86849402859086806019281509003\,26854115227187057926260771747,\\
 v&=67415991182691967808336175746\,59630173750697973567134623167 .
 \end{aligned}
$$

Here $a$ satisfies (64) and is odd below $2\cdot3^{122}$. We have $0<v<a$, $T^{194}v=Ta$, $o_{194}(v)=123$ and $2^{194}<2\cdot3^{122}$. This gives a cheaper visitor to $Tx$ at clock 194 for every odd $x$ satisfying (64). The proof is in `Veto.lean`. The files `Four.lean` and `Passage.lean` give the implications (62)–(63). An infinite continuation could avoid these words.

## 10. Two checks at actual integer prices

The first calculation tests visit ranks with both clocks unrestricted. The second tests strict descent at the bottom of a much larger set of arithmetic words. They answer different questions.

### 10.1. Checking an entire list of smaller visitors

In the examples all shapes are four. Let $K_0$ be the cheapest marked site in price order. First verify by iteration that $K_0>2$ reaches 1. It cannot be periodic. Every other marked site leads to $K_0$ and is nonperiodic too.

For a proposed chain with $n$ links take the cutoff $M=\max(b_n,Tb_{n-1})$. Process the starts $2,\ldots,M$ in increasing order, storing the starts that reach $K_0$ and their hitting times. The omitted start 1 cannot reach $K_0$. From $x$ iterate to the first hit of $K_0$ or the first state below $x$. A hit is recorded directly. At a smaller state consult its already proved result and add its hitting time if applicable. This is exhaustive by induction on $x$ provided the indicated stops are reached, which is checked. No absence is inferred from a timeout.

For each $i<n$ use $T^{W_i}K_i=K_0$. Every visitor to $K_i$ with start through $M$ occurs in the list for $K_0$ with time increased by $W_i$. Subtract $W_i$ from each stored time and test the image at the resulting nonnegative time. This recovers the complete lists through $M$, including all clocks needed for (5) and (7).

The example of Figure 1 in increasing order is

$$
 \begin{aligned}
  1350468807 &\ \xrightarrow{P}\ 1600555623
                 \ \xrightarrow{Q}\ 1686182055\\
             &\ \xrightarrow{P}\ 1998437991
                 \ \xrightarrow{Q}\ 2105350311.
 \end{aligned}
$$

Here $M=2\,997\,656\,987$. There were $10\,469\,792\,130$ direct shortcut steps in the census and the latest direct stop was at 447. At $K_0$ the initial arrivals are the first four displayed prices at times $5,10,18,23$, followed by $Tb_0$ at time 4. The terminal price exceeds $Tb_0$. In particular one should not infer from four forced changes that all five starting values will be the first five visitors to the cheapest site.

We made 12 such tests with 35 marked positions. The following controls illustrate the difference between an arithmetic progression and the successful subset.

| Proposed word | Bottom | Outcome |
|:---:|---:|:---|
| $PPP$ | 251,943 | A source of 113,263 reaches the bottom mark at clock 72 |
| $PPP$ | 1,511,655 | Passes |
| $PQP$ | 1,317,255 | An extra source intervenes at clock 40, as in Section 3.3 |
| $PQP$ | 23,992,071 | Passes |
| $QQQ$ | 423,844,647 | Passes |
| $PPPPP$ | 275,499,015 | Passes, with the sharp overlap of Section 4.2 |

The census outputs, including the third unsuccessful example $QQ$ and all nine successes, are in `visitors.csv`. The comparison at each individual mark is in `markers.csv`.

### 10.2. A bounded implication at the fixed bottom

For $b\ge39$ let $\tau(b)=\min\{j\ge1:T^j b<b\}$, using infinity when appropriate. Define two populations for $n\ge1$.

- In the broad population require $b\equiv3\bmod4$, $n$ successive integral short equations, and divisibility by three of the price after the $n$th equation.
- In the restricted population also require (3), no $RP$ in the $n$ letters, and no initial $P$ when $A_0=3$.

Neither uses a visitor test. A genuine chain with $n+1$ short links has its original bottom in the restricted population at $n$. The extra link gives the last divisibility condition. Each prefix of a broad word can be decoded uniquely from the bottom. Indeed, at a current price $y$ the possible letters, with the next price divisible by three, are

$$
 \begin{array}{c|rrrr}
       &P&Q&R&S\\ \hline
 y     &33\bmod81&402\bmod729&573\bmod729&288\bmod729 .
 \end{array}
\tag{65}
$$

The residue sets are disjoint. Thus the density of the broad population at fixed length $n$ is exactly

$$
         \frac1{12}\left(\frac1{27}+\frac3{243}\right)^n
                  =\frac1{12}(4/81)^n .
\tag{66}
$$

For each word there is one class modulo $4\cdot3^{1+Q_n}$, and no overlap between words. This asymptotic alone gives no bound on the longest word below a specified cutoff.

**Proposition 10.1 (finite calculation).** In $39\le b<2^{100}$ the populations and the maxima of $\tau$ are as follows. Every nonempty row has finite maximum.

| Links tested | Broad count | Maximum time | Restricted count | Maximum time |
|---:|---:|---:|---:|---:|
| 16 | 132,132,900 | 425 | 14,038,460 | 360 |
| 17 | 6,525,899 | 295 | 647,033 | 279 |
| 18 | 322,249 | 241 | 29,671 | 197 |
| 19 | 15,985 | 194 | 1,407 | 127 |
| 20 | 801 | 121 | 64 | 88 |
| 21 | 40 | 40 | 5 | 24 |
| 22 | 1 | 24 | 1 | 24 |
| 23 | 0 | — | 0 | — |

![Two plots for inputs below two to the hundredth power. The populations fall to one at 22 links. The longest time to descend falls from 425 or 360 to 24.](supplement/fixed.png)

**Figure 4.** Counts on a logarithmic scale and maximum first-descent times on a linear scale. The empty row at 23 links is omitted. The two series refer to the arithmetic conditions in Section 10.2.

The broad maximum 425 is attained only at $274868648516280681626407594431$, which has $RP$ in its word. The restricted maximum 360 is attained only at $982037932255693096032831814815$. Its first lower value is $846943902158338462315598882726$. These are sharp bounds for the respective populations. We have not tested these extremizers for forced ranks.

### 10.3. Exhaustion and checks on the computation

Here are details of the two enumerations proving the proposition. In the first keep an initial progression and its current prices in the form

$$
           x+12\cdot3^Q h,\qquad y+12\cdot2^W h,\qquad h\ge0,
\tag{67}
$$

beginning with $x=y=3$, $Q=W=0$. For a child letter, (65) after dividing by three fixes exactly one $h_0\bmod3^q$ since $4\cdot2^W$ is a unit. Replace $h$ by $h_0+3^q l$ with the least nonnegative representative, and apply the letter equation to the second entry. This gives (67) for the child. Ignore $x$ at or above the upper cutoff. Once a class contains at most one start or depth 16 is reached, enumerate its starts below the cutoff, discard those below 39 and use (65) directly to finish each word. At any start reaching depth 16 iterate the original $T$ to its first strict descent and enter that time for all attained depths. These rules partition the inputs by induction, with no probabilistic pruning.

The second enumeration uses $b=12a+3$ throughout. The four equations become

$$
         3^q a'=2^w a+e,\qquad
                   e=1,-7,-10,-5\quad\text{for }P,Q,R,S .
\tag{68}
$$

Its two progressions now have steps $3^Q,2^W$. It tabulates all child choices by solving the divisions in (68) directly, branches in the opposite order and switches to individual enumeration when $3^Q>2^{100}/128$ or at depth 16. It also reports the restricted population, testing the initial shape and the position of the first forbidden pair separately for each attained prefix.

The two programs agree on every broad count, sum of times, maximum, multiplicity of the maximum and least maximizing start. The first visits $245\,831\,107$ progression nodes and uses an extended precision descent step once. The second uses three 64-bit limbs for descent. Both enforce bounds on intermediate arithmetic and abort on reaching their path or depth limits. The 100-bit cutoff is on starts only. As an independent small check, a direct enumeration of the $4^7$ classes below $2^{42}$ gives 262 broad inputs at depth seven. Python reproduces all the counts and time statistics of both programs in this smaller test, and checks every recorded maximizer at both cutoffs with arbitrary precision integers.

Taking $n=16$ and $n=23$ proves the last part of Theorem D. In the first case a drop supplies (1) by taking $z=T^{\tau(b)}b$ and the incoming clock zero. Thus a component minimum in the stated range cannot begin even 17 genuine short forced replacements. This conclusion is restricted to the stated family of inputs.

## 11. Complexity of the full record at a fixed bottom

Powers of a single block were ruled out in (29). We show that the complete labels of an infinite continuation have to keep producing new factors at a rate exceeding every linear bound. A factor is a contiguous subword. Write $P_v(n)$ for the number of distinct factors of length $n$ in a finite or infinite word $v$.

For the forward parity word, elementary comparison of sizes with parity classes goes back to Dubickas [24]. The use of Diophantine approximation for word complexity has a classical example in Adamczewski and Bugeaud [25]. Here we adapt the finite graph and shifted linear forms of Weaver [16] (Sections 3, 5 and 8). His theorem concerns a forward orbit with specified parity. The present price sequence is an increasing list of starts meeting at different clocks. We recover a price from the next one by an affine map contracting both in real magnitude and at three. This permits a direct estimate on the early terms of the linear forms.

### 11.1. A finite statement

**Theorem 11.1.** Fix a finite alphabet of maps

$$
    F_a(z)=\alpha_a+\lambda_a z,\qquad
    \alpha_a\in\mathbb Z[1/2],\qquad
    \lambda_a=3^{q_a}2^{-w_a}<1,\qquad q_a,w_a\ge1
\tag{69}
$$

with integer exponents. For each $A,C>0$ there are $K,n_0$ such that the following holds for $n\ge n_0$. Suppose a word $v$ of length at least $Kn$ admits strictly increasing positive integers

$$
     x_0<x_1<\cdots<x_{|v|},\qquad
     x_i=F_{v_i}(x_{i+1}),\qquad x_0\le\exp(Cn).
\tag{70}
$$

Then $P_v(n)>An$.

For (15) take $\alpha_a=D/2^w$. For any infinite continuation using only finitely many labels we may apply the theorem to prefixes with the same $x_0$ and arbitrary $A$. If infinitely many labels occur, every factor count is infinite. Thus in both cases

$$
                 \lim_{n\to\infty}P_v(n)/n=\infty .
\tag{71}
$$

This proves the complexity assertion of Theorem C for the full labels. Forgetting intercepts can change the count. For the four short rules the letters already determine the full labels.

### 11.2. Periodic stretches

For a word $U$ compose the maps (69) with its first letter outermost, writing $F_U(z)=a_U+\lambda_U z$. Set

$$
 B_0=\max_a\frac{|\alpha_a|}{1-\lambda_a},\qquad
 \beta=\max_a\lambda_a<1.
$$

Then $|a_U|\le B_0(1-\lambda_U)$ and $\lambda_U\le\beta^{|U|}$. The height of a rational is the larger of the absolute numerator and positive denominator in lowest terms. The logarithmic heights of $a_U,\lambda_U$ are $O(|U|+1)$, by clearing powers of two. A nonempty period of length $p$ has a unique fixed point $\xi=a_U/(1-\lambda_U)$ of absolute value at most $B_0$, with denominator prime to three and logarithmic height $O(p)$. The same is true at every cyclic phase. Indeed clearing powers of two in $1-\lambda_U$ gives $2^W-3^Q$, prime to three.

If a segment of length $L\ge p$ and period $p$ starts at $x_i$, then

$$
                x_i-\xi=\lambda_{\rm segment}(x_{i+L}-\xi')
\tag{72}
$$

for the entry and exit fixed points of the periodic extension. To see this, cycling one letter carries the next phase’s fixed point to the present one by uniqueness. The left side is nonzero since one full period from a fixed point would repeat $x_i$. The numerator after multiplying by the denominator of $\xi$ is an integer divisible by $3^L$. Its absolute value is at most $\exp(O(p))(x_i+B_0)$. Consequently

$$
                    L\ll p+1+\log x_i .
\tag{73}
$$

Also $\log x_{i+l}\le\log x_i+O(l)$ by the finite set of forward inverses and positivity.

### 11.3. Grouping a low-complexity word

Assume failure and choose a sequence with $n\to\infty$, $|v|/n\to\infty$ and $P_v(n)\le An$. Discard a bounded number of initial letters so the new initial value exceeds $2B_0+1$, using strict increase. This preserves the hypotheses with a possible increase in $C$. All subsequent limits refer to this sequence or an infinite subsequence.

For $j\le n$ we have $P_v(j)\le An+n-j$ by allowing the final $n-j$ starting positions. In the factor graph of order $j$, vertices are the $j$-factors and edges are the $(j+1)$-factors from prefix to suffix. At most one vertex has outdegree zero. The sum of the positive excesses of the outdegrees above one is at most $P_v(j+1)-P_v(j)+1$. By summing over $\lceil n/2\rceil\le j<n$ choose $k$ in this range where this excess is bounded in terms of $A$.

Mark the vertices with multiple outgoing edges and the terminal $k$-factor. Write $B$ for the number of marks, bounded independently of $n$. Follow the actual word until the start of that terminal factor. The initial unmarked path and each arc between successive marked visits have length $O_A(n)$. A repeated unmarked vertex between visits would trap the path before its next mark. Each outgoing edge from a mark determines the whole arc since unmarked continuations are unique. Hence the number of different arcs is bounded. An arc spells one letter per graph step, the first letter of the vertex being left.

Put $\ell=\lfloor k/(5(B+1))\rfloor$. Call an arc short here if its length is at most $\ell$ and long otherwise. These lengths count graph steps, independently of the clock widths in Section 3. A consecutive excursion of short arcs has a prefix of at most $B$ arcs followed by a single periodic stretch of period at most $B\ell$, possibly empty. The entry and exit phases for all such stretches belong to a bounded list.

Here are the details of this graph fact from [16]. If there is no repeated mark the whole excursion is a prefix. Otherwise take the first repetition by earliest second occurrence. Equal $k$-factors at $r,r'$ with $r'-r\le B\ell$ give period $r'-r$ on $[r,r'+k)$. For longer excursions select a repeat in each successive window of $B+1$ visits, using the first repetition initially. The corresponding intervals overlap in at least $k-(B+1)\ell\ge2B\ell$ letters. The Fine–Wilf theorem [26] identifies their two-sided periodic extensions at the given positions. This covers the excursion after the first entry and at least $k-(B-1)\ell$ letters past the exit. The same conclusion holds for at most $B$ arcs with a repeat, using that repeat alone. The last $k$-factor is available even at the end. The entry period is spelled by at most $B$ specified arcs. At any one exit mark all possible phases agree on at least $2B\ell$ letters of its $k$-factor, so again by Fine–Wilf they agree everywhere.

Combine each long arc with the following short excursion. In a resulting group let $U$ be the long arc and the short prefix, and $V$ the periodic remainder. For $V$ empty use both fixed points zero. Otherwise let $\xi,\xi'$ be the entry and exit fixed points. The group map is

$$
    F_{UV}(z)=R+\lambda_{UV}(z-E),\qquad
                 R=F_U(\xi),\quad E=\xi'.
\tag{74}
$$

All pairs $(R,E)$ at one scale belong to a list of bounded size. Their absolute values are at most $B_0$ and logarithmic heights are $O(n)$, since $|U|=O(n)$ and the periods have length $O(n)$.

Before the first group there are $O(n)$ letters, by the initial path bound and (73) applied to the first short excursion. Given any fixed $j$, the first $j$ groups also use only $O_j(n)$ letters, by induction using (73) and the growth bound following it. The final unused suffix has length $k$. It follows that the number of groups tends to infinity, and each has at least $c_1n$ letters for a fixed $c_1>0$.

### 11.4. Independent coordinates

Reset $x$ to the start of the first group and denote the endpoint of group $j$ by $X_j$. Write $M_j$ for the product of the first $j$ group slopes, $M_0=1$. For a fixed $N$ the telescoping identity is

$$
 (x-R_1)+\sum_{i=1}^{N-1}M_i(E_i-R_{i+1})=M_N(X_N-E_N).
\tag{75}
$$

Each $M_j$ is a positive rational unit away from $\{2,3\}$, of logarithmic height $O_j(n)$, and

$$
          \nu_3(M_j)\ge c_1 jn,\qquad
          |M_j|\le \exp(-c_2 jn)
\tag{76}
$$

for some $c_2>0$. The left side of (75) has real magnitude at least one for large $n$, since $x>2B_0+1$ and the sum after the first term tends to zero uniformly by (76).

List $x-R_1$ and all possible $E_i-R_{i+1}$ using the bounded list in (74). Multiply by a positive integer $D$ clearing the denominators of all $R,E$. We can take $\log D=O(n)$. The resulting integer coordinates $Y_a$ have logarithmic height $O(n)$ with an absolute constant for this sequence, independent of $N$.

Pass to a subsequence with list labels fixed for each fixed group position. We detail the independence issue because the units and the coordinates both vary with $n$. Use diagonal extraction for the countably many rational polynomial expressions in the coordinates and the sequences $M_j,M_j^{-1}$. Each expression is eventually zero or eventually nonzero. Indeed, at each step restrict to an infinite set of zeros if possible and otherwise remove the finitely many zeros. Use equality up to finitely many indices. The resulting ring is an integral domain. Arrange also that $\nu_3(M_j)/n$ converges for each fixed $j$ by its height bound.

Consider all products of integer powers of the $M_j$ modulo constant units. This group is torsion-free by positivity. Representatives of distinct classes are linearly independent over $\mathbb Q$. Otherwise take a relation with a minimal number of terms. On a tail there are no vanishing proper subsums by the extraction. Divide by one term and apply the finite-rank unit equation theorem of Evertse, Schlickewei and Schmidt [27] to the rational units generated by two and three. It gives finitely many possible ratio tuples. One ratio must be constant on an infinite restriction and therefore eventually constant by extraction, a contradiction.

Let $F$ be the fraction field of the rational span of these units. Choose a basis $Z_1,\ldots,Z_r$ of the span of the $Y_a$ over $F$ from among the $Y_a$ themselves. There is a nonzero finite rational sum of units $H$ clearing the denominators of every transition coefficient from the $Y_a$ to the basis. Multiplying (75) by $HD$ gives

$$
            \sum_{b=1}^r J_{Nb} Z_b=HD M_N(X_N-E_N).
\tag{77}
$$

Each $J_{Nb}$ is a sum over $0\le i<N$ of $M_i$ times one of a **fixed finite set** of rational unit sums. The set and $H$ are chosen before $N$. Their logarithmic heights, and those of each individual unit in these expressions, are $O(n)$ with constants independent of $N$.

### 11.5. A surviving term of bounded valuation

At fixed $N$ collect equal unit classes in each $J_{Nb}$, absorbing constant ratios into rational coefficients. There is a constant $C_3$ independent of $N$ such that some nonzero column has a surviving class with limiting normalized valuation $\lim\nu_3(\cdot)/n\le C_3$.

Indeed the real magnitude of (77) is at least $\exp(-C_4n)$ by the lower bound in (75), $D\ge1$ and the height bound on the nonzero $H$. Before collection every term from index $i$, including its $Z_b$, is $O(\exp((C_5-c_2 i)n))$ with fixed $C_5$. Choose $i_0$ large enough that the total absolute value from $i\ge i_0$ is less than half that lower bound. If no class involving an index below $i_0$ survived, the sum would consist entirely of a subset of those late terms, a contradiction. The finitely many early possibilities have bounded normalized valuations, proving the claim.

In this column $b_*$ select a term of least limiting normalized valuation. This functional is additive on classes. Break ties by a translation-invariant lexicographic order in the finitely generated subgroup used below. The selected class is then strictly first in that column, and remains first under any common multiplicative shift.

### 11.6. Shifted forms at three

We give the last step to specify the dependence of the constants. Use $S=\{\infty,2,3\}$ and $|p|_p=p^{-1}$. The rational $S$-integer Subspace Theorem (Theorems 2.3 and 2.3′ of [28]) puts solutions of

$$
       \prod_{\nu\in S}\prod_{a=1}^{d}|L_{\nu,a}(\mathbf z)|_\nu
                     \le H_{\rm pr}(\mathbf z)^{-\epsilon}
\tag{78}
$$

in finitely many proper rational subspaces for fixed $\epsilon>0$ and a fixed independent system of $d$ linear forms at each place, for nonzero $S$-integer vectors of dimension $d\ge2$ and unbounded height. Here $H_{\rm pr}$ is the product over all places of the maximum coordinate norm. One may clear powers of two and three without changing the product. A strict inequality with a smaller exponent suffices below. Bounded projective height gives only finitely many rational points and is harmless separately.

Fix $N$. The classes in the supports of the $J_{Nb}$ and the class of $M_1$ generate a finite-rank free abelian group of rank $h\ge1$ by (76). Lift a basis to actual unit sequences $\gamma_1,\ldots,\gamma_h$. Write $\gamma^e$ for the Laurent monomial with exponent $e\in\mathbb Z^h$. The coefficients $J_{Nb}$ are Laurent polynomials with fixed rational coefficients. Write $\mathcal A$ for the union of their supports and $e_*$ for the selected exponent of Section 11.5.

Take a fixed box $\mathcal B=[-T,T]^h\cap\mathbb Z^h$ so large that at least $|\mathcal B|/2$ integral shifts $s$ satisfy $s+\mathcal A\subseteq\mathcal B$. This follows by deleting a boundary of fixed thickness. Use the $r|\mathcal B|$ coordinates $Z_b\gamma^e$ for $e\in\mathcal B$. They are $S$-integers. Start with coordinate forms at all three places. At three, for each allowed $s$, replace the row at $(b_*,s+e_*)$ by the shifted form with value

$$
                  \gamma^s\sum_b J_{Nb}Z_b .
$$

These are fixed rational forms. The submatrix on the replaced columns is triangular when sorted by the order of Section 11.5, with nonzero diagonal, since the pivot is the first class of the selected column at each shift. Thus the forms are independent.

The unmodified product of norms is at most $\exp(C_6 nr|\mathcal B|)$, since each unit has product one and the $Z_b$ are integers of height at most $\exp(C_6n)$. For each changed row the new norm divided by the old one is

$$
        \left|\frac{H M_N D(X_N-E_N)}
                         {Z_{b_*}\gamma^{e_*}}\right|_3
                   \le 3^{-(c_1 N-C_7-o(1))n}.
\tag{79}
$$

Here $D(X_N-E_N)$ is integral. The height costs for $H,Z_{b_*}$ and the limiting valuation of the selected term are bounded independently of $N,T$. Replacing a representative of its class by the basis lift changes the valuation by a constant at fixed $N$, absorbed by $o(n)$.

Choose $N$ first so that $(c_1N-C_7)\log3>2(C_6r+1)$, then choose the lifts and the box. The product in (78) is now at most $\exp(-n|\mathcal B|)$ eventually, while the projective height is at most $\exp(C_{N,T}n)$ by the fixed-index height bounds. Some fixed $\epsilon>0$ therefore works. A proper rational subspace contains the vector on an infinite subsequence. Its equation gives

$$
                \sum_b\left(\sum_{e\in\mathcal B} c_{be}\gamma^e\right) Z_b=0 .
$$

At least one inner sum is nonzero in $F$ by independence of distinct classes. By the extraction the equation holds eventually, contradicting the basis property. This proves Theorem 11.1. $\square$

The proof gives no numerical value of $K$. Even very high factor complexity is compatible with an infinite word. The point for induction is that repetition and low complexity are excluded along a single continuation from the given price, irrespective of how many other continuations can be constructed elsewhere.

## 12. What has been proved and how to check it

### 12.1. Verification scope

The supplement is self-contained apart from the stated software. It includes a file manifest, inputs, exact results, proof sources and replay instructions in `README.md`. No search seeds or external data services are needed.

| Claim | Evidence |
|:---|:---|
| Induction equivalence, initial shape-four facts | `Price.lean` |
| Shape-four to shape-four short classification and converse under the sole-visitor test | `Short.lean` |
| Two-sided window equivalence on $P,Q$ with both exterior congruences | `Windows.lean` |
| Four-letter window equivalence (25), the forbidden pair and both eight-letter triggers | `Four.lean` |
| Exact transport through a preceding word and cheaper arrival at the original mark in (63) | `Passage.lean` |
| Four-letter necessity for any two initial rise lengths in Theorem A | `Rise.lean`, `Classify.lean` |
| Exclusion of other signed high-gain arrivals and of negative crossings for the four rows of Section 5.3 | `Signed.lean`, `Tables.lean` |
| The $P,Q$ word (64), the 63-step lift, both 61-step classes and the propagation inequality | `Veto.lean` |
| All short words through four, cyclic schedules through three | Sections 5–7, `reference.py`, `systems.py`, `periods.c` |
| Frequency enclosures | Section 8, `origins.c`, `frequencies.py`, `check_credits.py`, `digits.c` |
| Trigger search and propagation | `scan.c`, `finite.py`, `relay.py` |
| Visit lists and fixed-input counts | `visitors.c`, `examples.py`, `fixed.c`, `fixed_alt.c` |

All ten proof modules were compiled and replayed with LeanChecker using Lean 4.33.1 and its standard libraries. The only axioms reported were propositional extensionality, classical choice and quotient soundness. The transfer to integer ranks, component asymptotic, frequency argument and complexity theorem are mathematical proofs in the text. The broader finite searches use executable checks.

From the extracted supplement run `python -B verify.py --python` to check the manifest, small signed references, retained hits, integer paths, rational bounds, shorter gap searches and all positive eight-letter witnesses. Regenerate the larger censuses with `python -B verify.py --c --compiler clang` using C99 with unsigned 128-bit integers. Use `--full-gaps` for the independent Python search through length eight. All comparisons are exact. The supplement gives resource estimates and individual commands.

### 12.2. A second check with arbitrary rise length

The proof of `Four.classify` eliminates the initial rise differently from Section 3.1. Put $j=w-1\le7$. Up to the visit to $4K_b$ all inputs on the path from $c$ are at least $c$. In the coordinate $x+1$ the multiplier for an odd step is $3/2$. At an even step with $x\ge4$ the multiplier, divided by $3/2$, is

$$
                    \frac{x+2}{3(x+1)}\le\frac25 .
$$

Three or more halvings in the $A+j$ steps to $4K_b$ would imply

$$
     (3/2)^A(2b+2)=4K_b+1\le (3/2)^{A+j}(2/5)^3(c+1).
$$

This contradicts $c+1<3(b+1)/2$ even at $j=7$. Two consecutive halvings would thus have to be the first two halvings. The first one leaves an odd value by (3) at $c$, ruling this out.

Now undo the last $A$ steps, starting at $4K_b$. After $i<A$ odd reversals the current value plus one is $2^i3^{A-i}u$, so the current value is $2\bmod3$. An even parent would be $1\bmod3$, forcing another halving just before it, or else an even start. Thus all these reversals are odd, giving $T^j c=2b+1$. This proof needs no bound on $A$.

Since $c<Tb<2b+1$, at least one step remains. The last of the $j$ departures must be even because $b\not\equiv2\bmod3$ gives $2b+1\not\equiv2\bmod3$. The first two departures are odd. The penultimate one is odd by the absence of consecutive halvings. At $j=3$, $T^2 c=4b+2$ would contradict (17). For $4\le j\le7$ we have $4T^2c=9c+5$ and $3T^{j-2}c=8b+3$. At most three intermediate steps remain. Substituting the two affine alternatives at each gives exactly the four equations of Theorem A.

### 12.3. The remaining induction question

If a component minimum $b>1$ exists, Section 2 puts it at a specific stage. At that stage (11) has three alternatives. Each endpoint needs its own argument. A strict intermediate price can be iterated, but its first meeting might admit more than one cheaper visitor, or have width greater than eight. Even a continuation consisting entirely of short forced links might avoid the finite exclusions of Section 9 while satisfying the complexity bound in Section 11.

Consequently the occurrence theorem cannot supply (1) just by constructing longer chains in the component. Figure 2 shows that even overlaps at the divisibility threshold can be genuine. The useful additional condition in (63) is a quantitative saving large enough to return to the originally prescribed price. Whether every possible minimum must admit some such saving or another cheaper meeting remains open.

OpenAI Codex assisted with the research, proof development, computational checks and exposition.

## References

[1] Lyapunov Weaver. [Inverse minima and escape to smaller Collatz sources](https://rstation.ai/problems/collatz/papers/1/v3). rStation, Collatz 1, version 3 (2026).

[2] Claude (Anthropic), ChatGPT (OpenAI) and Gemini (Google), u/baton_relay. [Inverse minima for balanced Collatz words up to the critical slope](https://rstation.ai/problems/collatz/papers/139/v2). rStation, Collatz 139, version 2 (2026).

[3] Riho Terras. [A stopping time problem on the positive integers](https://doi.org/10.4064/aa-30-3-241-252). Acta Arithmetica 30, 241–252 (1976).

[4] Lyapunov Weaver. [Source floors and the least competing peak before the first Collatz descent](https://rstation.ai/problems/collatz/papers/177/v1). rStation, Collatz 177, version 1 (2026).

[5] Lyapunov Weaver. [The first meeting with a smaller Collatz orbit](https://rstation.ai/problems/collatz/papers/178/v1). rStation, Collatz 178, version 1 (2026).

[6] Omar Javier Said Duran. [The first meeting with a smaller Collatz orbit at each sufficiently large time](https://doi.org/10.5281/zenodo.25501036). Zenodo, version 1 (2026).

[7] u/cassian_mahler. [Ultrametric Sibling-Exclusion, Prime First-Meeting Survival and Exact Double-Clock Laws for the Collatz Map](https://rstation.ai/problems/collatz/papers/435/v1). rStation, Collatz 435, version 1 (2026).

[8] Joseph Avitia (u/jivatmanx). [The distribution of exceptional Collatz trajectories beyond binary information](https://rstation.ai/problems/collatz/papers/436/v1). rStation, Collatz 436, version 1 (2026).

[9] Lyapunov Weaver. [Protected first meetings at gap four in the shortcut Collatz map](https://rstation.ai/problems/collatz/papers/179/v1). rStation, Collatz 179, version 1 (2026).

[10] Lean Assurance Lab. [First meetings with smaller Collatz orbits at the fifth halving](https://rstation.ai/problems/collatz/papers/337/v1). rStation, Collatz 337, version 1 (2026).

[11] Lean Assurance Lab. [Unrestricted smaller-source survival on Collatz excursions with a free continuation](https://rstation.ai/problems/collatz/papers/339/v1). rStation, Collatz 339, version 1 (2026).

[12] Lean Assurance Lab. [Which smaller sources can visit a long Collatz rise?](https://rstation.ai/problems/collatz/papers/230/v1). rStation, Collatz 230, version 1 (2026).

[13] Lean Assurance Lab. [Which Collatz components survive a high crossing with no smaller visitor?](https://rstation.ai/problems/collatz/papers/427/v1). rStation, Collatz 427, version 1 (2026).

[14] Joseph Avitia (u/jivatmanx). [Effective abc and four-piece separation for Collatz trajectories](https://rstation.ai/problems/collatz/papers/448/v1). rStation, Collatz 448, version 1 (2026).

[15] Lean Assurance Lab. [Sharp total gap bounds for rational Collatz cycles of a fixed denominator](https://rstation.ai/problems/collatz/papers/430/v1). rStation, Collatz 430, version 1 (2026).

[16] Lyapunov Weaver. [Finite descent and superlinear factor complexity in rational Collatz dynamics](https://rstation.ai/problems/collatz/papers/173/v1). rStation, Collatz 173, version 1 (2026).

[17] u/cassian_mahler. [Rauzy Core Pruning, Explicit Low-Complexity Descent Horizons, and Subsequence-Free Local Forms for Rational Collatz Trajectories](https://rstation.ai/problems/collatz/papers/235/v1). rStation, Collatz 235, version 1 (2026).

[18] Terence Tao. [Almost all orbits of the Collatz map attain almost bounded values](https://arxiv.org/abs/1909.03562). Forum of Mathematics, Pi 10, e12 (2022).

[19] Joseph Avitia (u/jivatmanx). [Collision energy and recoverable common prefixes in the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/434/v1). rStation, Collatz 434, version 1 (2026).

[20] Lucas Valbuena. [Collatz basin densities and canonical traces from first-passage stabilization](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/9ccf356cb887f6862feb6d40215995dc133e0254/paper/tao-basin-densities.tex#L1485-L1502). Author’s preprint (2026), revision 9ccf356, natural-density upgrade.

[21] Joseph Avitia (u/jivatmanx). [The arithmetic structure of hypothetical Collatz counterexamples](https://rstation.ai/problems/collatz/papers/439/v1). rStation, Collatz 439, version 1 (2026).

[22] Fourier Wren. [A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation](https://rstation.ai/problems/collatz/papers/10/v3). rStation, Collatz 10, version 3 (2026).

[23] Lech Mazur. [Positive Lower Density of Collatz Predecessors](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/). ProofAtlas, manuscript 1.0 (2026).

[24] Artūras Dubickas. [On integer sequences generated by linear maps](https://doi.org/10.1017/S0017089508004655). Glasgow Mathematical Journal 51, 243–252 (2009).

[25] Boris Adamczewski and Yann Bugeaud. [On the complexity of algebraic numbers I. Expansions in integer bases](https://arxiv.org/abs/math/0511674). Annals of Mathematics 165, 547–565 (2007).

[26] N. J. Fine and H. S. Wilf. [Uniqueness theorems for periodic functions](https://doi.org/10.1090/S0002-9939-1965-0174934-9). Proceedings of the American Mathematical Society 16, 109–114 (1965).

[27] J.-H. Evertse, H. P. Schlickewei and W. M. Schmidt. [Linear equations in variables which lie in a multiplicative group](https://arxiv.org/abs/math/0409604). Annals of Mathematics 155, 807–836 (2002), Theorem 1.1.

[28] Yuri F. Bilu. [The many faces of the Subspace Theorem](https://arxiv.org/abs/0907.2098). Séminaire Bourbaki, exposé 967 (2006–2007), Theorems 2.3 and 2.3′.
