## 1. The result

Write $\Delta(n)$ for the maximum, over sets of $n$ distinct points of the closed unit square, of the smallest unsigned area of a triangle on three points of the set.

**Theorem 1.** There is an absolute constant $c>0$ such that, for all sufficiently large $n$,

$$
                  \Delta(n)\ \ge\ c\,\frac{n^{-2+17/1494}}{(\log n)^{19/1494}}.
\tag{1}
$$

Thus $\Delta(n)\gg_\eta n^{-2+\eta}$ for every fixed $\eta<17/1494$, in particular for $\eta=1/88$.

### Background

OpenAI [1] obtained a power improvement by projecting integer columns into the unit square. That construction uses a finite-field norm in the determinant, averaging over a special linear group, a fixed-determinant counting estimate and an auxiliary affine cap. We use the plane lattice estimate [1, Lemma 2.2] and the change of basis in [1, Proposition 2.5]. Giraudin [2] introduced a composite modulus and label arithmetic in a cubic field. The K68 construction of Lipkinz [3], building on work of Blinov and Petersen, motivated our search for a smaller alternating form. We follow [3] in retaining the kernel condition while averaging over the digits and separating triples according to label multiplicity. Wright [4] used that distinction to reduce the digit alphabet in K68. The largest saving listed in [5] at the time of writing was Wright's starred entry $4/2605$. That is a lower bound on the supremum of the admissible savings. Theorem 1 raises this lower bound to $17/1494$ and gives an explicit logarithmic factor at that exponent. We do not use a transfer theorem from [2]–[4].

### Two coordinates

Our first change is to replace a single extension-field label by a pair $(x,y)$ of prime-field elements. For a small determinant we force a repetition among the three $x$ values and another among the three $y$ values. This has the requisite probability of order $r^{-2}$, where $r$ is the prime. It allows the two repetitions to occur on different pairs. For example, triples of distinct labels $(x,y),(x,y'),(x',y)$ survive.

The second change is to encode the two tests in eight ordinary determinants at eight different primes. Four terms can be arranged to have constant first row. We put digits in two rows at each of those four positions and in all three rows at three further positions. This gives many columns per label and keeps the modulus small. The seventeen digits can all have the same range if we also use a divisibility condition on the integer determinant. We use randomization shared by all labels at a position, so that a prescribed linear relation involving two different coordinate values has small probability there.

For a prescribed nonzero determinant we obtain a counting bound depending on a divisor sum. This dependence is useful because we can control the sum on average using one digit. The remaining argument concerns the rank-two matrices of projected area zero. A short primitive kernel vector need not have coordinate sum zero in this construction. If its sum is nonzero we distinguish the primes at which that sum fixes the entire kernel vector. A planar lattice count reduces the error to the probability that the local matrices are singular. If the sum vanishes, the cap forces at least two equal auxiliary residues. We count the case of exactly two by an extra divisibility condition. For three equal residues a quadratic test on the digits and integer columns excludes exact affine relations within a label.

### Scales

Let $r\equiv1\bmod3$ be a sufficiently large prime. Set

$$
 \begin{aligned}
 \mathcal L&=\log r,\qquad m=\lceil(r^{16}\mathcal L)^{1/17}\rceil,\qquad
                         F=m^{17},\\
 H&=r^{18} F,\qquad
 N=\lfloor r^{52} F m^{4/3}\rfloor,\qquad
                         K=800m^2 .
 \end{aligned}
\tag{2}
$$

For large $r$ we have $m\le r$. We write $A\asymp B$ for two-sided comparison up to absolute factors, and $A\preccurlyeq B$ when $A\ll B\,\mathcal L^{C}$ for some absolute $C$. All lengths are Euclidean unless otherwise specified.

There are $\asymp r^2 F$ source columns at a modulus $h\asymp H$. We project from a box of side $N$, excluding determinants in a window of radius $\asymp H/r$. An auxiliary cap and the quadratic test cost factors of order $r^{34}$ and $K$ in density. The population scale is

$$
                  P=r^{70} F m^2
                     \asymp r^{1494/17}\mathcal L^{19/17}.
$$

The factor $\mathcal L$ in $F\asymp r^{16}\mathcal L$ compensates for the number of scales at which three identical sources can contribute. To see the role of these scales, write $\mu$ for the density scale $P/N^3$. A nonzero determinant is fixed once the three source columns are specified, and the label test costs order $r^{-2}$. The resulting bound for bad triples is of order $\mu^3 N^6 H/r^2$. Balancing this with $\mu N^3$ gives $P^2\asymp N^3 r^2/H$. On dividing the determinant threshold by $N^3$, the resulting area is thus of order $r/P^2$. The main issue in Sections 4–8 is keeping the zero determinants within the same count. Section 9 gives the final selection.

## 2. Eight determinants

For single-variable functions $f,g,j$, write $f\wedge g\wedge j$ for the determinant with these rows evaluated on three arguments in order. Write $[abc]$ for the wedge of $z^a,z^b,z^c$, and $V=[012]$ for the Vandermonde determinant.

**Lemma 2.** On nonzero arguments, put

$$
 \begin{aligned}
 A(z)&=(1,-z^{-3}-z^{-2},z^3+6z^2),\\
 B(z)&=(1,-15z,z^{-1}),\\
 C(z)&=(-z^{-3},6z^2,15z+30),\\
 D(z)&=(z^3,z^{-2},z^{-1}+1/3).
 \end{aligned}
\tag{3}
$$

For $J$ one of these triples of functions, write $[J]$ for its three-row determinant. Then

$$
             [A]+[B]-[C]/30-3[D]
                = \left(\frac{V(z_1,z_2,z_3)}{z_1z_2z_3}\right)^3 .
\tag{4}
$$

**Proof.** The alternating expansion of the cube gives

$$
          V^3=[036]-3[045]-3[126]+6[135]-15[234].
$$

For example, multiply three signed permutation terms of $[012]$, adding the three exponents at each argument. Only the five strictly increasing triples displayed above have nonzero coefficient. All other coefficients follow by alternation.

To group the terms, put $e=z^3$, $(a_1,a_2,a_3)=(-1,6z^5,15z^4)$ and $(b_1,b_2,b_3)=(z^6,z,z^2)$. In the next display juxtaposition denotes exterior product.

$$
 \begin{aligned}
 V^3&=e(a_1 b_1+a_2 b_2-a_3 b_3)-a_1a_2a_3/30-3 b_1 b_2 b_3\\
    &=e(a_1-b_2)(b_1+a_2)-e a_3 b_3\\
    &\quad -a_1 a_2(a_3+30e)/30-3 b_1 b_2(b_3+e/3).
 \end{aligned}
$$

The two extra terms in the first product on the second line cancel those introduced on the third line. Divide each column by its value of $e$ to obtain (4).

### The test

Use (3) over $\mathbb F_r$ for large $r\equiv1\bmod3$, and fix a noncube $\lambda\in\mathbb F_r^\times$. At three labels $X_i=(x_i,y_i)$ consider

$$
 \Omega=
   \left(\frac{V(x_1,x_2,x_3)}{x_1 x_2 x_3}\right)^3+
   \lambda\left(\frac{V(y_1,y_2,y_3)}{y_1 y_2 y_3}\right)^3.
\tag{5}
$$

As $-1$ is a cube, $\Omega=0$ if and only if both Vandermondes vanish. Denote this event by $\mathcal E$. On $\mathcal E$ each of the two coordinates is either constant or takes two values. In the latter case call the coordinate changed and the index of its exceptional value its singleton index.

The positions are named $A_x,B_x,C_x,D_x$ and $A_y,B_y,C_y,D_y$. Their weights are $1,1,-1/30,-3$ in the $x$ coordinate and $\lambda$ times those weights in the $y$ coordinate. The sum of the eight weighted determinants is (5). Reserve $D_x$ for the prime $r$ and call the other seven positions ordinary. At three ordinary positions, $C_x,C_y,D_y$, the first entry varies.

### Choice of labels

In each coordinate start with a set of $\gg r$ nonzero elements on which sixth powers and each of the four ratios of second entry to first entry in (3) are injective. Indeed these are nonconstant rational functions of bounded degree, so each fiber has bounded size. Repeatedly select one value and discard all the remaining values in any of its five fibers. In particular, at every position different values give linearly independent columns. Write $\mathcal X,\mathcal Y$ for the resulting sets. Take every pair in $\mathcal X\times\mathcal Y$ as a label.

## 3. Seven positions with digits

At each ordinary position choose a prime $l$. We use $l$ also to index the position. Write $d_l$ for the number of digits at this position and $F_l$ for the number of possible digit vectors.

$$
 \begin{array}{c|c|c|c}
 \text{positions} &d_l & F_l=m^{d_l} & l\\ \hline
 A_x,B_x,A_y,B_y&2&m^2&\asymp(rm)^2\\
 C_x,C_y,D_y&3&m^3&\asymp(rm)^3
 \end{array}
\tag{6}
$$

Sample the primes independently and uniformly from disjoint intervals $[c_l(rm)^{d_l},2c_l(rm)^{d_l}]$ with sufficiently large fixed constants, where $c_l$ depends only on the position. For a nonzero integer of size at most a fixed power of $r$, specified independently of one such prime draw,

$$
                \Pr(l\text{ divides the integer})\ll \mathcal L/(rm)^{d_l}.
\tag{7}
$$

This follows from the prime number theorem and the bounded number of prime divisors of this size. Put

$$
 L=\prod_l l,\qquad h=rL,\qquad \tau=\lfloor L/2\rfloor .
\tag{8}
$$

Products indexed by $l$ run only over ordinary positions. We have $\prod_l F_l=F$, $L\asymp(rm)^{17}$ and $h\asymp H$. Two useful comparisons are

$$
          \frac{l}{F_l^2}\asymp (r/m)^{d_l},\qquad
          \frac{H}{r^2 F^2}=\frac{r^{16}}{F}\asymp\frac1{\mathcal L}.
$$

The first ratio grows at least as a fixed positive power of $r$.

### Lifts

At $r$ use $D_x$ from (3), multiplying its last entry by $3$, the negative of its weight. At position $l$ start with (3) over $\mathbb F_r$ and multiply the last entry by the position weight, including $\lambda$ when appropriate, and by $(L/l)^{-1}$. Apply one of the following determinant-preserving transformations. Make the choices independently across positions, sharing the same transformation between all labels at a position.

- For $d_l=2$ the column is $(1,u)^t$ in block notation. Replace $u$ by $T u+b$, with $T$ uniform in $\mathrm{SL}_2(\mathbb F_r)$ and $b$ uniform in $\mathbb F_r^2$, independently.
- For $d_l=3$ replace the whole column by its image under a uniform element of $\mathrm{SL}_3(\mathbb F_r)$.

Write $u_l$ for the resulting variable part in representatives in $[0,r)^{d_l}$. For a label $X$ and a full digit vector $d$ of length $17$, consisting of seven blocks $d(l)\in\{0,\ldots,m-1\}^{d_l}$, form the three-entry integer column

$$
 P_l=\begin{cases}
        (1,u_l+r d(l))^t& d_l=2,\\
        u_l+r d(l)& d_l=3 .
     \end{cases}
\tag{9}
$$

For the source $s(X,d)$ modulo $h$ use the prescribed reduction at $r$. At each $l$ take $P_l$ with its last entry multiplied by $L/l$, reducing modulo $l$. Write $\mathcal S$ for the full source set. A source is called admissible if each $P_l$ is primitive as an integer vector, meaning that its entries have greatest common divisor one.

**Lemma 3.** All sources are distinct, so $|\mathcal S|=|\mathcal X||\mathcal Y|F$. At every prime factor of $h$ they are nonzero. At each prime any two admissible source columns are either equal or linearly independent. Equality at $l$ occurs precisely for equal coordinate values and equal local digits, and equality at $r$ precisely for equal $x$ values. A fixed positive fraction of the sources are admissible, uniformly in the shared data.

**Proof.** We may remove the last-entry unit $L/l$ in local comparisons. The integer entries in (9) are smaller than $l$ and their reductions modulo $r$ give the transformed columns. These are nonzero, with different coordinate values giving independent columns. We can thus recover the coordinate and digits. All minors of order two in the integer lifts have absolute value less than $l$. Hence proportionality modulo $l$ implies proportionality over the rationals. Two proportional nonzero primitive vectors with nonnegative entries are equal. The assertions at $r$ follow from the coordinate restrictions.

Only the three-dimensional blocks need a primitivity check. Fix a nonzero residue component and its digit. The resulting entry is in $[1,rm)$. For a prime divisor $p\le m$ of it, the chance that both other entries are divisible by $p$ is at most $(1/p+1/m)^2$ since $p\ne r$. The sum of these bounds is at most $\sum_{j=2}^\infty j^{-2}+o(1)<1$. There are $O(1)$ prime divisors above $m$, each costing at most $1/m^2$. This gives a uniform positive lower bound in each block, proving the lemma by independence.

### A small determinant

Let $S$ be a matrix of three independent uniform sources, allowing repetitions, conditional on the data shared across labels. We keep the full digit distribution, with an indicator $1_{\mathcal P}$ that all three are admissible. Let $\mathcal W$ be the event that $\det S\bmod h$ has a representative in $[-\tau,\tau]$. Define $D_2$ to be the product of the primes dividing $h$ at which $S$ has rank one.

Let $J_l$ be the integer determinant of the three local lifts in (9) before multiplication of the last row by $L/l$. Define

$$
                           t_S=\sum_l (L/l)J_l .
$$

For the smaller event $\mathcal E'$ require $\mathcal E$ and, if the $x$ coordinate is constant, require also $r^2\mid t_S$. Let $\mathcal C$ be the event that at least one coordinate is constant.

**Lemma 4.** We have $\mathcal W=\mathcal E$, and on this event the small representative is $t_S$. Moreover

$$
 \begin{aligned}
   \mathbb E[D_2 1_{\mathcal E'}1_{\mathcal P}]&\ll r^{-2},\\
   \mathbb E[D_2 1_{\mathcal E'}1_{\mathcal P}1_{\mathcal C}]
                                      &\ll r^{-2}/\mathcal L .
 \end{aligned}
\tag{10}
$$

These expectations are uniform in all the data shared across labels.

**Proof.** Each $|J_l|$ is at most $6(rm)^{d_l}<l/30$ by choice of constants. Thus $|t_S|<L/4$ and $t_S$ represents $\det S$ modulo $L$. Any representative in the window must equal $t_S$ in the integers. By our choice of weights, including the opposite sign at $r$,

$$
                        t_S-\det S=\Omega\bmod r .
\tag{11}
$$

Here we reduce the source determinant to $\mathbb F_r$. This proves the equivalence by the Chinese remainder theorem.

A changed coordinate costs probability $O(r^{-1})$ and contributes no rank-one factors at its positions. A constant coordinate costs $O(r^{-2})$. At one of its ordinary positions the mean rank-one factor, with the admissibility condition there, is at most $1+l/F_l^2$ by Lemma 3. The product of these bounds is $O((r/m)^7)$ for $x$ and $O((r/m)^{10})$ for $y$. If $x$ is constant there is the additional factor $r$. We can multiply the bounds by independence of the digit blocks at fixed labels.

If both coordinates change we get $O(r^{-2})$. If only $y$ is constant the bound is $O(r^{-3}(r/m)^{10})$. If both are constant it is $O(r^{-4}h/F^2)=O(r^{-2}/\mathcal L)$.

Suppose only $x$ is constant. Every $J_l$ is divisible by $r$ since at that position the coordinate repeats. At $A_y$ take one column of its repeated pair. The other two columns are distinct modulo $r$ with initial entry one. One of the two lower rows therefore gives a nonzero minor with the first row on these two columns. Vary the digit in the remaining row of the chosen column. Its coefficient in $t_S/r$ modulo $r$ is that minor times a unit, by (9). The condition $r^2\mid t_S$ thus specifies at most one value of this digit, since $m\le r$. The choice of row uses only the residues. This costs a factor $1/m$ independently of the rank-one factors at the $x$ positions. The resulting bound $O(r^{-3}r(r/m)^7/m)$ is $O(r^{-2}/\mathcal L)$, as is the bound for constant $y$ alone. This proves (10).

### The law at one or two coordinate values

Fix any three labels in $\mathcal E$. At each position the residue $u_l$ of a single value is uniform on $\mathbb F_r^2$ or on the nonzero vectors in $\mathbb F_r^3$, respectively. At two different values the law is uniform on ordered distinct pairs for $d_l=2$ and on ordered linearly independent pairs for $d_l=3$. Indeed the affine group used above is transitive on ordered distinct pairs, and independent pairs extend to bases of prescribed determinant in dimension three.

Conditional on the primes these laws are independent across positions and do not depend on the primes. Hence for this fixed triple, after removing the unit multipliers $L/l$ in kernel tests, we may also condition on the lifts before sampling the primes. For upper bounds the law at different values is dominated by a constant times independent uniforms on the full residue boxes. Repeated values always use the same residue. We use the original independent digit distribution, before restricting to admissible sources.

## 4. Sampling primitive columns

Use (2) and take a prime $q$ in $[C_0 r^{34},2C_0 r^{34}]$, with a sufficiently large fixed $C_0$. For large $r$ we have $q>\tau$ and $q$ exceeds each prime dividing $h$. We will use $h/q\asymp\mathcal L$. Consider all primitive integer columns $y$ in the box

$$
                         [0,N)^2\times[N,2N).
$$

Take a common uniform $G\in\mathrm{SL}_3(\mathbb Z/h\mathbb Z)$ and require $y\bmod h=G s$ for some admissible source $s$. Such an assignment determines both the label and the digits uniquely.

Independently take a uniform invertible affine image $V_q$ of the graph of the norm from $\mathbb F_{q^2}$ to $\mathbb F_q$, in a fixed basis. This graph is a cap of size $q^2$ in $\mathbb F_q^3$. A line of constant first two coordinates hits it at most once, and every other line gives a quadratic equation with nonzero leading coefficient. Require $y\bmod q\in V_q$. For the last test the key is the pair consisting of the label and $y\bmod q$.

### A random quadratic test

For a column with digit vector $d$ put

$$
        w=(d/m,y/N)\in\mathbb R^{20},\qquad T_0=N/(hq).
$$

Independently at each key take $\theta$ uniform in $[0,1]^{20}$ and $k$ uniform in $\{0,\ldots,K-1\}$, independently of one another. Put

$$
  f_\theta(w)=|w|^2+\theta\cdot w,\qquad
  C_1=200,\quad K=4 C_1 m^2,\quad \omega=C_1/K.
\tag{12}
$$

We have $0\le f_\theta(w)<C_1$. Require $\lfloor f_\theta(w)/\omega\rfloor=k$. Also reject the column if there exists $b\in\mathbb Z^3$ with

$$
  0<|b|\le T_0/m,\qquad
  \left|f_\theta\big(w+(0,b/T_0)\big)-f_\theta(w)\right|\le\omega .
\tag{13}
$$

We test all these offsets, regardless of which other columns are present.

**Lemma 5.** A fixed assigned column passes the last test with probability at least $1/(2K)$. For three distinct assigned columns, let $U_*$ denote $K^3$ times their joint passing probability in this test. Then

$$
 U_*\le\begin{cases}
 1&\text{three distinct keys},\\
 K&\text{exactly two distinct keys},\\
 K^2&\text{one common key}.
 \end{cases}
\tag{14}
$$

If a pair has a common key, the last two bounds for the corresponding cases can be replaced by $O(1/\|w_i-w_j\|_\infty)$ and $O(K/\|w_i-w_j\|_\infty)$, respectively. In particular they are $O(m)$ and $O(Km)$ when the digit vectors in that pair differ.

**Proof.** For each $b$ in (13) the probability of the difference test there is $O(\omega T_0/|b|)$, by conditioning on all but a coordinate of $\theta$ corresponding to a largest component of $b$. Summing reciprocal lengths in dimension three shows that the probability of rejection by (13) is

$$
                    O(\omega T_0(T_0/m)^2)=O(T_0^3/m^4).
$$

The sum is empty if $T_0/m<1$. By (2) and (8) we have $T_0\ll m^{4/3}/C_0$, with the implied constant independent of $C_0$. Choose $C_0$ so that the rejection probability is below $1/2$. The independent color then matches with probability $1/K$. Counting color choices gives (14). A pair using one color requires its two $f_\theta$ values to differ by at most $\omega$. Conditioning as above gives probability $O(\omega/\|w_i-w_j\|_\infty)$ for this further requirement.

**Lemma 6.** Three distinct columns with a common key cannot all pass if for a nonzero integer vector $n$,

$$
        \sum_i n_i=0,\qquad \sum_i n_i y_i=0,\qquad
                              \sum_i n_i d_i=0 ,
\tag{15}
$$

where $d_i$ is the full digit vector of the $i$th column.

**Proof.** The three distinct $w_i$ are collinear. At the middle point, the linear interpolation between the two outside values of $f_\theta$ exceeds the middle value by the product of the two adjacent distances. This follows by restricting the squared norm to the line. If all three pass, this product is smaller than $\omega=1/(4m^2)$. If the digit vectors are not all equal, projection onto those coordinates is injective on the line, so each adjacent distance is at least $1/m$, a contradiction. Otherwise all sources coincide. Within a common key, column differences then belong to $hq\mathbb Z^3$. An adjacent distance is smaller than $1/m$, so this pair realizes an offset forbidden by (13).

### First moment and triple law

Let $U$ count all passing columns. Let $Z$ count ordered triples of distinct passing columns whose matrix $Y$ satisfies $|\det Y|\le\tau$. Put

$$
                    \mu=\frac{|\mathcal S|}{h^3 q K}\asymp \frac{1}{r^{86} F^2 m^2}.
$$

In particular $\mu N^3\asymp P$ and $\mu^2 N^3\asymp r^2/H$. We will show that

$$
                     \mathbb E U\gg P,\qquad
                     \mathbb E Z\ll P.
\tag{16}
$$

There are $\gg N^3$ eligible primitive columns, by taking the first two entries coprime. Each is nonzero modulo every prime dividing $h$. The special linear group is transitive on such residue columns, by completing to a basis of determinant one at each prime. Thus the first test has probability $\gg|\mathcal S|/h^3$ by Lemma 3, the cap has probability $1/q$, and Lemma 5 proves $\mathbb E U\gg\mu N^3\gg P$, uniformly in the shared source data.

For a fixed triple $Y$ of distinct eligible columns put

$$
                W(Y)=q^3\Pr(\text{all three residues lie in }V_q).
$$

For three distinct residues this is zero on affine collinearity and $O(1)$ otherwise. For two distinct residues it is $O(q)$, and for one it equals $q^2$. Indeed the affine group is transitive on ordered affinely independent frames of each size at most three. Count those frames in the cap and in the whole space.

Let $\mathcal O_S$ be the special linear orbit of $S$ modulo $h$. Conditional on the shared source data, for each such $Y$,

$$
 \Pr(Y\text{ passes})=
 \frac{|\mathcal S|^3}{q^3 K^3}\,W(Y)\,
 \mathbb E_S\left[
  \frac{1_{\mathcal P}\,1_{\{Y\bmod h\in\mathcal O_S\}}\, U_*(S,Y)}
        {|\mathcal O_S|}\right].
\tag{17}
$$

For fixed $G$ there is at most one source for each column, so summing over source assignments gives the displayed expectation with repetitions allowed. A uniform $G$ gives a uniform orbit element. Once the sources and $Y$ are specified, the keys and test vectors are fixed. Thus $U_*$ does not depend on which $G$ realizes the assignment. The exclusions of Lemma 6 are used only on compatible assignments.

## 5. From orbits to kernels

Whenever $|\det Y|\le\tau$ and $Y\bmod h\in\mathcal O_S$, we have $\det Y=t_S$ and $\mathcal E$ by Lemma 4. If $x$ is constant the three columns of $S$ coincide modulo $r$, and so do those of $Y$. Subtract the first column of $Y$ from each of the other two. This gives $r^2\mid\det Y$, the extra factor needed in (10). We may therefore restrict to $\mathcal E'$. Define $D_3$ to be the product of the primes dividing $h$ where $S$ has rank at most two. Let $\Lambda\subseteq\mathbb Z^3$ be the lattice of vectors reducing modulo $h$ into the row span of $S$. Then

$$
 I=[\mathbb Z^3:\Lambda]=D_2 D_3,\quad
 h\mathbb Z^3\subseteq\Lambda,\qquad
 |\mathcal O_S|\gg\frac{h^8}{D_2^3D_3^2}.
\tag{18}
$$

At a prime $p\mid h$ the local index is $p^{3-\operatorname{rank}(S\bmod p)}$. The orbit has size of order $p^8,p^6,p^3$ in ranks three, two and one. For full rank the stabilizer is trivial. In the lower ranks an ordered independent pair or a single nonzero column may be mapped to any such pair or column. Rank zero is excluded by Lemma 3. Multiply over the eight primes.

At fixed $S$ the rows of $Y$ belong to $\Lambda$. The factor outside their count in (17), besides $W$, $U_*$ and the indicators, is at most

$$
                         O(\mu^3 h D_2^3D_3^2).
\tag{19}
$$

### Nonzero determinant and a divisor sum

There is at most one possible determinant since $2\tau<h$. If nonzero it has absolute value below $q$, so $Y$ is invertible modulo $q$ and $W U_*\ll1$. We prove the following refinement of the counting argument of [1, Lemma 2.4 and Proposition 2.5]. Write $\sigma_{-1}(v)=\sum_{d\mid v}1/d$ for positive integers $v$.

**Proposition 7.** Let $R_1\ge R_2\ge R_3\ge1$ and $1\le|t|\le R_2$. The number of integer matrices of determinant $t$ whose three column lengths are at most $R_1,R_2,R_3$, respectively, is

$$
                      O\big((R_1 R_2 R_3)^2\,\sigma_{-1}(|t|)\big).
$$

**Proof.** Write the columns as $u_1,u_2,g v$, with $g>0$ and $v$ primitive. Write $u_2\times v=c w$ with $c>0$ and $w$ primitive. Then $gc\mid t$, $w\perp v$ and $|w|\le R_2 |v|/c$. The equation for $u_2$ at fixed $v,c,w$ puts $u_2$ on one integer line of step $v$, giving $O(R_2/|v|)$ choices. The equation $u_1\cdot w=t/(gc)$ gives $O(R_1^2/|w|)$ choices for $u_1$. Indeed, the plane lattice perpendicular to $w$ has determinant $|w|$ by primitivity and the spacing of its layers, and $u_2,v$ witness the second successive minimum bound. Apply [1, Lemma 2.2] to the translate.

For fixed $v,c$, the sum of $1/|w|$ over these possible primitive normals is $O(1+R_2/c)$. Below the second successive minimum of $\mathbb Z^3\cap v^\perp$ there are at most two primitive vectors, including signs. Above it we can use the same plane lattice bound, now $O(X^2/|v|)$ vectors up to radius $X$. Sum in dyadic bands up to $R_2 |v|/c$.

Since $c\le|t|\le R_2$, summing $1+R_2/c$ over $c\mid t/g$ costs $O(R_2\sigma_{-1}(|t|))$. Finally $\sum_{0<|v|\le R_3/g}|v|^{-1}\ll(R_3/g)^2$ and $\sum_{g\ge1} g^{-2}<\infty$. This proves the proposition.

Apply the change of basis in [1, Proposition 2.5] to $\Lambda$. For clarity, take a matrix $V$ with rows attaining successive minima $\lambda_i$ in increasing order. By the lattice product estimate [1, Lemma 2.1], $j=|\det V|/I$ is a bounded positive integer and $\lambda_1\lambda_2\lambda_3\asymp I$. The matrix $j Y V^{-1}$ has integer entries because the row lattice of $V$ has index $j$ in $\Lambda$. Its column lengths are at most $R_i=C_2 N/\lambda_i$ for a sufficiently large fixed $C_2$, by Cramer's rule and the row length bound $4N$ for $Y$. Its absolute determinant is $j^2|t_S|/I$, with $I\mid t_S$ since the rows are in $\Lambda$. We have $\lambda_3\le h$ and $N/h\gg L$ by (2), so for large $r$ this determinant is at most $R_2$. Also

$$
        \sigma_{-1}(j^2|t_S|/I)
             \le \sigma_{-1}(j^2)\sigma_{-1}(|t_S|)
             \ll \sigma_{-1}(|t_S|).
$$

The change is injective. Hence the number of matrices for this $S$ is $O(N^6 \sigma_{-1}(|t_S|)/I^2)$.

### The average divisor cost

We need

$$
 \mathbb E\!\left[D_2 1_{\mathcal P}1_{\mathcal E'}1_{\{t_S\ne0\}}
                         \sigma_{-1}(|t_S|)\right]\ll r^{-2},
$$

with the summand defined to be zero at $t_S=0$. If a coordinate is constant, use the second bound in (10) and $\sigma_{-1}(|t_S|)\ll\mathcal L$. Otherwise, on $\mathcal E$, both coordinates change and $D_2=1$. We will show that the divisor cost at fixed such labels and primes is bounded on average.

At $A_y$ vary a last-row digit of one of the repeated columns. In $t_S$ its coefficient is $B=\pm r(L/l)(u-v)$, where $u,v$ are the second entries of the other two integer lifts there. For $1\le d\le m$, conditional on everything except that digit, the probability of $d\mid t_S$ is at most $\gcd(B,d)/d+1/m$. We have $m<r$ and all the ordinary primes exceed $r$. The joint law of $u,v$ is dominated by an absolute constant times two independent uniform draws from $[0,rm)\cap\mathbb Z$, by Section 3. Hence

$$
       \mathbb E\gcd(B,d)
         \le\sum_{j\mid d} j\,\Pr(j\mid u-v)
         \ll \sum_{j\mid d}1 .
$$

Summing the probability bound with weight $1/d$ gives a bounded total, since $\sum_{j,k\ge1}(jk)^{-2}<\infty$. For $t_S\ne0$ the larger divisors contribute at most the number of divisors of $|t_S|$ divided by $m$, which is $O(1)$ by the elementary divisor bound. Indeed $|t_S|$ has polynomial size in $r$ and the number of divisors of $v$ is $O_\epsilon(v^\epsilon)$ for every fixed $\epsilon>0$. This follows by bounding $a+1$ by $p^{\epsilon a}$ for all powers of every sufficiently large prime and using one constant for each remaining prime. The desired expectation follows since $\Pr(\mathcal E)\ll r^{-2}$.

Combining the matrix count with (19) leaves only $D_2$ of the rank factors. The nonzero-determinant contribution is therefore

$$
                      O(\mu^3 N^6 h r^{-2})=O(P).
\tag{20}
$$

### Zero determinant

A singular matrix of three distinct primitive columns of our box has rank two. Indeed two such columns cannot be proportional because their last entries are positive. Its primitive integer kernel vector $n$ is unique up to sign, has no zero entry and has length $O(N^2)$ by a cross product of rows. Put $\sigma=n_1+n_2+n_3$. On the orbit,

$$
                Sn=0\bmod h,\qquad D_3=h .
\tag{21}
$$

The second assertion follows from the first and primitivity. Also $n\cdot\Lambda=h\mathbb Z$, by (21) and $h\mathbb Z^3\subseteq\Lambda$. Thus $\Gamma=\Lambda\cap n^\perp$ is a plane lattice of determinant $I|n|/h$, since parallel layers have spacing $h/|n|$. It reduces modulo $q$ onto the full perpendicular plane. In fact, $\mathbb Z^3\cap n^\perp$ surjects onto that plane by correcting any lift by a multiple of $q$ using Bézout, and its multiple by $h$ lies in $\Gamma$.

In a dyadic range $R\le |n|<2R$, suppose that all rows of $Y$ must lie in a sublattice of $\Gamma$ of index $j$. The number of possible matrices of rank two is

$$
                   O\left(\frac{N^6 h^3}{j^3 I^3 R^3}\right).
$$

If any exist the sublattice has two independent vectors of length at most $4N$, so [1, Lemma 2.2] bounds the number of choices for each row by a constant times $N^2$ divided by the plane determinant of the sublattice. Inserting the count into (19) with $I=D_2 h$ gives for a fixed $n$ the bound

$$
          O\left(\frac{\mu^3 N^6 h^3}{R^3}\right)
                       1_{\{Sn=0\bmod h\}}\frac{W U_*}{j^3}.
\tag{22}
$$

Here and below a bound on the weights is taken over the class of matrices being counted. We retain the indicators of $\mathcal E'$ and $\mathcal P$ in all averages.

### Auxiliary residues

Use $e_1,e_2,e_3$ for the standard basis.

- Distinct residues give $W U_*/j^3\ll1$.
- If residues $i,j'$ coincide and $n\bmod q$ is outside the line spanned by $e_i-e_{j'}$, equality imposes index $j=q$ on each row by plane surjectivity. Thus $W U_*/j^3\ll U_*/q\le K^2/q$. This includes three equal residues since $n\bmod q\ne0$ and we can choose a pair whose difference line misses that vector. Indeed for two equal and one different the weight before $U_*$ is $O(1/q^2)$, and for three equal it is $1/q$.
- Otherwise exactly two residues agree and $n\bmod q$ belongs to their difference line. Here $W U_*/j^3\ll q U_*$. Both $\sigma$ and the outside entry of $n$ are multiples of $q$. The outside entry is nonzero, so $R\gg q$.

By (20) and (22) our target after factoring out $\mu^3 N^6 h^3$, summed over the $O(\mathcal L)$ dyadic ranges, is

$$
                             O(r^{-2} h^{-2}).
\tag{23}
$$

We call a bound per range sufficient with power saving if it is $\preccurlyeq r^{-70-\delta}$ for some fixed $\delta>0$. This suffices even after summing all ranges since $h\asymp r^{34}\mathcal L$. In the first two residue cases we separate large normals in Section 6 from short ones, then split the short normals by whether their coordinate sum vanishes. The exceptional third residue case, at any length, is treated solely in Section 8.

## 6. Singularities at the seven primes

Fix three labels in $\mathcal E$. For the rest of the argument we use the following local estimates. Singularity at $l$ implies integer singularity of the matrix of the $P_l$ in (9), by the bound on $J_l$ in Lemma 4. Call a prime active when the matrix there has rank two and its one-dimensional kernel contains a vector of nonzero coordinate sum in the residue field. A local rank-two matrix is active precisely when its three columns are affinely independent.

**Lemma 8.** At each ordinary position, conditional on the labels and primes, the probability of local singularity is $\preccurlyeq 1/F_l$. At a position with $d_l=3$ the probability of activity is $\preccurlyeq 1/(r F_l)$. These upper bounds allow us to drop local admissibility.

**Proof.** Write $d'=d_l$ in this proof only. For a constant coordinate, affine dependence modulo $l$ implies integer collinearity of the three digit vectors. Indeed the two digit differences have all minors of order two zero modulo $l$, and these minors are $O(m^2)<l$ in absolute value. The probability of integer collinearity in the $d'$-dimensional digit box is

$$
                        O(m^{-d'}\log(2m)).
$$

Handle repeated points directly. Otherwise fix the first point and a primitive direction of maximum norm $s$ with $1\le s<m$. There are $O(s^{d'-1})$ directions and $O((m/s)^2)$ choices for the other two points along each direction. Summation proves the estimate for $d'=2,3$.

For a changed coordinate, place its repeated values first. After omitting the constant initial entry if $d'=2$, write the three lifts as

$$
                         U,\quad U+rD,\quad V .
$$

By the law at the end of Section 3, any prescribed triple $(U,D,V)$ has probability

$$
                        O((rm)^{-2d'}m^{-d'}).
\tag{24}
$$

Indeed $U,V$ specify the two residues and one digit vector at each, and $D$ specifies the remaining digits. Equality $D=0$ has probability $m^{-d'}$. For $D\ne0$, affine dependence forces $V$ to lie on the line through $U$ of direction $D$, again since the minors of the differences are smaller than $l$. There are $O(rm)$ choices of $V$ there. Using (24) and summing over $U,D$ gives $O((rm)^{1-d'})=O(m^{-d'})$ since $m\le r$. For $d'=2$ the initial entry is one, so singularity always implies affine dependence.

It remains to bound the active probability for $d'=3$. For a primitive integer vector $w$, the lattice $\mathbb Z^3\cap w^\perp$ has determinant $|w|$, by the spacing of its layers. When its second successive minimum is $O(B)$ the number of lattice points of length $O(B)$ is $O(B^2/|w|)$ by [1, Lemma 2.2], enlarging the radius by a constant as necessary.

For a constant coordinate write the lifts as $U,U+rD,U+rE$. Activity implies $D,E$ are independent and span a plane through the origin containing $U$, by integer singularity. Its primitive normal $w$ has length $O(m^2)$. In a dyadic band $s\le|w|<2s$ there are $O(s^3)$ choices for $w$. For each, the lattice count gives $O((m^2/s)^2)$ choices for $D,E$ and $O((rm)^2/s)$ choices for $U$. Each prescribed $(U,D,E)$ has probability $O((rm)^{-3}m^{-6})$, so the contribution per band is

$$
               O\left(s^3(m^2/s)^2((rm)^2/s)(rm)^{-3}m^{-6}\right)
                      =O(1/(rm^3)).
$$

For a changed coordinate in the active case, $D\ne0$ and $U,V$ are independent by reduction modulo $r$. For fixed $D$, a primitive normal $w$ to their plane is perpendicular to $D$ and has length $O((rm)^2)$. There are $O(s^2)$ choices in the band of size $s$, by prescribing two entries and solving for the third. Since the plane contains the two independent vectors $U,V$ of length $O(rm)$, for each normal the plane count gives $O(((rm)^2/s)^2)$ choices for $U,V$. Summing (24) over these choices and $O(m^3)$ possible $D$ gives

$$
             O\left(m^3 s^2 ((rm)^2/s)^2 (rm)^{-6}m^{-3}\right)
                       =O((rm)^{-2})=O(1/(rm^3))
$$

per band. Summing the logarithmically many bands proves the lemma.

### The singular rank average

Let $\mathcal D$ be the event that $S$ is singular at every prime dividing $h$. We have

$$
    \mathbb E[D_2 1_{\mathcal E'}1_{\mathcal P}1_{\mathcal D}]
                               \ll r^{-2}/\mathcal L .
$$

For a constant coordinate this is (10). If both coordinates change, $D_2=1$ and singularity at even one of the two-dimensional positions costs $\preccurlyeq m^{-2}$ by Lemma 8. Multiply by the probability of the label event. This bound uses the average over all random source data, not just the digits.

For $|n|\ge h/4$, the first two residue cases of Section 5 now follow. Their weight is bounded. For fixed $S$ the kernel in (21) has $D_2h$ classes modulo $h$, by the local ranks. Thus there are $O(R^3D_2/h^2)$ possible vectors. The singular rank average pays for all $O(\mathcal L)$ ranges, giving (23).

### Short normals of nonzero sum

Now assume $|n|<h/4$ and $\sigma\ne0$. As in the large-normal count we restrict to the first two residue cases of Section 5. We need only consider admissible $S$ singular at every prime. All rank-one places have equal columns by Lemma 3. They force $\sigma=0$ locally. The same is true at the inactive rank-two places. No two-dimensional digit position can be active since the first row is constant. The reserved position is also inactive since the $x$ coordinate repeats, so either two columns coincide and the third is independent of them, or all three coincide.

Let $B_0$ be the product of active primes and $A_0=h/B_0$. Then $A_0\mid\sigma$ and $R\gg A_0$, because $\sigma\ne0$. By (6),

$$
              B_0\ll(rm)^9,\qquad B_0/A_0=B_0^2/h\ll m.
\tag{25}
$$

There are $O(R/A_0)$ possible sums. At a fixed sum, the two free entries $n_1,n_2$ are prescribed modulo $B_0$, since the sum determines the kernel vector at each active prime. At each inactive rank-two prime the kernel is a line in the sum-zero plane. This imposes one nontrivial linear congruence on the two free entries modulo that prime. After substitution of the two classes modulo $B_0$, the allowed pairs therefore lie in a translate of a planar lattice in $\mathbb Z^2$ of index $A_0/D_2$, in a box of side $O(R/B_0)$.

A translate of a sublattice of $\mathbb Z^2$ of index $d$ has $O(X^2/d+X+1)$ points in a square of side $X$. Its first coordinates have spacing $a$ and the fibers spacing $d/a$ for some divisor $a$ of $d$, giving the bound directly. The total count is therefore

$$
           O\left(\frac{R^3D_2}{h^2}+\frac{R^2}{h}
                                  +\frac{R}{A_0}\right).
\tag{26}
$$

The first term is covered by the singular rank average. Relative to $R^3/h^2$, the last two terms cost $O(B_0+B_0^2/A_0)=O(m B_0)$ since $R\gg A_0$. Fix the subset of active positions, of size $t\le3$. The four two-dimensional positions must also be singular. By independence at fixed labels and primes, Lemma 8 and (6) give

$$
 \begin{aligned}
 mB_0\,\Pr(&\text{the specified positions active and}\\
           &\text{all four two-dimensional positions singular})
      \preccurlyeq m\,m^{-8} r^{2t}
      \preccurlyeq r^{-10/17}.
 \end{aligned}
\tag{27}
$$

Indeed at each active position $l/(r F_l)\asymp r^2$. Summing over the bounded number of subsets and using $\Pr(\mathcal E)\ll r^{-2}$ gives (23) with power saving for these two terms. Recall that in this section we consider only the first two cases of auxiliary residues, where the weight is bounded.

## 7. Short normals of zero sum

Assume $|n|<h/4$ and $\sigma=0$. Consider the first two residue cases of Section 5. The auxiliary residues must then all be equal for a positive contribution in (17). Three distinct residues in the cap are affinely independent, contradicting the nonzero affine relation modulo $q$. If precisely two agree, their outside coefficient must be zero modulo $q$. The zero sum then puts $n$ on the exceptional difference line modulo $q$, which is reserved for Section 8. Thus the auxiliary weight in (22) is $O(U_*/q)$.

### Local probabilities

Work at a fixed primitive $n$ and fixed labels in $\mathcal E$. For a changed coordinate with singleton index $k$, the local kernel test at an ordinary position costs probability

$$
               O\big((1+\mathcal L\,1_{\{2R\ge c_3(rm)^2\}})/l\big),
\tag{28}
$$

where $c_3>0$ is a fixed lower bound for $l/(rm)^2$ at all positions. Indeed $l\mid n_k$ is impossible for $2R<c_3(rm)^2$, and otherwise has probability $O(\mathcal L/(rm)^{d_l})$ by (7). If $l\nmid n_k$, use (24) with the repeated values first. Given $U,D$ there is at most one choice for $V$, since it is determined modulo $l$ and its entries are smaller than $l$. Summing over the $O((rm)^{d_l}m^{d_l})$ possibilities for $U,D$ gives $O((rm)^{-d_l})$. In probability estimates such as (28), the random denominator $l$ in the order bound can equivalently be replaced by its deterministic scale $(rm)^{d_l}$.

At an ordinary position for a constant coordinate the condition becomes

$$
                 l\mid\alpha_l,\qquad \alpha_l=\sum_i n_i d_i(l)
                                      \in\mathbb Z^{d_l}.
\tag{29}
$$

If this vector is nonzero, test a nonzero entry and apply (7). This costs $O(F_l^{-2})$ since $l/F_l^2$ grows by a power of $r$. When $\alpha_l=0$ and $R\gg m$, its probability is also $O(F_l^{-2})$. Indeed $\gcd(n_1,n_2)=1$ by primitivity and the zero sum, and $\max(|n_1|,|n_2|)\gg R$. For each digit component the two differences from the third digit are an integer multiple of $(n_2,-n_1)$. Thus once the third digit is fixed there are $O(1+m/R)$ choices.

The estimates multiply over the ordinary positions by the law at the end of Section 3. They use the original digit and prime distributions, with the kernel restrictions imposed inside the expectation. After deducing necessary conditions we can drop the cutoff involving random $h$ since (8) gives uniform comparisons.

### At least one changed coordinate

For $R<c_4rm$ with a sufficiently small constant $c_4>0$, use a two-dimensional position of a changed coordinate. After removing the last-row multiplier the kernel congruence is an integer equality, since $|n|<2R$ and the lift entries are bounded by $rm$. Reducing modulo $r$ gives $r\mid n_k$ for the singleton index. Thus $R\gg r$ in all ranges, permitting the preceding digit estimates.

There are $O(R^2)$ possible normals. Whenever $x$ changes, at all sizes of $R$ the position at $r$ gives $r\mid n_k$ for the singleton of $x$, since the two different columns there are independent. Hence the count improves to $O(R^2/r)$ in that case.

Combining label probabilities and local kernel probabilities from (28) and (29), for a fixed normal we have the following bounds up to logarithms.

$$
 \begin{array}{c|c}
 \text{changed coordinates}&\text{joint label and kernel bound}\\ \hline
 x,y&r^{-2}/L\\
 x&r^{-3}(rm)^{-7}m^{-20}\\
 y&r^{-3}(rm)^{-10}m^{-14}
 \end{array}
\tag{30}
$$

The last two bounds divided by the first are of orders $r^{-1}(r/m)^{10}$ and $r^{-1}(r/m)^7$, respectively. The comparison for $y$ alone saves $r^{-10/17}$ up to logarithms. For either pattern where $x$ changes, the count of normals instead saves $r^{-1}$. For $R<c_4rm$ all patterns save $r^{-1}$ from that count.

If $2R<c_3(rm)^2$, a repeated label pair must have different digits. Otherwise the two sources coincide and at any changed position the independent exceptional column would force $l\mid n_k$. Thus $U_*\ll m$ by Lemma 5, including the case of three distinct labels. For larger $R$ we use $U_*\le K\ll m^2$ since at most two keys agree. It follows that $U_*/R\ll m/r$ for $R<c_4rm$, and $U_*/R\ll 1/r$ for $R\ge c_4rm$.

Use $O(R^2)$ as the initial normal count and $r^{-2}/L$ as the initial label and kernel bound. With the savings just proved, (22) relative to (23) is at most

$$
      \preccurlyeq \frac{h^2}{Lq}
        \left(\frac{m}{r}\frac1r+\frac1r r^{-10/17}\right)
                  \preccurlyeq r^{-1/17}.
$$

Here $h^2/(Lq)\asymp r\mathcal L$ and $m\preccurlyeq r^{16/17}$. This is sufficient with power saving.

### Both coordinates constant

The labels cost $O(r^{-4})$ and the keys are the same. By Lemma 6 some $\alpha_l$ in (29) is nonzero. Thus $R\gg l/m\gg r^2m$, and two digit vectors differ, so $U_*\ll Km\ll m^3$. Using $O(R^2)$ normals, we obtain

$$
                   O\left(r^{-4}q^{-1}F^{-2}m^3/R\right).
$$

Relative to (23) this is $O(m^2/r^2)$ since $h^2/(q r^2 F^2)\asymp1$. This also gives power saving.

## 8. The exceptional pair of auxiliary residues

Suppose exactly two auxiliary residues, at $i,j$, coincide and $n$ reduces into the line spanned by $e_i-e_j$ modulo $q$. Let $k$ be the remaining index and write

$$
              n=a(e_i-e_j)+qb(e_k-e_j)+qt e_j,\qquad b\ne0.
\tag{31}
$$

In particular $R\gg q$. For fixed admissible $S$ satisfying the local rank conditions let $d_b$ be the product of rank-two primes at which $S_i=S_j$, where $S_i$ denotes column $i$. Let $d_a$ be the product of the other rank-two primes. Then $d_a d_b=h/D_2$.

At a prime of $d_b$ we must have $b=t=0$ locally, by independence of $S_j,S_k$. At a prime of $d_a$, $S_i-S_j$ and $S_j$ are independent by Lemma 3. Thus $b$ determines $a,t$ locally. At rank one the columns are equal, so $t$ vanishes locally. Consequently $b$ is a nonzero multiple of $d_b$ and determines $t\bmod h$ and $a\bmod d_a$. We have $|a|\ll R$ and $|b|,|t|\ll R/q$. The normal count times $q/R^3$ is bounded by

$$
 \begin{aligned}
  &\ll \frac q{R^3}\frac{R}{q d_b}
             \left(1+\frac R{qh}\right)\left(1+\frac{R}{d_a}\right)\\
  &= \frac{D_2}{h^2}\left(\frac hR+\frac1q\right)
                           \left(1+\frac{d_a}{R}\right)
   \ll \frac{D_2}{h^2}\mathcal L^2 .
 \end{aligned}
\tag{32}
$$

Here $h/q\asymp\mathcal L$ and $d_a\le h$. We must still account for $U_*\le K$.

Suppose some coordinate changes. The two positions with two digits for that coordinate must both be singular. Each costs $\preccurlyeq m^{-2}$ by Lemma 8 and contributes no rank-one factor. For all other positions use the unconditioned rank-factor bounds from the proof of Lemma 4. On the label event in question, the product including label probabilities is at most $O(r^{-2}(r/m)^7)$ even without $r^2\mid t_S$. Indeed, the extra factor $(r/m)^7$ allows for constant $x$ and changed $y$. Multiplying by $K m^{-4}$ up to logarithms leaves a power saving since $(r/m)^7 m^{-2}\preccurlyeq r^{-25/17}$. This applies in (32) by conditional independence at fixed labels and primes.

If both coordinates are constant but the three sources are not identical, an ordinary position has rank two. Indeed the collection of ordinary residues determines the source and we have (21). At a specified such position, in the product of rank-factor estimates replace $1+l/F_l^2$ by the singularity bound $\preccurlyeq 1/F_l$ of Lemma 8, because the rank-one factor there is absent. The other bounds are unchanged. This absorbs $K\ll F_l$ with a power saving since $l/F_l^2$ grows by a power. Sum over the seven choices.

For three identical sources we have $h\mid t$ by (31) and (21). If $t\ne0$, then $R\gg qh$. The middle expression of (32) is then $O(D_2/(q h^2))$, which absorbs $K$ with power saving after (10).

### Three identical sources with zero sum

It remains to treat identical sources and $t=0$. We count the integer columns directly in (19). The source equality gives differences divisible by $h$. Since $\gcd(a,qb)=1$ by primitivity, the kernel relation gives

$$
 Y_i-Y_j=hqb\,z,\qquad Y_k-Y_j=-ha\,z,\qquad
           0<|z|\ll N/(hR),\quad z\in\mathbb Z^3.
\tag{33}
$$

Here $Y_i$ are the columns, and $\max(|a|,q|b|)\gg R$. Lemma 5 gives $U_*\ll N/(hq|b||z|)$ using the pair $i,j$. Sum reciprocal lengths in dimension three and allow $O(N^3)$ choices of $Y_j$. For fixed $a,b$ the count weighted by $U_*$ is

$$
           \ll N^3\,\frac{N}{hq|b|}
                       \left(\frac{N}{hR}\right)^2
           =\frac{N^6}{h^3 R^2 q|b|}.
$$

If the radius in (33) is too small there are no triples. Multiplying by $W\ll q$ and summing over $O(R)$ values of $a$ and $0<|b|\ll R/q$ gives $O(N^6\log(2+R/q)/(h^3 R))$. Since $D_2=D_3=h$, (19) costs $O(\mu^3 h^6)$. For a fixed identical-source triple the resulting contribution is

$$
                         O(\mu^3 N^6 h^3\log(2+R/q)/R).
$$

Since $\sum_{R\gg q}\log(2+R/q)/R\ll1/q$ over dyadic $R$, this gives $O(\mu^3 N^6 h^3/q)$ after summation. Such a source triple has probability $|\mathcal S|^{-2}\asymp r^{-4}F^{-2}$. Since $h^2/(qr^2 F^2)\asymp 1$, this gives (20) after averaging. The proof of (16) is complete.

## 9. Selecting the points

By (16) the expected number of passing columns is at least $c_5 P$ and the expected number of bad ordered triples is at most $c_6 P$, with absolute positive constants. Keep each passing column independently with probability $\delta>0$ small enough that $c_6\delta^2<c_5/2$. The probability of keeping a bad triple is $\delta^3$ since its columns are distinct. Thus in some outcome the number of columns kept minus the number of bad triples left is at least $c_5\delta P/2$. Delete one column from each remaining bad triple as needed.

Project by dividing the first two entries by the third. The resulting points lie in the unit square and are distinct by primitivity. The area of a projected triangle equals the absolute determinant divided by twice the product of the three last coordinates. The minimum area is therefore at least

$$
                       \frac{\tau}{16N^3}\gg\frac{r}{P^2},
$$

using $\tau\asymp H/r$ and (2).

For any sufficiently large $n$ put

$$
                 X=c_7 n^{17/1494}(\log n)^{-19/1494}
$$

with $c_7$ a sufficiently large fixed constant. Take a prime $r\equiv1\bmod3$ in $[X,2X]$ by the prime number theorem in progressions. Since $P\asymp r^{1494/17}(\log r)^{19/17}$ and $(19/17)(17/1494)=19/1494$, we have $n\le c_5\delta P/2$ and $P\ll n$. Keep any $n$ of the resulting points. This proves Theorem 1.

## 10. Reproduction and scope

The supplementary program **check.py** uses only the standard library of Python 3.10 or later. Run it with assertions enabled. It expands (4) over the rationals, checks a small example of (5), constructs sample lifted columns, verifies (11) and the determinant window, and checks exponent calculations by rational arithmetic. The finite tests illustrate the construction. The asymptotic result follows from the argument in Sections 2–9.

The result concerns unrestricted real points in the unit square. It leaves the optimal exponent open and includes a logarithmic loss at $17/1494$. No practical size threshold or full formal verification is claimed. Alswek directed and organized this research. OpenAI Codex developed the arguments, wrote the code and prepared the manuscript.

## References

[1] OpenAI. [A power improvement in the Heilbronn triangle lower bound](https://github.com/openai/math/tree/main/preprints/A-power-improvement-in-the-Heilbronn-triangle-lower-bound-September-25-2026). 25 September 2026.

[2] D. Niedbala Giraudin. [A composite modulus and Frobenius digits in the Heilbronn triangle construction](https://hexagonmath.org/pdf/2611.00095v1). November 2026.

[3] Alex Lipkinz. [Heilbronn triangle, K68](https://github.com/pumpkinhe4d/heilbronn-lean/tree/c8efbafe67a9ff426328bac7ea72112a1f3505c4). See [verifier entry 387](https://github.com/bigospeedrun/verifier/issues/387). December 2026. See also I. Blinov, [Heilbronn triangle bounds](https://github.com/littleBro/heilbronn-triangle-bounds/blob/e29a2912f7596bb79a7811b10193751f7712b66c/README.md), and M. Petersen, [composite-modulus formalization](https://github.com/mvp593/math/tree/c1dec534ec5d856f7b76aa8d92d8623c99c93e89), 2026.

[4] Devin Wright. [A smaller digit alphabet in Lipkinz's K68 construction](https://github.com/d3lefts/d3lefts/tree/80b7e53512d28f46d536c2565ca1b516752b4fa1/research/optimization-constants/2026-12-17/103a). 17 December 2026.

[5] Optimization Problems contributors. [Heilbronn triangle saving exponent, entry 103a](https://teorth.github.io/optimizationproblems/constants/103a.html). Table and bibliography, consulted 18 December 2026.
