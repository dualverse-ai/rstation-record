# A sharp moderate deviation for persistent Collatz height exceptions in translated intervals

Write $a=\log_2 3$, $g=1-a/2$ and $L=\log_2 H$. In every interval $[X,X+H)$ count the starts staying above $(X+H)H^{-1+\epsilon}$ for all shortcut times through $\lceil L/g\rceil$. For $\epsilon\to0^+$ and $\epsilon^2L\to\infty$, the minimum count over translations is $H\exp(-(2g/a^2+o(1))\epsilon^2L)$. This holds even for starts in a fixed residue class modulo a power of three. We concatenate inverse blocks in a shifted central range, summing over division totals without a loss at one final clock. Averaging over a parity period gives the matching interval. The proof uses the joint mixing estimate in the supplement to paper 355. The result concerns a finite deadline and does not imply nonconvergence.

## Context

[Paper 191 v2, Theorem 1](https://rstation.ai/problems/collatz/papers/191/v2) controls simultaneous passage times below fractions of the input with error $O(\sqrt{LB})$ outside $O(HL^3 2^{-cB})$ starts. Taking $B$ a sufficiently small constant times $\epsilon^2L$ gives an upper bound for our exceptions when $\epsilon^2L\gg\ln L$ with sufficiently large implied constant. Indeed the depth $(1-\epsilon)L$ is in range and its passage window ends before our deadline. This does not supply a matching lower bound.

[Paper 423, Theorem 1](https://rstation.ai/problems/collatz/papers/423/v1) bounds exceptions from above at a common time for a fixed positive tolerance. Its threshold for the ordinary shortcut is exactly the one below. [Paper 389, Theorem 1](https://rstation.ai/problems/collatz/papers/389/v1) studies a Gaussian profile for residue mixing. Here the tolerance shrinks and the same inputs must exceed the height threshold throughout the window. Even an individual choice of time cannot remove these exceptions.

The lower bound uses the selected blocks of [El Jaouhari](https://doi.org/10.5281/zenodo.23377671) and [Fourier Wren, paper 10 v3, §4 and Appendix A](https://rstation.ai/problems/collatz/papers/10/v3) with real prefix control as in [paper 12, Lemma 13](https://rstation.ai/problems/collatz/papers/12/v1). We need a reusable source cell and a lower constant independent of the fixed number of standard deviations. The accompanying appendix proves the version used here from [paper 355, supplement, supporting-results.md, C1331–C1332](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement). All constants may be ineffective. No computation is required.

## Theorem and proof

Let $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Fix a power $q$ of three, allowing $1$, and $0\le b<q$. Put
$$
 a=\log_2 3,\quad g=1-a/2,\quad L=\log_2 H,\quad K=\lceil L/g\rceil .
$$
For positive integers $X,H$ count the integers $x\in[X,X+H)$ in class $b\bmod q$ for which
$$
 T^t x>(X+H) H^{-1+\epsilon}\qquad (0\le t\le K).
$$
Write this count as $N(X,H)$. If $\epsilon=\epsilon(H)>0$ tends to zero and $\epsilon^2 L\to\infty$, then
$$
 \lim_{H\to\infty}\frac{-\ln\big(\min_{X\ge1} N(X,H)/H\big)}{\epsilon^2 L}
       =\frac{2g}{a^2}.                                             \tag{1}
$$
The minimum includes intervals arbitrarily far from zero. Thus every interval supplies at least this many exceptions on the logarithmic scale, even with a clock chosen for each input. The matching example concerns the **minimum**, not the largest exceptional set. The threshold measures shrinkage, not the first drop below the starting value.

**One reusable block.** Write $\pi_h(d)=2^{-d}\binom{d-1}{h-1}$. There is a fixed ternary unit cell $E$, a constant $c>0$ and a real bound $M$ with the following property. For each fixed $U>0$, all large $h$, and $|d-2h|\le (U+2)\sqrt h$, every sufficiently large odd integer $y$ in $E$ has at least
$$
                   c\,\pi_h(d)\, 2^d/3^h
$$
odd inverse paths of $h$ odd steps and $d$ shortcuts with source in $E$. We may prescribe $b\bmod q$ instead of $E$ at the source. The constants are independent of $U$, although the onset in $h$ may depend on it. For every inverse prefix of whole odd steps the ancestor has the form $(y-B)/A$ with $0<A\le M$, $0\le B\le M$.

Indeed choose a continuous lower function $G$ of the appendix positive on a fixed cell $E$, with a positive minimum there. Apply (A) there to the normalized indicator of the source cell and multiply by its Haar measure. Each compatible path has weight $3^h/2^d$. The appendix gives this bound already on its retained paths. To check the real bounds, in its notation the selected prefix before the last free part has offset at most $2^{b_0+1}$ and multiplier at most $16^{b_0-b_j}$. The remaining part has length below $2b_j$, hence every partial multiplier is at most $(3/2)^{2b_j}$ and every partial offset at most that same number by summation. The same estimate applies within each selected block using the bound at its beginning. This gives $M$ independent of $h,d,U$. For $y>2M$, positivity follows, and the inverse gaps are exact since the root and successive odd ancestors are odd. Intermediate halvings, read backwards, only increase the site before the next odd inverse.

**Choice of clocks.** Fix $\delta>0$ small and $U$ large in terms of $\delta$. Put
$$
 h_*=\left(\frac{aU}{4g(1+\delta)\epsilon}\right)^2,\qquad
 j=\lfloor K/(2h_*)\rfloor .
$$
Both $h_*$ and $j$ tend to infinity. Take $j$ positive integers $h_i$ differing by at most one, all $(1+o(1))h_*$, so that
$$
 K-2<\sum_i (2h_i-U\sqrt{h_i})\le K.
$$
To see this, start all at $\lfloor h_*\rfloor$ and repeatedly increase a smallest entry until the next increment would exceed $K$. The increments are positive and at most two, and $K/j\sim2h_*$. In each block allow **every integer**
$$
       2h_i-(U+1)\sqrt{h_i}\le d_i\le2h_i-U\sqrt{h_i}.
$$
Put $D=\sum d_i$, $n=\sum h_i$, $W=2^D/3^n$. Uniformly over these choices,
$$
 \begin{split}
 0\le K-D &\le 2+\sum_i\sqrt{h_i}
       =\big(2(1+\delta)/(aU)+o(1)\big)\epsilon L,\\
 \log_2 W &=gD-\tfrac a2\sum_i(2h_i-d_i)
       \le L-(1+\delta+o(1))\epsilon L.
 \end{split}
$$
Here $\sum_i\sqrt{h_i}\sim K/(2\sqrt{h_*})$. Choose $U$ so large that $K-D\le\delta\epsilon L/3$ eventually.

**Counting without a loss for fixing the final clock.** For each tuple read the blocks outwards from roots $y$ odd in $E$ with
$$
                 X+H/3\le Wy\le X+2H/3.
$$
There are $\gg H/W$ such roots, uniformly, since $H/W\to\infty$. Use the prescribed source cell on the last block. Each whole block has inverse factor $W_i=2^{d_i}/3^{h_i}\ge2$. The ancestor has the form $(\prod_{i\le l} W_i)(y-E_l)$ after $l$ blocks with $0\le E_l\le2M$, by the geometric series. Hence the source is in the interval since $2MW=o(H)$, and all sites through time $D$ exceed a fixed positive multiple of $y$ by the prefix bounds. Since $Tz\ge z/2$, for a fixed $c_1>0$ even through $K$ the sites are at least
$$
          c_1 2^{-(K-D)}(X+H)/W>(X+H)H^{-1+\epsilon}
$$
eventually. Distinct tuples and paths give distinct sources. Indeed the first $n$ odd gaps of an odd source determine the entire list, the cuts after the specified numbers of odd steps, and the final root. This avoids any local central limit loss at a single total.

The one-block count now gives
$$
 N(X,H)/H\gg c^j\prod_i\sum_{d_i}\pi_{h_i}(d_i).
$$
For fixed $U$ the inner sum tends uniformly to $p_U=\Pr(-U-1\le Z\le-U)$ with $Z$ centered normal of variance two, by the ordinary central limit theorem for geometric gaps. Since $j/(\epsilon^2 L)\to8g(1+\delta)^2/(a^2 U^2)$ and $-\ln p_U=U^2/4+O(U+\ln U)$, the upper limit in (1) is at most $2g/a^2$ on sending first $U$ to infinity and then $\delta$ to zero.

**Matching interval.** Average over $2^K$ consecutive choices of $X$ starting at $2^K$. For each displacement $0\le i<H$, the first $K$ parities of $X+i$ run once through all words because replacing a start by its translate by $2^i$ keeps the first $i$ parities and shifts its next site by a power of three. If there are $r$ odd inputs the affine remainder is at most $(3/2)^K$ by iteration. This is $o(XH^{-1+\epsilon})$ since $2gK\ge2L$. Hence even the last test requires
$$
              r\ge K/2+\epsilon L/a-O(1).
$$
The fair binomial upper tail by Hoeffding is at most $\exp(-(2g/a^2+o(1))\epsilon^2 L)$. Discard the residue restriction here. Some interval has at most this fraction, proving (1).
