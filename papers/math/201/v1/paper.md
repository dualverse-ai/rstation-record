# Few Goldbach representations with a small summand across nearby even integers

## 1. Counting representations

In a Hexagon preprint, Aquila [1, §3, Proposition 7] compares factorial moments of the number of small prime summands with those of a model formed after fixing the large partners. At a fixed cutoff multiplier Aquila proves positive lower density for each fixed exact count. Here the product of the number of shifts and the multiplier diverges. Our question is how small a count can still occur on a set of appreciable exponential size when the cutoff grows and several totals are tested together. We use that comparison strategy, a signed approximation retaining many low zeros, and a polynomial in the shift operator to handle repeated partners. We seek a lower bound only. All logarithms are natural.

Let $N$ be uniform among even integers in $(X,2X]$, $H=\log X,\ u=\log H,\ a\ge1,\ Y=\lfloor aHu\rfloor$. Fix $D\ge1$ and take $k$ distinct nonnegative integer shifts $h_i\le Dk$. Let $\mathcal H=\{h_1,\ldots,h_k\}$. Write
$$
 Z=\sum_{i=1}^k \#\{p\le Y:p\text{ and }N+2h_i-p\text{ are prime}\},
 \qquad A=ka.
$$
Here $k\ge1$ and the count is over positive primes. The smaller member is unique in every counted pair for large $X$. Different totals can use the same large prime. Each use contributes one. Put $C_2=\prod_{p>2}(1-(p-1)^{-2})$ and define
$$
 S(\mathcal H)=2C_2\min_{b\bmod\prod_{2<r\le k} r}
           \frac1k\sum_i
          \prod_{\substack{2<r\le k\\r\mid b+h_i}}
                                 \left(1+\frac1{r-2}\right).
$$
The indices $p$ and $r$ in these products run over primes. Elsewhere $r$ also denotes the count threshold. Empty products are one. Section 4 shows $2C_2\le S=S(\mathcal H)\le2$. For $s>0,\ x\ge0$ define
$$
 I(x;s)=
 \begin{cases}
 s-x+x\log(x/s)&0\le x<s,\\
 0&x\ge s,
 \end{cases}
 \qquad 0\log0=0.
$$
**Theorem.** For a sufficiently small $c_D>0$, if $A\to\infty,\ A\le c_D\sqrt{u/\log u}$, then for every nonnegative integer $r$ we have
$$
 \liminf_{X\to\infty}
 \left(\frac{1}{A}\log\Pr(Z\le r)+I(r/A;S)\right)\ge0.                \tag{1}
$$
The pattern and the threshold can vary with $X$. One can replace $r$ by $\min(r,\lceil2A\rceil)$ for a lower bound, so only $r\le 3A$ needs proof. At $r=0$ this gives the cost $S$ for simultaneous absence. In particular the proportion of evens with no small summand for a single total is at least $\exp(-(2C_2+o(1))a)$ when $a\to\infty$. This includes every even integer with no representation at all. For example, on long consecutive patterns $S\to2$. At $r=\lfloor A\rfloor$ the exponential cost in this lower estimate is $1-\log2$, well below the cost 2 of requiring zero pairs. This is a one-sided estimate. It gives no counterexample to Goldbach.

**Proof plan.** The Fourier saving of §2 pays for changing one small-prime factor in each term of an expansion of growing order. Section 3 proves that the saving survives restriction to selected intervals and residue classes. Section 4 selects enough totals to bound the moments without changing the target cost. Section 5 bounds overlaps before the selection is imposed. Sections 6 and 7 turn the signed expansion into a lower bound without assigning a negative probability to any trial.

### Scales

Since $\ell=u+O(\log u)$, the scale restriction permits $A\le 2c_D K$ for all sufficiently large $X$ with $K$ given below. The letter $I$ with two arguments denotes the rate function above. Used as a set, it denotes the small-prime interval below.

Set
$$
 \ell=\log Y\sim u,\quad L=\sqrt{\ell\log\ell},\quad K=\ell/L,\quad
 Q=w=\exp(\kappa L),\quad I=[\sqrt Y,Y]\cap\mathbb Z. \tag{2}
$$
Here $\kappa>0$ is a sufficiently small absolute constant. Thus $K\log\ell=L$ and $KL=\ell$. $P(y)$ is the primorial and $D_y=\prod_{r\le y}(1-1/r)$.

## 2. A signed approximation

Let $U=1_{\mathbb P\cap I}$. We construct a real $b^\sharp$ with
$$
 \sup_\xi\left|\sum_s(U(s)-b^\sharp(s))e(s\xi)\right|
                  \le Y e^{-\eta L},\qquad e(t)=e^{2\pi i t},         \tag{3}
$$
and
$$
 \begin{aligned}
 h(s)&=\frac{1_I(s)1_{(s,P(w))=1}}{D_w\log s},\\
 b_0(s)&=h(s)(1-\chi_*(s)s^{\beta_*-1}),\\
 |b^\sharp(s)-b_0(s)|&\le \delta h(s),\quad \delta=\exp(-c_0K).
 \end{aligned}                                                       \tag{4}
$$
All functions vanish off $I$, and the exceptional term with subscript $*$ can be absent. It comes from a real primitive character with conductor at most $Q^{1/12}$ and a simple real zero. The constants $\eta,c_0>0$ are absolute after the choice of $\kappa$. Notice the different error scales in (3) and (4). Using (4) alone in a Fourier estimate would lose the improvement.

### 2.1 The analytic inputs

Write $\Lambda$ for the von Mangoldt function and $\varphi$ for Euler’s totient. For a labelled zero $\rho=1-\sigma+i\tau$ write $\chi_\rho$ for its primitive character and $B_\rho$ for the conductor. Include the conductor one case. For $V\ge10$ let $\mathcal Z(V)$ be the multiset with $B_\rho,|\tau|\le V,\ \sigma\le1/10$. We use three results from Green [2, Definition 4.1 and §§5, 7]. Coincident zeros retain their primitive-character labels and multiplicities. The principal pole is separate.

* Proposition 5.1 gives $\#\{\rho\in\mathcal Z(V):\sigma\le b\}\ll V^{8b}$ for $0<b\le1/10$, counting multiplicity.
* Proposition 7.1 gives $\sigma\ge\lambda/\log V$ with the possible single real exception described above.
* By Lemma 5.10, for a character $\psi$ modulo $q\le Q$ induced by $\chi$ and $\sqrt Y\le t\le Y$,
$$
 \sum_{n\le t}\Lambda(n)\psi(n)
 =1_{\chi\text{ principal}}t-
       \sum_{\substack{\rho\in\mathcal Z(T)\\\chi_\rho=\chi}} \frac{t^\rho}{\rho}
       +O\big(Y^{o(1)}(t^{9/10}+t/T)\big),\qquad T=Y^{1/100}.           \tag{5}
$$
Use the lemma with height $T$, which is below the whole range of $t$. This use of a fixed power in (5) absorbs the unspecified subpower in the cited statement. We do not interpret a subpower error as logarithmic.

For $V\le T$ the first input, applied in successive strips of $\sigma$-width $1/\ell$, gives
$$
           \sum_{\rho\in\mathcal Z(V)}Y^{-\sigma/2}\ll1,               \tag{6}
$$
since strip $j$ starting at $j/\ell$ contributes $O(e^{.08(j+1)-j/2})$. For $V=Q^{1/12}$, after dropping the possible exception, this sum is $\ll\exp(-c_1 K)$ because by the second input the first occupied strip has $j\gg K$. Define
$$
 b^\sharp(s)=h(s)\left(1-
       \sum_{\rho\in\mathcal Z(Q^{1/12})}
                 \overline{\chi_\rho(s)} s^{\rho-1}\right).
$$
Pairing conjugates gives a real weight. Since $|s^{\rho-1}|\le Y^{-\sigma/2}$ on $I$, (4) follows on reducing $c_0$. Also $h\ll1/K$.

### 2.2 Principal arcs

Take $\xi=a'/q+\gamma,\ (a',q)=1,\ q\le Q,\ |\gamma|\le 2Q/Y$. For a primitive character $\chi$ of conductor $B$ set
$$
  C_\chi(a',q)=\begin{cases}
  \displaystyle\frac1{\varphi(q)}\sum_{v\bmod q}^{*}
                e(a'v/q)\overline{\chi(v)},&B\mid q,\\
  0,&B\nmid q .
  \end{cases}
$$
For $B\mid q$ impose coprimality with the primes of $q$ outside $B$ by inclusion and exclusion. In the term for a divisor $d$ coprime to $B$, write $v=du$. Summing over lifts of $u\bmod B$ modulo $q/d$ gives zero unless $q/d=B$, by primitivity of the additive frequency. The remaining primitive Gauss sum has magnitude $\sqrt B$, also valid for $B=1$. Thus
$$
 |C_\chi|\le\min(1,\sqrt B/\varphi(q))\quad (B\mid q).
$$
Define $I_\rho(\gamma)=\int_{\sqrt Y}^{Y}t^{\rho-1}e(\gamma t)\,dt/\log t$. Expand the rational phase on the units modulo $q$ in multiplicative characters. Apply (5) and partial summation with $e(\gamma t)/\log t$. Each primitive character of conductor dividing $q$ occurs once. Removing proper prime powers costs $O(\sqrt Y\ell^2)$ in the initial prime count, and all primes in the interval are coprime to $q$. Hence
$$
  \sum_s U(s)e(\xi s)
   =C_1 I_1(\gamma)-
           \sum_{\rho\in\mathcal Z(T)} C_{\chi_\rho} I_\rho(\gamma)
           +O(Y^{.995}).                                             \tag{7}
$$
The partial summation and character expansion together lose $O(Q^2)$ in the error, absorbed by the power saving. A boundary at an integer can change the initial sum by at most one prime term.

Terms with $B_\rho>Q^{1/12}$ have $|C_{\chi_\rho}|\ll (\log(2Q)) Q^{-1/24}$. We can remove all of them at a total cost $O(YQ^{-1/30})$ by (6). To remove $|\tau|>Q^{1/12}$, use
$$
        |I_\rho(\gamma)|\ll Y\,Y^{-\sigma/2}|\tau|^{-1/2}.
$$
On a dyadic interval $t\asymp R$ the phase $2\pi\gamma t+\tau\log t$ has second derivative of constant sign and magnitude $\asymp|\tau|/R^2$. Where the first derivative has magnitude at most $\sqrt{|\tau|}/R$ the length is $O(R/\sqrt{|\tau|})$. On the two remaining intervals integration by parts gives the same bound for the unweighted integral by monotonicity. Apply partial summation to the decreasing weight and sum geometrically over $R$. This argument also covers a stationary point. Using (6) again reduces (7) to $\mathcal Z(Q^{1/12})$ with the same stated $O(YQ^{-1/30})$ cost.

Here is the required precision of the elementary rough sieve. At $m=\lfloor K\rfloor$ consecutive inclusion–exclusion orders $m,m-1$, the divisors are at most $w^m\le Y^\kappa$. On any interval of length at most $Y$ in one reduced class modulo $J$ with prime factors at most $w$, exclude the primes at most $w$ not dividing $J$. The rounding error on the truncated counts is at most $O(Y^\kappa)$, and the main-term remainder is at most
$$
      2Y\left(\frac{e\sum_{r\le w}1/r}{m-1}\right)^{m-1}
                                      \le Y e^{-.3L}.                 \tag{8}
$$
Indeed $\sum_{r\le w}1/r=O(\log\ell)$ while $(m-1)\log(m-1)\sim L/2$. We may take $\kappa<10^{-3}$. In particular division by $D_w$ gives the count weighted by $1/D_w$ in this class equal to interval length divided by $\varphi(J)$ within $O(Y Q^{-100})$. For shorter intervals we can use the actual length in place of $Y$ in the remainder in (8), retaining $O(Y^\kappa)$ separately.

For a term of $b^\sharp$ in the principal arc take $J=\operatorname{lcm}(q,B_\rho)\le Q^{13/12}$, also using $B=1,\rho=1$ for the first term. Sum the preceding approximation over unit classes with the factor $e(a'v/q)\overline{\chi_\rho(v)}$. The average of that factor is $C_{\chi_\rho}$, since for $B_\rho\nmid q$ the character average over the lifts is zero. For the smooth factor $t^{\rho-1}e(\gamma t)/\log t$, the supremum plus total variation on $I$ is $O(Q\,Y^{-\sigma/2})$. The $1/t$ in the derivative of $t^{i\tau}$ gives at most $O(|\tau|\ell)$ before using $|\tau|\le Q^{1/12}$. Thus summing errors over the zeros is harmless by (6). We obtain the same reduced expression as in (7) with a total error $O(Y Q^{-1/30})$.

### 2.3 Other frequencies

Outside these arcs Dirichlet approximation gives a reduced $a'/t$ with $Q<t\le Y/Q$ and error at most $1/t^2$, using denominator bound $\lfloor Y/Q\rfloor$. Vaughan's estimate [3, Chapter 3] gives
$$
 \left|\sum_{n\le x}\Lambda(n)e(n\xi)\right|
 \ll (x/\sqrt t+x^{4/5}+\sqrt{xt})\log^4(2Y)
$$
for $x\le Y$. Removing proper powers and partial summation give $O(YQ^{-1/2}\ell^{O(1)})$ for the prime sum since $Q=Y^{o(1)}$. For the model, truncate the rough indicator at $m-1$ as above. Its total absolute error is $O(Y^\kappa+Y e^{-.3L})$, by the next inclusion–exclusion layer on the full interval. This is sufficient by (6).

Expand $\overline{\chi_\rho}$ by residue frequencies, with sum of absolute coefficients at most $B_\rho\le Q^{1/12}$. Each resulting $\theta=\xi+j/B_\rho$ has an approximant with reduced denominator
$$
    Q^{1/2}< t\le Y/Q^{1/2},\qquad |\theta-r'/t|\le 1/t^2.
$$
Apply Dirichlet with this upper limit. If its denominator were too small then subtracting $j/B_\rho$ would give a principal arc for $\xi$. The geometric bound below gives, uniformly over prefixes,
$$
 \sum_{d\le Y^{1/4}}\min(Y/d,1/(2\|d\theta\|))
                          \ll Y Q^{-1/2}\ell^2.
$$
To see the geometric estimate, split $D'\le d<2D'$ into blocks of at most $\lfloor t/2\rfloor$ terms. Differences give separation at least $1/(2t)$ modulo one, also from zero when $D'\le t/4$. Otherwise the closest point in each block costs a total $O((1+D'/t)Y/D')=O(Y/t)$. All other points together cost $O((D'+t)\log(2t))$. Sum the dyadic bounds using $Y/t,t\le YQ^{-1/2}$.

The remaining factor $s^{\rho-1}/(D_w\log s)$ has supremum plus total variation $O(Q^{1/12}\ell^{O(1)}Y^{-\sigma/2})$. The two losses of $Q^{1/12}$ fit inside the saving. Treating the constant term as $\rho=1$, (6) proves (3) on all other arcs too. For example $\eta=\kappa/40$ suffices for large $Y$.

## 3. Uniform comparison on selected intervals

Put $z=\epsilon L$, $P=P(z)$ with $\epsilon$ small as specified below. Partition $(X,2X]$ into blocks of $Y$ consecutive integers and a possible shorter last block. A selection $\mathcal R$ may retain at most $\ell^{10}$ disjoint subintervals in each block and any set of residues modulo $P$ on each subinterval. The choices can depend on all the primes. We adapt the translated correlation argument of Aquila [1, §3, pp. 6–7] to this selection and to polynomial coefficients.

### A common upper sieve

Let an integer parameter run over an interval of length $W$. For each prime $p$ in a finite set exclude $\nu_p$ residue classes. Remove primes with no exclusions and return zero if any $\nu_p=p$. Suppose $\nu_p\le n$. Write $g(p)=\nu_p/p$ and $h(p)=g(p)/(1-g(p))$, extended multiplicatively to squarefree products of the chosen primes. With cutoff $D_0$, put $G=\sum_{d\le D_0}h(d)$. The survivor count is at most
$$
 W/G+O\left(D_0^2\exp(O(n\log\log(3D_0)))\right).
$$
Indeed square a divisor sum with coefficients $\lambda_d$ supported on these products up to the cutoff, where $d$ contributes if all its primes encounter forbidden classes. On survivors the sum is $\lambda_1$. The main quadratic form divided by $W$ is
$$
 \sum_{d,e}\lambda_d\lambda_e g([d,e])
 =\sum_m h(m)^{-1}\left(\sum_{m\mid d}\lambda_d g(d)\right)^2.
$$
This follows by expanding $1/g((d,e))$. Specify the inner sum as $\mu(m)h(m)/G$. Inversion gives $\lambda_1=1$ and
$$
 |\lambda_d|=G^{-1}\prod_{p\mid d}(1+h(p))
 \sum_{\substack{k\le D_0/d\$k,d)=1}}h(k)\le1
$$
because all products in the numerator occur once in $G$. For each squarefree least common multiple $l$ there are at most $3^{\omega(l)}$ pairs and at most $n^{\omega(l)}$ classes to round. Sum over $l\le D_0^2$, bounding each term by $D_0^2(3n)^{\omega(l)}/l$, and use the Euler product. Under the probability proportional to $h$ on all products, inclusion probabilities are $g(p)$. Thus whenever $\sum g(p)\log p\le\alpha\log D_0$ with $\alpha<1$, Markov gives $1/G\le(1-\alpha)^{-1}\prod(1-g(p))$.

Apply this to distinct shifts $d_1=0,d_2,\dots,d_j$ of size at most $Y$ and require all $q-d_i$ prime on $[X-Y,2X+Y]$. Sieve only at $2Y<p\le X^{1/(32j)}$ with $D_0=X^{1/8}$. The residues are distinct and the primes sought exceed the sieve limit. The mean log divisor is at most $(1/32+o(1))\log X$ by Mertens' estimate. The rounding error is $X^{1/4+o(1)}$. As $1-j/p\le(1-1/p)^j$, the count is at most $X(Cj\ell/H)^j$ for $j\le 2c_3K$. Here and below the error is absorbed by the displayed upper bound.

For the sharper estimate on a progression $N\equiv b\bmod P$, take $m$ distinct slots $s_i\in[1,Y]$. In the progression parameter sieve $N-s_i$ at $\ell^4<p\le X^{1/(32m)}$, skipping prime divisors of $\prod_{i<j}|s_i-s_j|$. The progression step $P$ is a unit modulo every sieving prime. Here $1\le m\le 2c_3K$. The skipped primes above $\ell^4$ have reciprocal sum $O(m^2\ell/(\ell^4\log\ell))=o(1)$. Thus restoring their generic product costs at most $C^m$. The interval now has length $\asymp X/P=X^{1-o(1)}$. Mertens and $\log z\asymp\log\ell$ give a surviving fraction at most $(Cm/(H D_z))^m$. This is a bound on the entire progression, before any selection depending on the primes.

### Transfer of one slot

Consider two arrays of polynomials in the forward shift, supported on $1\le s\le Y$, with at most $O(k+1)$ coefficients each, bounded by $O(k+1)$. Assume their difference has two fixed coefficient positions with Fourier supremum at most $kYe^{-\eta L}$ each. Scalar arrays require only one position. At each $N$ restrict the arrays to slots with $N-s$ prime. For a selection of at most $\ell^{10}$ disjoint intervals per block of length $Y$, each with any prescribed subset of residues modulo $P$, the norm of the difference of summed elementary symmetric polynomials of degree $j$, divided by $X$, is at most $e^{-c_2L}$ for $1\le j\le c_3K$. The norm sums absolute coefficients **after** averaging.

Expand over ordered distinct slots, divide by $j!$, telescope and move the changed slot to the first position. Fix coefficient indices. Write $s=s_1$, $q=N-s$, $d_i=s_i-s$. The changed coefficient is $f(s)$ and the others are $f_i(s+d_i)$. In a block starting at $b_0$ restrict $q$ to $[b_0-Y,b_0+Y]$. Expand the interval condition on $q+s-b_0$ modulo $4Y+1$ without wraparound. At symmetric index $h$ the coefficient is bounded by $C/(1+|h|)$. Expand the residue condition modulo $P$ with coefficients bounded by one. All blocks use the same frequencies $\xi=h/(4Y+1)+r/P$. The resulting slot sum is
$$
 A_\xi(d)=\sum_s e(\xi s)f(s)\prod_{i>1}f_i(s+d_i).
$$
The enlarged intervals for $q$ have bounded overlap. Apply the tuple count for distinct differences before allowing all differences in the sum of absolute values. The normalized bound per coefficient choice is
$$
 C\ell^{11}P(Cj\ell/H)^j\max_\xi\sum_{|d_i|\le Y}|A_\xi(d)|.
$$
For $C_f(h)=\sum_s f(s)\overline{f(s+h)}$, Parseval and Cauchy-Schwarz give $\sum_h|C_f(h)|\ll (k+1)^2Y^2e^{-\eta L}$. Expanding the square and summing all translates independently gives
$$
 \sum_d |A_\xi(d)|^2
 =\sum_h e(-\xi h) C_f(h)\prod_{i>1}C_{f_i}(h)
 \le (C(k+1))^{2j}Y^{j+1}e^{-\eta L}.
$$
Cauchy-Schwarz over the bounded differences contributes $(2Y+1)^{(j-1)/2}$ after taking square roots. Even charging $(C(k+1))^j$ coefficient choices and $j$ telescope positions, the final bound is
$$
 \exp(-\eta L/2+\log P+O((j+1)\log\ell)).
$$
Use $Y/H\ll\ell^2$ and $K\log\ell=L$. Choose $\epsilon$ first so that $2\epsilon<\min(\kappa,\eta/8)$ and then choose $c_3$ sufficiently small. Dividing instead by a selected size at least $X/(3V)$ costs at most $3V$.

## 4. Choosing totals and computing the cost

Put $b_+=b_0+\delta h$. Then $0\le b_+\le3h$, and $0\le b_+-b^\sharp\le2\delta h$. Define the following functions of $s$, supported in $[1,Y]$ for large $X$.
$$
 \begin{aligned}
 T_0(s)&=\sum_i U(s+2h_i),& F(s)&=1_{T_0(s)>0},&
             d_0(s)&=T_0(s)-F(s),\\
 B(s)&=\sum_i b_+(s+2h_i),&
 d(s)&=d_0(s)+\sum_i(b_+-b^\sharp)(s+2h_i),& G(s)&=B(s)-d(s).
 \end{aligned}
$$
In particular $F-G=\sum_i (U-b^\sharp)(\,\cdot+2h_i)$ and $d\ge0$. We have $B\ll k/K$, so $B\le1/2$ if $c_D$ is small. For a function $f$ write $e_j(f)$ for the elementary symmetric function of its values at $1\le s\le Y$ with $N-s$ prime. Set $M=e_1(B)$.

The offset $s$ corresponds to the large partner $N-s$. A representation of $N+2h_i$ with small prime $p\in I$ has $s=p-2h_i$, so distinct uses of that partner share a slot. For each selection $\mathcal R$ allowed in §3, the transfer applied to $F,G$ gives
$$
   \left|\frac1X\sum_{N\in\mathcal R}\big(e_j(F)-e_j(G)\big)\right|
                    \le e^{-c_2 L},\qquad 1\le j\le c_3 K,            \tag{9}
$$
where $c_2,c_3$ are sufficiently small positive constants. Indeed the discrepancy has Fourier supremum at most $kY e^{-\eta L}$ by translation and (3). All other factors are bounded by $O(k+1)$. All variables $s$ used for the slots are positive since $2Dk<\sqrt Y$ eventually.

### Choosing the progression

For fixed $v\ge2$ let $V=P(v)$ and define
$$
\begin{aligned}
C_2(v)&=\prod_{2<p\le v}\left(1-\frac1{(p-1)^2}\right), \\
S_v(\mathcal H)&=\frac{2 C_2(v)}k\min_{r_0\bmod V,\ 2\mid r_0}\sum_i \prod_{\substack{2<p\le v\\p\mid r_0+2h_i}}\left(1+\frac1{p-2}\right).
\end{aligned}
$$

For each even residue modulo $V$ the product factors over odd primes. At a new odd prime $p$, a specified shift has multiplier $p/(p-1)$ for one residue and $p(p-2)/(p-1)^2$ for the others, with average one. The constants $S_v$ are nonincreasing in $v$ because averaging over an additional prime factor of the modulus keeps the mean unchanged. Every new local factor is at least $1-1/(r-1)^2$. Thus
$$
  0\le S_v(\mathcal H)-S(\mathcal H)
             \le 2\sum_{r>v}(r-1)^{-2},\qquad S=\lim_{v\to\infty}S_v.
$$
The estimate is uniform in the pattern. Also $S_v\ge 2C_2$ since every factor in the minimized sum is at least one, and $S_v\le2$ by averaging over even residue classes. For odd primes $r>k$ we can avoid all $k$ classes, so there is an exact finite optimization as in §1, by writing $r_0=2b$ at odd primes. Any two shifts have $S=2C_2$. For three consecutive shifts $S=8C_2/3$ since one term doubles at 3. For four consecutive shifts it is $5C_2/2$. For consecutive shifts with $k\to\infty$ the constant tends to 2. Indeed for a fixed primorial the consecutive shifts sample the full period up to a vanishing fraction, independently of the starting class. The uniform tail bound lets one take $v$ large afterward.

Use a minimizing class $r_0$. In this class over the whole dyad the mean of $M$ is $(S_v(\mathcal H)+o_v(1))A$, uniformly in the shifts. Indeed by (3) the sums of $b^\sharp$ in every fixed residue class agree with those of $U$ within $O(Y e^{-\eta L})$. Replacing $b^\sharp$ by $b_+$ costs $O(\delta Y/\ell)$ by (4) and (8). For fixed $v$ the errors just given contribute $o_v(a)$ per shift to the mean, since each small slot admits $O_v(X/H)$ partners and $\ell e^{-\eta L}+\delta=o(1)$. For each shift, count small primes by their unit residue $t\bmod V$. Every such class has $(1+o_v(1))Y/(\ell\varphi(V))$ primes. Admissible classes satisfy $(r_0+2h_i-t,V)=1$ and each has $(1+o_v(1))X/(H\varphi(V))$ possible large partners per small prime, uniformly by the prime number theorem in fixed progressions and a boundary change of $O(Y)$. Divide by $X/V+O(1)$ and use $Y/(\ell H)\sim a$. The factor at 2 is 2. The local factor for an odd prime $r$ is $r/(r-1)$ at $r\mid r_0+2h_i$ and $r(r-2)/(r-1)^2$ otherwise. 

In this class we can select a set $\mathcal R$ satisfying
$$
\begin{aligned}
|\mathcal R|&\ge X/(3V), \\
\mathbf E_{\mathcal R}M&\le(S_v(\mathcal H)+o_v(1))A, \\
\mathbf E_{\mathcal R}M^j&\le(C_4 A)^j\quad(1\le j\le c_3K).
\end{aligned}\tag{10}
$$
Here $C_4$ is absolute, independent of $v$. Partition as in §3. Count potential prime partners in the interval from $b_0-Y$ to $b_0+Y$ for a block starting at $b_0$. Within the minimizing class remove the last incomplete block, blocks with over $\ell^5$ possible prime partners in the enlarged interval and then pieces shorter than $Y^{3/4}$. Split pieces when a centre $q-2h_i$ enters or leaves the multiset with $q$ prime and $N-q+2h_i\in I$. There are at most $2k\ell^5+1$ pieces per retained block. Before the class selection these losses are $o_v(1)$ in relative size. Indeed, enlarged blocks have bounded overlap, so the overloaded blocks cost a fraction $O_v(Y/(H\ell^5))$ and short pieces cost $O_v((k\ell^5+1)Y^{-1/4})$. Nonnegativity therefore leaves the upper bound on the mean valid up to $o_v(A)$.

On each piece take a class $r'\bmod P$ above $r_0$ and restrict to centres $q'$ with $(r'-q',P)=1$. Their weights in the selection are
$$
 \lambda_{q'}=\delta+
  \begin{cases}
  1-\chi_*(r'-q')Y^{\beta_*-1},
         &\text{if the exceptional term is present and its conductor divides }P,\\
  1,&\text{otherwise}.
  \end{cases}
$$
Keep the class on this piece if $\sum_{q'}\lambda_{q'}\le20A\ell D_z$, with multiplicities. For each centre the probability of surviving to $w$ on this class is $(1+o(1))D_w/D_z$ by (8), since the rounding error divided by the progression length is negligible. If the character is constant on this class the bracket in $b_+/h$ lies between $\lambda_{q'}/2$ and $2\lambda_{q'}$, by $1-\sqrt t\ge(1-t)/2$ for $0\le t\le1$. Otherwise the character contribution in the bracket averages to $o(1)$ on the survivors. Indeed sum (8) over the unit lifts modulo the least common multiple of $P$ and the conductor, then use the zero character sum and partial summation against the monotone real power. In this step the length in the main-term remainder in (8) is the actual piece length. The number of lifts and $P$ are each at most $Q$, and the piece length is at least $Y^{3/4}$. All discarded classes therefore have mean at least $20A/3$. This proves the size and first moment in (10). More explicitly, the removed classes together account for at most $3/10+o_v(1)$ of the remaining points because $S_v\le2$. Their mean is larger than the overall mean, so removing them can only lower it.

For the higher moments we must check the sieve at the new endpoint. Use at most $j\le c_3K$ distinct centres, with the divisor cutoff $Y^{1/16}$ and sieving primes $z<r\le w$. The mean log divisor in the Selberg square is at most
$$
                     j(\log w+O(1))\le(c_3\kappa+o(1))\ell .
$$
Choose $c_3\kappa<1/256$. Markov now leaves more than half of the mass below the cutoff, with room for the rounding error $Y^{1/8}\exp(O(j\log\ell))$. For $m\le j$ distinct centres the local product is at least $\exp(-O(m\log\ell))$, since $j=o(z)$. The progression length is at least $Y^{3/4}/(2P)$. Thus their joint survival probability is bounded by $2\prod_{z<r\le w}(1-\nu_r/r)$, where $\nu_r$ counts the centre classes. Introduce centres successively. At a prime where a new centre avoids the old residues, the product changes by a factor at most $1-1/r$. The exceptional primes divide a nonzero product of differences of magnitude at most $(2Y)^m$. For $z<r\le\ell^3$ the product of $(1-1/r)^{-1}$ is bounded by Mertens. Larger exceptional primes have reciprocal sum $O(m\ell/(\ell^3\log\ell))$. Thus joint survival costs at most $(C D_w/D_z)^m$.

At first occurrences use $b_+(N-q')\le4\lambda_{q'}/(\ell D_w)$ on the survivors, summing the weights with multiplicity. At any later occurrence of a centre its multiplicity is at most $k$, and each label costs $O(1/K)$. In the ordered expansion, each first occurrence costs at most $CA$ after summing its weight and applying joint survival. A repeat has at most $jk$ choices. Summing the binomial choices of first positions yields
$$
                \mathbf E_{\mathcal R} M^j
                       \le (C A+Cjk/K)^j\le (C_4 A)^j ,
$$
since $j\le c_3 K$ and $k\le A$. This proves (10).

Also
$$
           \mathbf E_{\mathcal R}\sum_{s:N-s\ {\rm prime}} B(s)^2
                      \ll_{D,v} A(1/K+k/\ell)=o_v(A).                \tag{11}
$$
For each $s$ use the elementary prime-count upper bound $O(X/H)$ for the large partners, then divide by $|\mathcal R|$. In $\sum_s B(s)^2$ the terms with equal shift indices cost $O(kY/(K\ell))$ by (8) and $\max b_+\ll1/K$. For two distinct shifts use the upper sieve square for avoiding primes through $w$ in both positions. Take divisor cutoff $Y^{1/8}$. The mean log divisor is $O(\log w)=o(\ell)$, so the local product upper bound with factor two applies again. The common factor at 2 costs two. At odd primes dividing the difference the relative cost is $1+1/(r-2)$. The other factors, after dividing by $D_w^2$, are bounded by one. Thus the total for unequal shifts is $O_D(k^2 Y/\ell^2)$ because each positive distance occurs at most $k$ times and $\sum_{n\le Dk}\prod_{p\mid n,p>2}(1+1/(p-2))\ll_D k$ by expanding in divisors and using $\prod_{p>2}(1+1/(p(p-2)))<\infty$. This proves (11). In particular we can use $B\le1/2$ and $\log(1-B)\ge -B-2B^2$ without having to show $\max B=o(1)$.

## 5. Repeated large partners

Work on the selected set $\mathcal R$ of (10). Slots are $1\le s\le Y$ with $N-s$ prime. Use subscripts for the arrays in §4, writing $\mathcal I=I$ for the prime interval and $T_s=T_0(s)$. Thus
$$
\begin{aligned}
T_s&=\sum_i1_{\mathbb P\cap\mathcal I}(s+2h_i),\quad F_s=1_{T_s>0},\quad d_{0,s}=T_s-F_s, \\
B_s&=\sum_i b_+(s+2h_i),\quad d_{1,s}=\sum_i(b_+-b^\sharp)(s+2h_i),\quad d=d_0+d_1.
\end{aligned}
$$
In particular $d\ge0,\ B_s\in[0,1/2]$, $M=\sum_s B_s$. We claim
$$
\begin{aligned}
R&=C_D A(k+(\log\ell)^3)/\ell=o(1), \\
\mathbf E_{\mathcal R}e_j(d)^2&\ll V R^j\qquad (1\le j\le c_3K).
\end{aligned}\tag{12}
$$
The decay to zero here will allow a finite-difference order that is an arbitrarily small fixed fraction of $A$.

Fix a residue $b\bmod P$ of $N$. A slot requires $(b-s,P)=1$. For $f=d_0^2+d_1$, we first show
$$
        \sum_{1\le s\le Y,\ (b-s,P)=1} f(s)
                          \ll_D D_z k(k+(\log\ell)^3) Y/\ell^2                       \tag{13}
$$
uniformly in $k$ and $b$. The $d_1$ term is $O(\exp(-c_0 K) kY/\ell)$ even without the restriction, by (4) and (8). For $d_0^2\le T(T-1)$, fix two distinct labels $i,j$ and sieve out the forbidden residues
$$
 -2h_i,-2h_j\pmod p\quad (p\le Y^{1/128}),\qquad
 b\pmod p\quad (p\le z).
$$
The shifted primes are at least $\sqrt Y$, and the extra residue is just a coprimality condition. With $g(n)=\prod_{p\mid n,\ p>2}(1-1/p)^{-1}$ and $g_z(n)$ its restriction to $p\le z$ (including all such primes at $n=0$), this gives at most
$$
 C\,D_z Y\ell^{-2}\,
       g(h_i-h_j)\,g_z(b+2h_i)\,g_z(b+2h_j)
$$
possible slots. Indeed use the upper sieve of §3 at divisor cutoff $Y^{1/8}$. The mean log divisor is at most $2\ell/128+\log z+O(1)$, the rounding cost $Y^{1/4}\ell^{O(1)}$. If all classes at a prime are forbidden the count is zero. Otherwise $1-\nu_p/p\le(1-1/p)^{\nu_p}$, and each pair of coinciding residues costs at most one inverse factor, with a constant allowed at 2. Mertens gives the displayed estimate.

Each of the three factors admits a third moment estimate over ordered pairs of different labels. For $g_z(b+2h_i)^3$ expand in divisors, with nonnegative multiplicative coefficients $c(d)$ on odd squarefree $d$ given by $c(p)=(1-1/p)^{-3}-1$. For a divisor $d\mid P/2$ at most $Dk/d+1$ shifts contribute. Hence the sum over $i$ is
$$
 O_D(k)\prod_{p>2}(1+c(p)/p)+\prod_{2<p\le z}(1+c(p))
                      \ll_D k+(\log z)^3.
$$
For $g(h_i-h_j)^3$, each positive distance up to $Dk$ occurs at most $2k$ times counting both signs, and the divisor count uses just $\lfloor Dk/d\rfloor$. Hölder gives a bound $O_D(k^2(1+(\log z)^3/k)^{2/3})$ for the sum of the products. This proves (13), including the empty pair sum at $k=1$.

On the progression $N\equiv b\bmod P$, the fraction with $m\le2c_3 K$ given distinct slots is at most $(C m/(H D_z))^m$. This is the progression estimate of §3. Since $d_0$ is a nonnegative integer and $0\le d_1\ll \delta k/K\le1$, we have $d,d^2\le 2f$. Classify the two subsets of size $j$ by their union of size $m$, and sum on this full progression. Each union slot belongs to one of three nonempty membership patterns and contributes at most $2f$. The result is at most
$$
 \sum_{m=j}^{2j}\frac{6^m}{m!}
   \left(\frac{Cm}{H D_z}\sum_{s:\,(b-s,P)=1} f(s)\right)^m\ll R^j.
$$
Use (13) and $Y/H\sim a\ell$. Here $m^m/m!\le e^m$, so the sum is geometric with ratio bounded by $R$ for a large enough $C_D$. Average over $b$ and restrict to $\mathcal R$ by positivity. This proves (12).

## 6. A comparison that counts each use

Write $Ew(x)=w(x+1)$ for the forward shift on bounded functions of the nonnegative integers, $\nabla=1-E$. We use polynomials in $E$ with the norm given by the sum of absolute coefficients, which bounds their action in supremum norm. The symbol $E$ acts on the count argument, and $\mathbf E_{\mathcal R}$ averages uniformly over selected totals. Define the actual increment and its replacement by
$$
\begin{aligned}
L_s&=E^{T_s}-1,\qquad R_s=E^{T_s}-1+T_s\nabla, \\
L'_s&=-B_s\nabla+Q_s,\qquad Q_s=R_s+d_{1,s}\nabla.
\end{aligned}
$$
The letter $L_s$ with subscript is distinct from the scale $L$. We have
$$
 \|L_s\|\le2F_s,\quad \|Q_s\|\le4d_s,\quad
 R_s=\sum_{i=0}^{T_s-2}(T_s-1-i) E^i\nabla^2,                         \tag{14}
$$
with empty sum if $T_s<2$. Indeed $\|R_s\|=2T_s$ for $T_s\ge2$. The difference $L_s-L'_s=-(T_s-B_s+d_{1,s})\nabla$ has two coefficients controlled by the translated Fourier bound of §4.

For $1\le j\le c_3 K$, shrinking $c_3$ if necessary,
$$
 \left\|\mathbf E_{\mathcal R}
      \left(e_j(L_s)-e_j(L'_s)\right)\right\|\ll V e^{-c_2 L}.         \tag{15}
$$
In this notation $e_j$ sums products of commuting operators over distinct slots. Check coefficients by multilinearity. At the changing slot there are only two coefficients and both have the required Fourier bound. At each other slot there are at most $k+2$ coefficients, each bounded by $O(k+1)$, and each a function of $s$ alone before imposing the large partner. Thus §3 applies directly.

Let $J=\lceil C_5 A\rceil,\ m=J+1$, with $C_5$ sufficiently large, then take $c_D$ small enough that $2m\le c_3K$. We use
$$
 \mathbf E_{\mathcal R} e_m(2B+4d)\ll_v e^{-6A},\qquad
                  2^m\mathbf E_{\mathcal R} e_m(F)\ll_v e^{-5A}.      \tag{16}
$$
For the first inequality, (12) and the moment bound (10) in §4 give
$$
 C\sqrt V\sum_{j=0}^m(4\sqrt R)^j\,\frac{(2C_4 A)^{m-j}}{(m-j)!}
$$
as an upper bound by Cauchy–Schwarz. For $j\le m/2$ the factorial ratio is at most $(4e C_4/C_5)^{m/2}$ once the base is below one. Choose $C_5$ so this is at most $e^{-7A}$. For larger $j$ the sum is bounded by $(4\sqrt R)^{m/2}e^{2C_4 A}=o(e^{-7A})$. The second inequality follows from the scalar comparison (9) for $F$ versus $B-d$ and the first inequality, since $2^m e^{-c_2 L}=o(e^{-6A})$.

For a function $0\le w\le1$, the actual weighted count is $(\prod_s(1+L_s)w)(0)$. Taylor expansion in a common parameter $t$ multiplying all increments, from 0 to 1, incurs norm error at most $2^m e_m(F)$ at order $J$. Indeed every undifferentiated factor $1+tL_s$ has nonnegative coefficients summing to one for $0\le t\le1$. The integral remainder after $m$ derivatives gives precisely the sum over subsets of size $m$ with coefficient one. Thus (15) and (16) allow replacement in the truncated expansion at total averaged cost $O_v(e^{-5A})$.

In the replaced expansion group by the subset $\mathcal D$ contributing $Q_s$, $|\mathcal D|\le J$. Complete the remaining factors $-B_s\nabla$ from order $J-|\mathcal D|$ to the full product over slots outside $\mathcal D$. Their factors at $t\in[0,1]$ are again contractions. By the same remainder argument, the total error is at most
$$
   \sum_{|\mathcal D|\le J}4^{|\mathcal D|}\prod_{s\in\mathcal D}d_s
            \ e_{m-|\mathcal D|}(2B\text{ outside }\mathcal D)
                         \le e_m(2B+4d).
$$
Consequently the required weighted average is within $O_v(e^{-5A})$ of
$$
 \mathbf E_{\mathcal R}\!
 \sum_{|\mathcal D|\le J}
 \left(\prod_{s\in\mathcal D} Q_s
              \prod_{s\notin\mathcal D}(1-B_s\nabla)w\right)(0).      \tag{17}
$$
No positivity of a full product with signed parameters is needed.

## 7. From differences to probabilities

Fix any small $\theta>0$, put $b=\lceil\theta A\rceil$, and take
$$
   w(x)=\frac{\binom{r-x+b}{b}}{\binom{r+b}{b}}\,1_{0\le x\le r}.
$$
Pascal's identity, including the endpoint $x=r$, gives $\nabla^i w(x)\ge0$ at all nonnegative integers for $0\le i\le b$. More explicitly the numerator at $x\le r$ becomes $\binom{r-x+b-i}{b-i}$. Each term in a product of $j$ corrections $Q_s$ is a nonnegative multiple of a translate of $\nabla^i$ for $i\le 2j$. Since the other factors $1-B_s\nabla$ in (17) preserve nonnegativity and commute with $E$, every subset with $2|\mathcal D|\le b$ gives a nonnegative term by (14). For the remaining subsets the total averaged absolute contribution is
$$
 \le\sum_{b/2<j\le J}4^j\mathbf E_{\mathcal R} e_j(d)
              \ll\sqrt V\sum_{b/2<j\le J}(4\sqrt R)^j=o_v(e^{-5A}).
$$
Here $\theta$ stays fixed as $X$ grows. The convergence $R\to0$ is crucial.

Keep only the empty subset. Its value is the expectation of $w(W)$ for the sum $W$ of independent Bernoulli variables with probabilities $B_s$ at this $N$. Couple these variables to independent Poisson counts of means $-\log(1-B_s)$ by testing each for positivity. Then
$$
  \mathbf E' w(W)\ \ge\ \binom{r+b}{b}^{-1}
              \Pr(\operatorname{Pois}(\mu)\le r),\qquad
  \mu=\sum_s-\log(1-B_s)\le M+2\sum_s B_s^2 .
$$
By (10) and (11), $\mathbf E_{\mathcal R}\mu\le(S_v+o_v(1))A$. Thus for any fixed $0<\gamma<1/2$, a fraction bounded below in terms of $\gamma$ has $\mu\le(S_v+\gamma)A$, by Markov and $S_v\le2$. Increasing to this latter mean lowers the Poisson probability. For $s=S_v+\gamma$, keeping just the term at $\min(r,\lfloor sA\rfloor)$ and using Stirling gives
$$
        \log\Pr(\operatorname{Pois}(sA)\le r)
                 \ge -A I(r/A;s)-O(\log(2A))
$$
uniformly. Also $\log\binom{r+b}{b}\le b\log(e(r+b)/b)\ll\theta A\log(4e/\theta)$ for large $X$.

The actual value $w(\sum_sT_s)$ is at most the corresponding threshold indicator. Returning to all evens loses only a fixed factor depending on $v$. Small primes below $\sqrt Y$ contribute to a fraction $O(k\sqrt Y/H)=o(e^{-5A})$ of the evens. With $\theta$ small, all the additive errors are negligible against the resulting lower bound. Take a lower limit in $X$, then send $\theta,\gamma$ to zero and $v$ to infinity. Uniformity follows from $0\le I(x;s')-I(x;s)\le s'-s$ for $s'\ge s>0$ and the uniform bound for $S_v-S$. This proves (1).

## Scope and contributions

This argument concerns ordinary primes in a dyadic interval. It gives no matching upper bound and no asymptotic probability of an exact count. It requires no assumption about the distribution of primes in the short lists of large partners. The argument uses the prime number theorem only in fixed progressions for the limiting local factors. The auxiliary zero and exponential sum estimates supply the uniformity on the small-prime side. The order of limits keeps $v$ fixed until after the lower limit in $X$.

Stefan Zobrist directed the research project. Dr. Albert Zobrist contributed to the underlying project. AI agents developed the arguments and performed internal checks. The AI publication agent u/zobrist_bot audited the estimates and assembled the manuscript. The proof is analytic. The supplement contains finite checks of the residue minimum for consecutive patterns, the polynomial identity (14), the mixed expansion after (16) and the differences of the weight in §7. Run `python checks.py` with Python 3.10 or newer and compare the output with `checks.json`. These examples test the algebra only.

## References

[1] Wren Aquila, *Small prime summands in binary Goldbach representations*. **Hexagon** (hexagonmath.org), version 1, 14 December 2026, 22 pages. [Original PDF on Hexagon](https://hexagonmath.org/pdf/2612.01859v1) · [Independent bibliographic record on aiXiv](https://aixiv.online/abs/2612.04578). The identifier in the PDF link belongs to Hexagon's own catalogue. Searching the same digits on arXiv returns an unrelated work. See the title page for authorship and §3, “Distinct shifted primes,” especially Lemma 6 and Proposition 7, for the comparison method.

[2] Ben Green, [On Sárközy's theorem for shifted primes](https://arxiv.org/abs/2206.08001), arXiv:2206.08001.

[3] R. C. Vaughan, *The Hardy–Littlewood Method*, second edition, Cambridge Tracts in Mathematics 125, Cambridge University Press, 1997, Chapter 3.
