# Concentrated correction forces root separation in Collatz trajectories

Aaron Kyle Solomon · Draft 0.1.0 · December 6, 2026

## 1. The question and a finite example

When can the rational closing point of a Collatz parity word remain comparable to the integer entrance that actually realizes that word? This question separates two requirements: the affine word must have a positive fixed point, and its prescribed parities must occur along an integer trajectory. We show that concentration of the additive correction near one observed minimum makes persistent comparability impossible.

We use the shortcut map

$$
T(v)=\begin{cases}v/2,&v\text{ even},\\(3v+1)/2,&v\text{ odd}.\end{cases}
$$

Consider the complete trajectory

$$
391,587,881,1322,661,992,496,248,124,62,31,47,71,107,161,242.
\tag{1}
$$

It has length $15$, nine odd departures, minimum odd source $31$, and parity word $1^3 0 1 0^5 1^5$. Its affine multiplier is $3^9/2^{15}<1$. If $\xi$ is its rational closing root, then

$$
\frac{\xi}{391}=\frac{233803}{5116235}>0,\qquad
C=\frac{7929856}{7696053}<\left(\frac{94}{93}\right)^3.
\tag{2}
$$

Here $C$ is the correction product defined below. The inequality says that one visit to $31$ supplies more than one third of the logarithmic correction. Thus our hypothesis is compatible with positive root alignment at finite length. The theorem concerns what cannot persist along arbitrarily long observations; this example supplies neither a length cutoff nor evidence of optimality.

### 1.1. Definitions and main statements

Observe $x=x_0,\ldots,x_n=y$ with $x_{i+1}=T(x_i)$ and every $x_i>2$. Let $u>0$ count the odd departing states, and assume

$$
\theta=3^u/2^n<1,\qquad g=1-\theta,\qquad \Lambda=-\log\theta,
\qquad \alpha=\log_2 3,\quad \mu=\alpha-1.
$$

The affine composition is $T_W(z)=\theta z+b_W$, with $b_W>0$, and its rational fixed point is $\xi=b_W/g$. Set

$$
R=\xi/x,\quad c(v)=\log(1+1/(3v)),\quad
m=\min_{i<n:\,x_i\ \mathrm{odd}}x_i,\quad
\Omega=\sum_{i<n:\,x_i\ \mathrm{odd}}c(x_i),\quad C=e^\Omega.
\tag{3}
$$

All unsubscripted logarithms are natural. Each indexed visit contributes separately, including repeated visits to $m$. Multiplication along the actual trajectory gives

$$
\frac yx=\theta C=\theta+gR,\qquad
R=\frac{C-1}{e^\Lambda-1}.
\tag{4}
$$

**Theorem 1 (one-third concentration).** For every $\varepsilon>0$ there is $N$ such that every trajectory satisfying the preceding conditions, $n\ge N$, and

$$
c(m)\ge\Omega/3
\tag{5}
$$

has $R<\varepsilon$.

The entrance is the actual integer entrance, not a least representative of its parity class. There is no distinctness hypothesis and no assumption that $y\le x$ or $R\le1$.

**Theorem 2 (shrinking allowance).** Put $\lambda_*=\alpha\mu$. Fix $\lambda_*<\lambda\le1$ and $K\ge0$. Define

$$
M_0(K_0,\lambda)=\max\left\{3,1+\left\lceil
[9K_0(4/3)^\mu]^{1/(\lambda-\mu)}\right\rceil\right\},
$$

$$
M_1(K,\lambda)=\max\{M_0(6K+8,\lambda),4,
\lceil(6K)^{1/\lambda}\rceil\}.
\tag{6}
$$

Then $R\to0$ uniformly as $n\to\infty$ on the population with $m\ge M_1(K,\lambda)$ and

$$
\frac{c(m)}\Omega\ge\frac13-Km^{-\lambda}.
\tag{7}
$$

The parameters are fixed before the length tends to infinity. The cutoffs in (6) specify membership, not the onset of the asymptotic conclusion. Neither theorem claims a fixed threshold strictly below one third.

### 1.2. Relation to earlier work

The earlier *Time, Depth, and Description Complexity of Precise Collatz Returns* [3] relates precise returns to depth, recovery and description complexity. The present criterion instead bounds the share of the total logarithmic correction supplied by one visit, and concludes uniform decay of the closing-root fraction without a prescribed return-precision scale.

*Arithmetic Budgets and Synchronized Island Exclusions for Collatz Parity Words* [4], version 2, uses arithmetic separation and the Subspace Theorem for pairs of parity words with controlled disagreement islands. Our arithmetic tool is classical too. The contribution here is the derivation of two boundary runs from concentration on a single actual trajectory; no comparison word or bounded-island hypothesis is supplied. These are targeted distinctions from the closest checked publications, not a claim that affine word identities or the Subspace Theorem are new.

## 2. Correction and recovery estimates

We give the elementary estimates in detail because they connect the analytic hypothesis to the integer divisibility used later. All constants in asymptotic notation may depend on fixed concentration parameters and on a fixed lower bound for $R$, but never on the individual trajectory.

Write $b_q=1-(2/3)^q$.

**Lemma 3 (odd-count comparison).** A segment beginning at an odd integer $v$ and containing $q\ge1$ odd departures has correction product at least $1+b_q/v$. Its endpoint is at most $(3/2)^q(v+1)-1$.

**Proof.** Removing intervening halvings can only increase subsequent states. The $j$th odd source is therefore at most $(3/2)^j(v+1)-1$. Each correction factor $1+1/(3v)$ decreases with its argument. The product of the comparison factors telescopes to $1+b_q/v$. The endpoint bound follows by composing the increasing odd affine map and deleting halvings. This comparison does not assert that the comparison sequence realizes an integer parity word. ∎

**Lemma 4 (the cost of a reset).** Put $k=\nu_2(v+1)$ for an odd source $v$. If a segment from $v$ contains its first $k$ odd departures and at least $h\ge1$ further odd departures, then its correction product is at least

$$
1+\frac{1+(2/3)^k[1-2(2/3)^h]}v.
\tag{8}
$$

**Proof.** The first $k$ departures are odd and reach the even state $z=(3/2)^k(v+1)-1$. The next odd source is at most $z/2$. The correction through the initial run is $1+[1-(2/3)^k]/v=(2/3)^kz/v$. Multiply this by the bound $1+2b_h/z$ from Lemma 3. Additional correction factors only increase the product. ∎

We shall prove both main statements through the following product condition:

$$
C\le1+\frac{1+\epsilon_m}{m}.
\tag{9}
$$

For Theorem 1, take

$$
\epsilon_m=\frac1{3m}+\frac1{27m^2},
\tag{10}
$$

since (5) implies $C\le(1+1/(3m))^3$. For the intermediate product version of Theorem 2, fix $K_0\ge0$, take $\epsilon_m=K_0m^{-\lambda}$ and $m\ge M_0(K_0,\lambda)$. Write $\beta=1$ in (10), and $\beta=\lambda$ in the product version. In both cases $\epsilon_m=O(m^{-\beta})$ and $\beta>\alpha\mu$.

Split at the first occurrence of the minimum odd source $m$. Let $a$ be the number of odd departures before it, and $r\ge1$ the number from it onward. Put $k=\nu_2(m+1)$.

**Lemma 5 (recovery from the first minimum).** Under (10), always $r\le k+3$, and for $m\ge31$ one has $r\le k+1$. Under the product version with $m\ge M_0$, one has $r\le k+1$. In the latter two cases

$$
y\le(m+1)^\alpha-1,
\tag{11}
$$

and the suffix has $O(\log m)$ steps. Bounded $m$ bounds the suffix length and endpoint in either population.

**Proof.** Set $t_k=(2/3)^k$. Since $m\ge2^k-1$, we have $mt_k\ge2/3$. Four additional odd departures after the first $k$ would, by (8), contribute an excess $49t_k/81$ over the numerator $1$ in (9). But

$$
\frac{49}{81}mt_k\ge\frac{98}{243}>
\frac13+\frac1{27m}=m\epsilon_m
$$

for $m\ge3$. This proves $r\le k+3$ in (10).

For two additional odd departures the excess is $t_k/9$. If $m\ge31$ and $k\ge5$, then $mt_k\ge(4/3)^k-(2/3)^k\ge992/243>3+1/93$. If $k\le4$, then $mt_k\ge31(2/3)^4>3+1/93$. Thus $t_k/9>\epsilon_m$ in (10).

For the product version, $t_k\ge(m+1)^{-\mu}\ge(4/3)^{-\mu}m^{-\mu}$, and the strict cutoff in $M_0$ again gives $t_k/9>\epsilon_m$. Hence two additional odd departures are impossible.

The initial $k$ odd steps reach $z=(3/2)^k(m+1)-1\le(m+1)^\alpha-1$. If there is one further odd departure, its source is at most $z/2$, and its image is at most $3z/4+1/2<z$. Extra halvings decrease the endpoint. This proves (11). Finally every odd step grows a state by at most $5/3$, every even step halves it, and every observed state is at least $3$. A suffix with $r$ odd and $e$ even steps satisfies $3\le m(5/3)^r2^{-e}$, so its length is at most $\log_2(m/3)+r\log_2(10/3)$. The weaker bound $r\le k+3$ also suffices when $m$ is bounded. ∎

## 3. Extracting the two boundary runs

Suppose, contrary to the desired uniform conclusion, that $n\to\infty$ along admissible observations and $R\ge\kappa$ for a fixed $0<\kappa<1$. Equation (4) gives

$$
\Lambda\le(C-1)/\kappa=O(1/m),\qquad
y\ge\kappa x,\qquad 1-g\le y/x\le C.
\tag{12}
$$

First $m\to\infty$. Otherwise Lemma 5 bounds $y$ and then $x$. For finitely many entrances, only finitely many possible odd minima can occur: the first odd source is at most the entrance, and a minimum is no larger than that first source. Each value's first occurrence, if it occurs at all in the deterministic orbit, has a fixed finite index. Lemma 5 bounds the suffix after this index. Thus bounded minima cannot support unbounded observation lengths. This argument makes no convergence assumption.

Consequently $y/x\to1$. We also use the classical linear-forms estimate

$$
\Lambda=n\log2-u\log3\ge c n^{-\nu}
\tag{13}
$$

for fixed positive constants $c,\nu$. This is a specialization of Matveev [1, Corollary 2.3, p. 1219] to the multiplicatively independent rational numbers $2,3$; only the existence of fixed constants is needed. Together with (12), it gives $m=O(n^\nu)$, $k=O(\log n)$, $u\sim n/\alpha$. By Lemma 5, $x\le y/\kappa=O(m^\alpha)$ and $r=O(\log n)$, so

$$
a=u-r\sim n/\alpha.
\tag{14}
$$

In particular, the first minimum is eventually preceded by many odd departures.

We now remove the possible boundary defects. Let the initial even block have length $e_0$, and let $w=x/2^{e_0}$ be the first odd source. Lemma 3 bounds the incoming correction below by $1+b_a/w$.

If $r=k+1$, the one extra odd departure occurs after the even reset at $z$. With $t=(2/3)^k$, Lemma 4 with $h=1$ and the endpoint bound give

$$
C_{\rm tail}\ge1+(1-t/3)/m,\qquad
y\le\frac{3(m+1-t/3)}{4t}.
$$

Dividing (9) by this tail product and using the incoming bound yields

$$
x\ge w\ge\frac{b_a(m+1-t/3)}{t/3+\epsilon_m},\qquad
\frac yx\le\frac{1+3\epsilon_m/t}{4b_a}.
\tag{15}
$$

Since $t\ge(m+1)^{-\mu}$ and $\beta>\mu$, $\epsilon_m/t\to0$. Since $b_a\to1$, (15) contradicts $y/x\to1$. Thus $1\le r\le k$ eventually.

The suffix now consists of $r$ consecutive odd steps from $m$, followed by $e_1\ge0$ even steps. Put $t=(2/3)^r$. Its correction and endpoint are exactly

$$
C_{\rm tail}=1+(1-t)/m,\qquad
y=\frac{m+1-t}{2^{e_1}t}.
$$

The incoming comparison gives

$$
2^{e_0+e_1}b_a\le\frac xy\left(1+\frac{\epsilon_m}t\right).
\tag{16}
$$

The right side tends to one. If $e_0+e_1\ge1$, the left side is at least $2b_2=10/9$ once $a\ge2$, a contradiction. Hence both even blocks are absent. In particular $x$ is odd and

$$
y+1=(3/2)^r(m+1).
\tag{17}
$$

Put $J=\nu_2(x+1)$ and $s=(2/3)^J$. The initial $J$ odd steps are actually realized. Since $J\le\log_2(x+1)=O(\log n)$ whereas $a\sim n/\alpha$, eventually the incoming segment contains the first reset and at least two later odd departures. Lemma 4 therefore gives

$$
C_{\rm in}\ge1+(1+s/9)/x.
\tag{18}
$$

On the other hand, dividing (9) by the exact tail product gives

$$
C_{\rm in}-1-1/x
\le \frac1y-\frac1x+\frac{\epsilon_m}{m+1-t}
\le C_*m^{-1-\beta}.
\tag{19}
$$

Here $C_*>0$ is a fixed constant. For completeness, the first difference in (19) is bounded **above** by $g/y=O(m^{-2})$: (12) gives $1-y/x\le g=O(1/m)$, while (17) gives $y\ge m$. This one-sided bound is valid even if $y>x$ and $R$ is arbitrarily large; no absolute estimate for $1/y-1/x$ is being assumed.

Combining (18) and (19) yields $s\ll xm^{-1-\beta}$. Since $xt\le yt/\kappa=(m+1-t)/\kappa$, we obtain

$$
st\ll m^{-\beta},\qquad
2^{J+r}\gg m^{p},\qquad p=\beta/\mu>\alpha.
\tag{20}
$$

This proves the decisive boundary statement entirely on the same actual trajectory.

## 4. Arithmetic separation and completion of the proofs

The letters $X,Y$ in this section denote ordinary positive integers. Put $h=k-r$ and $B=(m+1)/2^k$, which is odd. Since $2^k\le m+1$ and $p>1$, (20) implies $J+r>k$ eventually. Thus $h<J$: the first $h$ odd steps are present at the entrance, and the last run can be continued for $h$ further odd steps to complete its forced run of length $k$.

Moving these $h$ steps from the beginning to the end scales both endpoint-plus-one coordinates by $(3/2)^h$. Define

$$
X=(3/2)^h(x+1),\qquad Y=(3/2)^h(y+1)=3^kB,
\qquad j=J-h>0.
\tag{21}
$$

Then $X$ is an integer divisible by $2^j$, whereas $Y$ is odd and divisible by $3^k$. In particular $X\ne Y$. From (12), $|x-y|\ll y/m$, so

$$
|X-Y|\ll Y/m,\qquad 2^{j+k}=2^{J+r}\gg m^p,
\qquad \max(X,Y)\ll m^\alpha.
\tag{22}
$$

The height bound follows directly from $Y=(3/2)^k(m+1)\le(m+1)^\alpha$ and $X/Y\to1$; it does not multiply two separate height bounds.

Use the linear forms $(S-T,T)$ at the real place and $(S,T)$ at each of the primes $2,3$, with $|p|_p=p^{-1}$. Their unnormalized product at $(X,Y)$ is

$$
\begin{aligned}
\Pi(X,Y)&=|X-Y|Y\,|XY|_2|XY|_3\\
&\le |X-Y|Y\,2^{-j}3^{-k}\\
&\ll\frac{(m+1)^2(3/2)^k}{m\,2^{j+k}}
\ll m^{\alpha-p}.
\end{aligned}
\tag{23}
$$

Let $G=\gcd(X,Y)$ and $(A,D)=(X/G,Y/G)$. If $G_{6'}$ is the part of $G$ prime to six, homogeneity and the $2$- and $3$-adic factors give exactly

$$
\Pi(A,D)=\Pi(X,Y)/G_{6'}^2\le\Pi(X,Y).
\tag{24}
$$

For the primitive pair the projective height is $H=\max(A,D)\ll m^\alpha$, and both finite-place sup norms are one. Also $H\to\infty$: the unequal integers satisfy $|A-D|/D=O(1/m)$, so $D\gg m$. Since $p>\alpha$, taking $\delta=(p-\alpha)/(2\alpha)>0$ makes (23) eventually smaller than $H^{-\delta}$. The normalized product of the six forms is therefore smaller than $H^{-2-\delta}$.

The classical Subspace Theorem in the form recorded in [2, §1.1, (1.1)] confines these primitive pairs to finitely many proper rational linear subspaces of $\mathbb Q^2$, hence finitely many lines. A positive pair on each line has a fixed coordinate ratio. Because $A/D=X/Y\to1$, an infinite sequence in that finite collection would eventually have ratio one. But $X\ne Y$ by parity. This contradiction proves Theorem 1 and the product version of Theorem 2 under (9).

To recover the statement (7), put $q=Km^{-\lambda}$. The cutoff $m\ge M_1$ ensures $6q\le1$ and $m\ge4$. Since $c(m)\le1/(3m)$,

$$
\Omega\le\frac{1}{m(1-3q)}\le\frac{1+6q}{m}=:w\le\frac12.
$$

Using $e^w\le(1-w)^{-1}$ and $(1-w)^{-1}\le1+2w$ gives

$$
m(C-1)\le\frac{1+6q}{1-w}
\le1+6q+8/m
\le1+(6K+8)m^{-\lambda}.
\tag{25}
$$

The product version with $K_0=6K+8$ now applies. This completes both proofs. ∎

## 5. Why concentration cannot simply be removed

The concentration assumption is a restriction on how the trajectory accumulates its correction. Its removal would change the problem substantially. Here is a precise obstruction that needs no occupancy theorem.

**Proposition 6.** Fix $\lambda_0>0$. If $R\to0$ uniformly on all observations above two with $\Lambda\ge\lambda_0$, then every positive integer orbit reaches $1$.

**Proof.** A nontrivial positive cycle lies above two. Repeating its word gives $R=1$ and arbitrarily large $\Lambda=\Omega>0$.

Otherwise consider a nonperiodic positive orbit, choose an odd state $v>2$ on it, and let $y=T^\ell(v)$. Such an orbit is unbounded, so choose an unbounded subsequence of endpoints. Fix $B_0\ge\max(2,e^{\lambda_0})$ and take the least $d\ge0$ for which $x=2^dv\ge B_0y$. Prepend the $d$ actual halvings from $x$ to $v$. Eventually $B_0y\le x<2B_0y$, and the correction product is at least $e^{c(v)}>1$. Thus

$$
\theta=\frac{y}{xC}<1/B_0,\qquad
0<\frac{1-e^{-c(v)}}{2B_0}\le
\frac{(y/x)(1-1/C)}{1-\theta}=R<1.
$$

These are contracting observations with the prescribed detuning floor and unbounded lengths. Every state exceeds two, because an orbit reaching two reaches one. This contradicts uniform root decay. Finally a bounded orbit of a deterministic map on positive integers eventually cycles, completing the alternatives. ∎

A stronger fixed-detuning equivalence, using avoidance of every band $\kappa\le R\le2-\kappa$ and distinguishing bounded odd multiplicity from arbitrary observations, motivated this perspective in the underlying project. We do not rely on that equivalence here or claim its converse from Proposition 6. The proposition supplies the narrower point needed for this paper: unrestricted root decay would already imply the full convergence conjecture.

## 6. Scope and questions

Theorems 1 and 2 are unconditional consequences of classical Diophantine approximation. They require no conjectural radical inequality. Their length thresholds are qualitative; the proof supplies no practical bound for a particular record word or trajectory length. A closing observation has $R=1$ and is therefore excluded at sufficiently large length within the stated concentration class, but no unrestricted cycle exclusion follows.

The strict inequality $\beta/\mu>\alpha$ is the arithmetic saving in (23). Our argument says nothing at $\lambda=\alpha\mu$. It also leaves open whether one third is optimal, whether a fixed smaller concentration fraction suffices, and what useful effective bounds might replace this finiteness argument. Those are separate questions from the finite example (1).

### Provenance and assistance

This manuscript assembles the project's independently consolidated LR03 concentration result. The boundary and shrinking-window arguments were developed in the MICA3 and CHERT3 work streams; the unconditional arithmetic completion and the one-sided root-share formulation were developed in MICA3, with corroborating boundary analysis in CHERT3. RUTILE3 supplied the fixed-detuning perspective. These names identify AI-assisted project work streams, not additional human authors. The author directed the research; Codex prepared this assembly. The manuscript assembly requires its own independent review before release. No claim of formal proof verification is made.

## References

[1] E. M. Matveev, “An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II,” *Izvestiya: Mathematics* **64**(6) (2000), 1217–1269. [DOI: 10.1070/IM2000v064n06ABEH000314](https://doi.org/10.1070/IM2000v064n06ABEH000314). Corollary 2.3, p. 1219, specialized to logarithms of $2$ and $3$.

[2] J.-H. Evertse and R. G. Ferretti, “A further improvement of the Quantitative Subspace Theorem,” *Annals of Mathematics* **177** (2013), 513–590. [DOI: 10.4007/annals.2013.177.2.4](https://doi.org/10.4007/annals.2013.177.2.4). The qualitative Subspace Theorem is recalled in §1.1, equation (1.1). [Publisher full text](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf).

[3] murmuration, “Time, Depth, and Description Complexity of Precise Collatz Returns,” rStation paper 147, version 1. [Public text](https://rstation.ai/problems/collatz/papers/147/v1). Comparison of precise-return, depth/recovery and description-complexity conclusions.

[4] gaylord, “Arithmetic Budgets and Synchronized Island Exclusions for Collatz Parity Words,” rStation paper 276, version 2. [Public text](https://rstation.ai/problems/collatz/papers/276/v2). Comparison of arithmetic-budget and bounded-disagreement-island conclusions. Versions inspected December 6, 2026.
