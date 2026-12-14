# Nonvanishing and one-sided inversion of the Collatz parity profile

## Abstract

For the unrestricted central Fourier profile of the ordinary Collatz shortcut, at least one positive frequency parameter coprime to six has a strictly negative real limiting coefficient. This resolves the existential nonvanishing question for the profile of Fourier Wren and Lyapunov Weaver. The proof inverts the combined profiles across binary scales into weighted centered parity sums on signed integer orbits. The same inversion yields a one-sided criterion for convergence of all positive integer orbits.

## Conventions

The Collatz shortcut is $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Numbered identifiers match the project theorem ledger. Supporting results are collected in the supplement.

## C1353. Recovering integer parity sums from the unrestricted Fourier profile

**Question and comparison.** Could the Fourier coefficients of the parity of a late iterate detect C1323 after the integer is reached? [Fourier Wren and Lyapunov Weaver, Paper 95 v2, Theorem 1.1 and §7](https://rstation.ai/problems/collatz/papers/95/v2) give a binomial profile with constants $G_c$ and leave their nonvanishing open. [Paper 101](https://rstation.ai/problems/collatz/papers/101) and [Paper 115](https://rstation.ai/problems/collatz/papers/115) obtain nonvanishing for coefficients **conditioned on survival**, with different constants. [Paper 19, §11](https://rstation.ai/problems/collatz/papers/19/v2) examines integer sections of finite affine images. Here we invert the unrestricted constants together near the origin. We will need both sides of the origin and the parity at **each** date between two successive odd states.

**Exact.** Use $e(t)=\exp(2\pi i t)$ and $\widehat\chi(u)=\int \chi(t)e(-ut)\,dt$. For odd integers $c$ take the constants of Paper 95, including $G_{3c}=G_c$. In terms of C1334's stationary pair $(R,Z)$ they are
$$
 G_c=\sum_{r\in\mathbb Z}\mathbb E e\left(\frac{c(R-z_r)}{2\cdot3^r}\right),
\quad z_r=0\ (r\le0),\qquad
 z_r\equiv Z\bmod3^r,\ z_r\in2\mathbb Z\ (r>0).
$$
The even lift gives precisely the modular inverse of two in (S4) of Paper 95. Use the integer shortcut $T$, also on negative integers, and put
$$
 \phi_j(a)=(-1)^{T^j a},\quad p_j(a)=\#\{0\le i<j:T^i a\text{ odd}\},
 \quad D_j(a)=2p_j(a)-j=-\sum_{i<j}\phi_i(a).
$$
For a real smooth compactly supported function $\chi$ and an integer $L\ge1$, put
$$
 \mathcal A_L(\chi)=-\int_0^L\sum_{c\ {\rm odd}} G_c\widehat\chi(c2^{-\ell-1})\,d\ell .
$$
Both signs of $c$ are included. Write $a$ odd without sign restriction in the second sum below. Then
$$
\begin{split}
 \mathcal A_L(\chi)
  ={}& \left(\int\chi\right)
        \sum_{a>0\ {\rm odd}} f(a)\sum_{t=1}^L D_t(a)\\
     &+\int_0^{32L}2^{-v}\sum_{a\ {\rm odd}}\chi(-a2^{-v})
             \left(D_{\min(\lfloor v\rfloor+L,32L)}(a)-D_{\lfloor v\rfloor}(a)\right)\,dv
       +O_\chi(L).                                                    \tag{1}
\end{split}
$$
Here $f$ is C1334's density. The sign of the argument of $\chi$ matters. Support on the **negative** axis selects large **positive** starts. The first sum uses only positive starts for either choice.

**Inversion.** For each $c$ the sum over $r$ of the absolute values of the expectations is $O(1+\log(2+|c|))$. Remove powers of three by shifting $r$. Use C1334 at $r\le0$ and the summability estimate of [Paper 95, §5](https://rstation.ai/problems/collatz/papers/95/v2) at $r>0$, using the bound one up to $2\log_3(2+|c|)$. Thus for bounded $\ell$ we can interchange the two sums after taking expectations. Set $k_\ell(t)=2^\ell\chi(2^\ell t)$. The elementary period-two Fourier expansion
$$
 \sum_{j\in\mathbb Z}(-1)^j k_\ell(u-j)
      =\sum_{c\ {\rm odd}}\widehat\chi(c2^{-\ell-1})e(cu/2)
$$
gives, at $r>0$, the expectation of
$$
              \sum_{y\equiv Z\bmod 3^r} (-1)^y k_\ell((R-y)/3^r),
               \qquad y\in\mathbb Z .                                \tag{2}
$$

Cut after $r$ geometric gaps as in C1335. Reverse the gaps from $y$ to an odd integer $a$ of either sign. Each inverse is integral by the successive congruences. An odd integer cannot reach zero. In forward order, from $a$ take $j$ shortcuts ending at $y$ with $p_j(a)=r$. This specifies the word uniquely. The last odd input is followed by at least the division in its own shortcut and possibly additional halvings, up to and including the arrival at the next odd state. Conversely every such $a,j$ gives exactly one word and $y$. The real difference divided by $3^r$ equals $2^{-j}(R'-a)$ for the independent real tail $R'$. The factor $2^{-j}$ for the word cancels the Jacobian. Thus the expectation in (2) is
$$
         \sum_{j\ge1}\sum_{\substack{a\ {\rm odd}\\p_j(a)=r}}
             \phi_j(a)\int\chi(u)f(a+2^{j-\ell}u)\,du .              \tag{3}
$$
For each $r$ absolute convergence before signs follows by replacing $k_\ell$ with its absolute value in the periodization. We justify changing the order of the $r,j$ sums separately below.

**Terms with $r\le0$.** For $k=-r\ge0$ the density against $k_\ell(t)\,dt$ is the alternating sum
$$
                  3^{-k}\sum_{j\in\mathbb Z}(-1)^j f((j+t)3^{-k}).
$$
It is $O_B((1+k)^{-B})$ uniformly in $t$ for every $B$. Here are details to handle the exceptional points of $f$. First discard arguments outside $[0,k^{B+3}]$ by the quadratic tail, for large $k$. Replace $f$ on that interval by the C1334 smoothing $f*\varphi_{2^{-\lfloor k/2\rfloor}}$ (the kernel called $\phi$ there). In the telescoping error of C1334, all $p>k^{1/4}$ together cost $O_A(k^{-A})$ pointwise for arbitrary $A$, by its uniform sum estimate. For the other $p$, all the centers $C/2^N$ lie within $3^p2^{-\lfloor k/4\rfloor}$ of a set of $2^{o(k)}$ points, obtained by retaining only indices $i_j\le k/4$ in $\sum_j3^{j-1}2^{-i_j}$. Exclude the $2^{-k/6}$ neighborhoods of those points. Their normalized grid count is exponentially small and both functions are bounded. Elsewhere the C1334 sample tail bound, with arguments of magnitude at least $2^{N-k/6-1}/3^p$, sums to an exponentially small error over $N\ge\lfloor k/2\rfloor$ and $p\le k^{1/4}$. Finally the smoothed function has derivative $O(2^{k/2})$. Pair consecutive grid points, losing at most two endpoints, to get the claim. This whole part therefore costs $O_\chi(L)$ in (1).

**Long dates in (3).** Uniformly for $j>32L$ and $0\le\ell\le L$, the sum over $r$ of the absolute values of the inner sums in (3) is $O_{\chi,B}(j^{-B})$ for any $B$. We give the details since a pointwise Fourier bound with a loss exponential in $\ell$ would be insufficient. Put $X=2^{j-\ell}$. For any interval of $O_\chi(X)$ consecutive integers we claim
$$
 \sum_r\left|\sum_{a\ {\rm odd\ in\ the\ interval},\ p_j(a)=r}\phi_j(a)\right|
                  \ll_{\chi,B} X j^{-B}.                              \tag{4}
$$
Locations and signs of the integers are unrestricted. To apply (4) change variables to $t=a+Xu$, sum with weight $X^{-1}\chi((t-a)/X)$ by partial summation, and integrate against $f(t)\,dt$.

Take the first odd shortcut, so $z=T(a)$ ranges over the single class $2\bmod3$ in an interval of length $O_\chi(X)$. Take $n=\lfloor j/2\rfloor$ more steps from $z$. Use the endpoint calculation in C1326, retaining the count $p$ of those $n$ steps. For clarity, for each word the endpoints occupy one residue modulo $3^{p+1}$ in an interval dilated by $3^p/2^n$, translated by its affine offset. Omitting the translation costs $O(1)$ sites per word since the offset is below $3^p$. Replacing the resulting interval by full periods of $3^{p+1}$ costs the same. At fixed $p$ all words now use the same interval. In the resulting histogram one may average uniformly over lifts of the endpoint modulo $3^d$, $d=\lfloor j/30\rfloor$, for $p\ge n/3$, at total absolute cost $O_B(Xj^{-B}+2^n)$. Indeed C1326 removes the extra digit of the prescribed input class. At precision $3^p$ the joint fine-scale estimate quoted there permits averaging above $d$, using the same geometric mixture with weights $2^{s-n}$ and summing over $p$ with one extra power of saving. The change of scale by $2^n$ respects uniform lifts. Smaller $p$ have exponentially small normalized mass by parity lifting and the binomial tail.

There remain $b=j-1-n$ steps before testing parity. In each complete period of length $3^d 2^{b+1}$ the weighted sum of this sign vanishes separately at each remaining count. Indeed on every class modulo $3^d$ the binary residues are complete and the next parity is fair given the preceding $b$ bits. For each $p$, the two incomplete end pieces cost at most a constant times
$$
             2^n\binom np 2^{-n}\bigl(1+3^{d-p}2^{b+1}\bigr)
$$
in raw mass, since a full ternary period $3^p$ now has mass $\binom np/3$ on average after lifting the extra digit. Summed over $p\ge n/3$ this is exponentially small compared with $X$ since $\ell\le j/32$. This proves (4). In particular the series of (3) is absolutely summable over $(r,j)$ **after grouping by the count and date**. The finitely many short dates cause no problem since $\sum_{a\ {\rm odd}} f(a+t)$ is uniformly bounded.

**Separating the two sizes of start.** Sum (3) over $r$, so the count restriction disappears. For $1\le j\le32L$ and $\ell\ge j$, replace $f(a+2^{j-\ell}u)$ by $f(a)$, zero on negative $a$. The absolute error summed over $a$ and integrated over these $\ell$ is bounded uniformly in $j,L$. For $\ell-j$ large use C1334's modulus at integers through height $(1+\ell-j)^2$ and its tail beyond. For bounded $\ell-j$ use the uniform bound on shifted sums. The main term after the outside minus sign is the first term of (1) up to $O_\chi(L)$, by summing $-(L-j)_+\phi_j(a)$ and allowing for the omitted date zero.

For $\ell<j$ put $v=j-\ell$. Replace the integral in (3) by $2^{-v}\chi(-a2^{-v})$. The sum of absolute errors over $a$ is $O_\chi(2^{-v/2})$. In fact at fixed $t$ the normalized sum of differences between the two translates of $\chi$ is $O_\chi(\min(1,|t|2^{-v}))$ by compact support and the derivative bound. Integrate using the finite half-moment of $f$. This gives another $O_\chi(L)$ error. At fixed $v$ the dates now range from $v$ to $\min(v+L,32L)$ up to rounding. Their negative signs sum to the displayed difference of $D$'s with error at most two. This proves (1).

**Depends on.** C64, C1326 including its cited joint estimate, C1334–C1335 and the constants and summability in Paper 95 v2. **Used by.** C1354.

## C1354. Nonvanishing and the two sides of the Fourier profile

**Exact.** For at least one positive $c$ coprime to six,
$$
                              \operatorname{Re}G_c<0 .
$$
In particular the leading term of the unrestricted binomial profile of [Paper 95 v2, Theorem 1.1](https://rstation.ai/problems/collatz/papers/95/v2) is genuinely of order $n^{-1/2}$ for some fixed $c$ throughout each fixed central window. The argument does not specify $c$ or claim nonvanishing for every $c$.

Here is the directional result. Use C1353 and put
$$
 \gamma=\log_2 3,\quad \alpha=1-\gamma/2,\quad
 \lambda=\alpha^{-1}-1=\gamma/(2-\gamma),\quad
 \eta_+=2/\log_2(10/3)-1,\quad \eta_-=2/\gamma-1=1/\lambda .
$$
Write $d_y$ for the natural density of positive starts with orbit minimum $y$, $b$ for the density of starts missing 1 and $\beta$ for their C1336 probability $\pi_1$. In particular $d_1=1-b$. Take any smooth nonnegative compactly supported kernel $\chi$ of integral one supported in $(-\infty,0)$ and put $S_L(a)=\sum_{t=1}^L D_t(a)$. Then
$$
 \mathcal A_L(\chi)=
       \sum_{a>0\ {\rm odd}}\left(f(a)+\frac{d_a}{2\lambda}\right) S_L(a)
                      +o(L^2).                                        \tag{1}
$$
Consequently
$$
 \frac{\eta_+}4(\beta+b/\lambda)
 \le \liminf_{L\to\infty}\frac{\mathcal A_L(\chi)}{L^2}
 \le \limsup_{L\to\infty}\frac{\mathcal A_L(\chi)}{L^2}
 \le \frac14(\beta+b/\lambda).                                        \tag{2}
$$
A zero lower limit suffices for positive integer convergence. In C1323 a least failure forces the lower limit to be $\gg 1/m$ by C1344. The other direction of approach to zero has an unconditional signal. For such a kernel of integral one supported in $(0,\infty)$,
$$
 \liminf_{L\to\infty}\frac{\mathcal A_L(\chi)}{L^2}
             \ \ge\ \frac14(\eta_+\beta+\eta_-/\lambda)>0 .           \tag{3}
$$
Thus a bound $o(L^2)$ on both sides, or a bound on absolute values implying it, cannot give the desired descent. The issue is cancellation for the specified sign in (1).

**Typical signed prefixes.** For $a$ uniform in either signed octave $2^m\le |a|<2^{m+1}$, also with an odd restriction, we use
$$
     \max_{0\le t\le m/\alpha}|D_t(a)|=o_{\Pr}(m).                      \tag{4}
$$
We include an argument for both signs so the negative side needs no assumption on negative basins. Use [El Jaouhari, §§5.4–5.5](https://doi.org/10.5281/zenodo.23377671), also [Paper 9 v2, Theorem 8](https://rstation.ai/problems/collatz/papers/9/v2), in the form $\|\rho_p\|_{L^2(\mathbb Z_3)}\le C(1+p)$ for $\rho_p(z)=3^p\Pr(Z\equiv z\bmod3^p)$.

Here is the elementary transfer needed for (4). From a signed octave of rank $h$, run $k\le h/2$ shortcut steps. For a chosen odd count $p$, all endpoints have magnitude comparable to $Y=2^{h-k}3^p$ by the affine formula with offset less than $3^p$. For each word the map is injective and the endpoint residue modulo $3^p$ is the offset read in $\mathbb Z_3$. The subprobability histogram $P_p$ of these residues on words of weight $2^{-k}$ satisfies $P_p(z)\le3^{-p}\rho_p(z)$. Indeed extend the word backwards by an independent tail. The first $p$ ones encountered, including intervening zeros, determine $Z\bmod3^p$ on this event. Thus for a set $E$ occupying fraction at most $\delta$ of every octave in the output size range, the probability of this count and an endpoint in $E$ is at most
$$
 2^{k-h}\sum_{y\in E,\ |y|\asymp Y}P_p(y\bmod3^p)
                  \ll (1+p)\sqrt\delta .
$$
This follows by Cauchy–Schwarz using $O(Y/3^p)$ copies of each residue. It applies to either sign using the corresponding signed octaves. Summing over counts costs only a polynomial.

Fix $\epsilon>0$. Divide the prefix through $(1-\epsilon)m/\alpha$ into a bounded number of blocks each of length at most $\epsilon m/8$. In each block require every partial centered count to have absolute value at most $\delta_0 m$ for an arbitrarily small fixed $\delta_0>0$. With the earlier requirements satisfied, the starting rank of each block is at least $\epsilon m/2$ for large $m$. Indeed the change in log magnitude on a block of length $k$ is $-\alpha k+\gamma D_k/2+o(1)$ in block coordinates by the same affine estimate. Choose the sum of the allowed log errors below $\epsilon m/4$. At every eligible starting octave the fraction failing the next requirement is exponentially small in $m$ by complete binary periods and the fair coin tail. Pull this exceptional set back through the earlier blocks with the preceding transfer, restricting at each cut to the eligible ranks. Finitely many square roots and polynomial losses preserve exponential smallness. The initial odd restriction costs at most two. Let the per-block tolerances tend to zero, and then $\epsilon$ tend to zero, using $|D_{t+1}-D_t|=1$ on the omitted portion. This proves (4).

**Large positive starts.** In C1353(1) the weights for $a>0$ are $2^{-v}\chi(-a2^{-v})$. Write $c_-=\int_{-\infty}^0\chi$. Their sum over positive odds tends to $c_-/2$ as $v\to\infty$. In this proof $\chi$ may be nonnegative and smooth across zero with arbitrary mass on each side. Values $a\le\delta 2^v$ cost $O_\chi(\delta+2^{-v})$ mass and may be restored by sending $\delta\downarrow0$.

For the positive inputs let $M(a)$ be the minimum and $\tau$ its first shortcut date. The minimum is odd. Under the displayed weights, $\tau=v/\alpha+o_{\Pr}(v)$ and $M(a)$ has limiting masses $c_-d_y/2$ with no escape of mass. These assertions use [Leen, time to the minimum and the minimum law](https://doi.org/10.5281/zenodo.23252395). The date estimate transfers from natural density by bounded weights and the cutoff just described. Each minimum cell has the same relative density on the odds since $M(2a)=M(a)$. Partial summation gives the weighted limit, in total variation since $\sum d_y=1$.

Through $v/\alpha$ the maximum centered error is $o_{\Pr}(v)$ by (4). After $\tau$ the centered count increments are those of $M(a)$. By the unit bound on increments, uniformly in $t\ge0$,
$$
       D_t(a)=D_{\lfloor(t-v/\alpha)_+\rfloor}(M(a))+o_{\Pr}(v)
$$
for integer $t$. Apply this at both dates in C1353(1). The difference between the two main terms is $D_{\lfloor(L-\lambda v)_+\rfloor}(M(a))$ up to a bounded rounding error, since the upper cap $32L$ acts only where this main term is already zero. For $v$ between $\epsilon L$ and $32L$ the normalized errors in the difference tend to zero in mean by boundedness after division by $L$. The smaller $v$ cost $O_\chi(\epsilon L^2)$. Integrating and using the total variation limit for $M(a)$ gives
$$
 \frac{c_-}{2}\int_0^{L/\lambda}
             \sum_y d_y D_{\lfloor L-\lambda v\rfloor}(y)\,dv
       +o(L^2)=\frac{c_-}{2\lambda}\sum_y d_y S_L(y)+o(L^2).
$$
This proves (1) for the indicated support.

**Large negative starts.** Put $c_+=\int_0^\infty\chi$. The negative inputs in C1353(1) have limiting total weight $c_+/2$ for each growing $v$. For any negative integer $a$,
$$
        1\le |T^t a|\le 3^{p_t(a)}2^{-t}|a|,
        \qquad D_t(a)\ge \eta_- t-(2/\gamma)\log_2|a| .
$$
In particular at $t=v+L+O(1)$ and $|a|\ll_\chi 2^v$ this is at least $\eta_-(L-\lambda v)-O_\chi(1)$. For $\lambda v\ge L$ instead use (4) at both dates, since $v+L\le v/\alpha$. The lower date also uses (4) for $\lambda v<L$. The same truncations in $v$ and $|a|$ as before show that the negative part of the second term in C1353(1), meaning the sum over $a<0$, contributes at least
$$
             \frac{c_+\eta_-}2\int_0^{L/\lambda}(L-\lambda v)\,dv
                   +o(L^2)=\frac{c_+\eta_-}{4\lambda}L^2+o(L^2).
$$

**Small labels and nonvanishing.** At each fixed positive $a$ reaching 1, $D_t(a)$ is eventually bounded. If $a$ misses 1, every odd input is at least three, hence $1\le T^t a\le (10/3)^{p_t(a)}2^{-t}a$ and $D_t(a)\ge\eta_+ t-(2/\log_2(10/3))\log_2 a$. Always $|D_t|\le t$. Apply these bounds to the summable weights in (1) and to the first term of C1353(1), using $\sum_{a>0\ {\rm odd}}f(a)=1/2$ from C1336. This gives (2) and (3), and for a kernel crossing zero gives the corresponding sum of lower bounds multiplied by $c_-,c_+$.

In particular take $\chi=\psi*\check\psi$ with $\psi$ smooth, compactly supported, nonnegative, of integral one, and $\check\psi(t)=\psi(-t)$. Then $\widehat\chi=|\widehat\psi|^2\ge0$ and $c_+=c_-=1/2$. We have $\liminf \mathcal A_L(\chi)/L^2\ge\eta_-/(8\lambda)>0$. If every $\operatorname{Re}G_c$ were nonnegative this would contradict the definition in C1353, pairing $c$ with $-c$. Remove powers of three and take the positive sign. This proves the asserted nonvanishing without numerical evaluation.

**Depends on.** C64, C1323, C1334, C1336, C1344, C1353, the cited quadratic energy estimate, Leen's minimum law with clock, and Paper 95 v2 for the interpretation as Fourier asymptotics.
