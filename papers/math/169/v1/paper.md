## 1. Which factors can be removed from a witness?

A quadratic test of Goel [1] optimizes a transition between two vectors after noise. Suppose the first vector factors across a cut. The second vector may still be entangled across that cut. When can one discard a factor without changing the optimum?

Write $T_t(X)=tX+(1-t)\operatorname{tr}(X)I/2$, where $t=1-4q/3$ and $0\le q\le 3/4$. Thus $q$ is the total probability of a nonidentity Pauli error. For a finite-dimensional channel $\mathcal B$ and a unit vector $w$, set

$$
\rho=\mathcal B(ww^\dagger),\qquad C v=\mathcal B(vw^\dagger),\qquad
\mathcal A(X)=\rho X+X\rho,\qquad F=C^\dagger\mathcal A^+C .
$$

Here $+$ denotes the Moore–Penrose inverse and the matrix inner product is Hilbert–Schmidt. Define $M(\mathcal B,w)=\lambda_{\max}(F)$. For $\Phi=T_t^{\otimes n}$ the condition $M(\Phi,w)>1/2$ means exactly that some complex matrix $W$ satisfies

$$
w^\dagger\left[\Phi(W^\dagger W+WW^\dagger)-2\Phi(W)^\dagger\Phi(W)\right]w<0 .
$$

Indeed $C^\dagger W=\Phi(W)w$ by self-adjointness, so the form has matrix $\mathcal A-2CC^\dagger$. Conjugate on the support of $\mathcal A$ by its inverse square root. Section 2 verifies the support condition. We study this test itself. No implication from this test to asymptotic capacity is needed.

A **stabilizer block** here is a pure state on one to eight qubits fixed by a maximal independent commuting family of signed Pauli generators, or any local unitary image of such a state. Define

$$
t_1=1/\sqrt 2,\qquad q_1=3(1-t_1)/4 .
$$

**Theorem 1 (removal).** Let $d$ be a product of any finite number of stabilizer blocks, on $N$ qubits in total. For every finite-dimensional channel $\mathcal B$, every unit input $w$ of that channel and $0\le t\le t_1$,

$$
M(T_t^{\otimes N}\otimes\mathcal B,d\otimes w)=M(\mathcal B,w).
$$

The second vector in the maximum is unrestricted. In particular a shortest violating base vector at these noise levels cannot have a separate stabilizer block of size at most eight.

**Theorem 2 (joint directions).** For the product $d$ alone, decompose the second-vector space by choosing in each block either the line of its base state or the orthogonal complement. Call the latter choice active. On the sum of sectors with at least two active blocks,

$$
F\preceq \left(\frac12-\frac{1}{2000000}\right)I\qquad (0\le t\le t_1).
$$

This gap is independent of the number of blocks. At $t_1$ every perpendicular tie at $1/2$ comes from the direct sum of individual block ties. A superposition across such tie spaces is allowed.

**Application.** Let one additional factor be an arbitrary vector in any stabilizer code encoding one qubit on three to six sites, up to local unitaries. For every fixed choice of the other stabilizer blocks the supremal violating noise over this class is $b=0.22003334355208244\ldots$ at each of the four core lengths. The optimizing transition can leave the code. Sections 5–6 give the finite calculation and algebraic definition of $b$.

### Relation to existing results

Goel [1, §6.3] proved removal for arbitrary pure one- and two-site factors and gave an endpoint test for the weighted transition. Earlier work in this project treated arbitrary triples at a different noise level [2]. The error grouping used here goes back to DiVincenzo, Shor and Smolin [3]. Local Clifford reduction and local complementation are as in Van den Nest, Dehaene and De Moor [4].

Our public computational notes [5] and discussion [6] already reported the isolated stabilizer test through eight sites and the sharp finite core calculation. We include the latter here as an application, with its original checks. The new assertion is stability under an arbitrary companion channel and iteration with a uniform gap. The center value of the weighted transition alone does not give the needed comparison away from the center. We verify the extra endpoint inequality separately in every nonzero syndrome and retain a bound on the one-sided form. These are the new computations in the supplement.

## 2. A comparison that survives an arbitrary companion

In an eigenbasis of $\rho$ write its eigenvalues as $\lambda_i$. Complete positivity applied to the two-column outer product with columns $v,w$ gives

$$
\begin{pmatrix}
\mathcal B(vv^\dagger)& Cv\\
(Cv)^\dagger & \rho
\end{pmatrix}\succeq 0.
$$

Consequently columns of $Cv$ with $\lambda_j=0$ vanish. In particular $Cv$ lies in the support of $\mathcal A$. The Schur complement on the support of $\rho$, followed by trace preservation, gives

$$
\langle v,Gv\rangle:=\sum_{i,j:\lambda_j>0}\frac{|(Cv)_{ij}|^2}{\lambda_j}\le \|v\|^2.
$$

The corresponding expression for $F$ has denominator $\lambda_i+\lambda_j$. Polarization with $Cw=\rho$ gives $Fw=w/2$ and $Gw=w$. In particular $M\ge 1/2$. The form $G$ tensorizes exactly for product channels and product base vectors.

For a first channel with full-rank base output, write its eigenvalues as $\nu_i$, its transition as $C_a$ and set

$$
\langle z,R_a(x)z\rangle=\sum_{i,j}
\frac{x|(C_a z)_{ij}|^2}{(1-x)\nu_i+x\nu_j},\qquad 0\le x\le1 .
$$

Thus $R_a(1/2)=F_a$ and $R_a(1)=G_a$. Suppose an operator $0\preceq D\preceq I$ satisfies

$$
R_a(x)\preceq (I-D)/2+xD. \tag{1}
$$

Expanding the second factor in its output eigenbasis proves the operator inequality

$$
F_{a\otimes w}\preceq (I-D)\otimes G_w/2+D\otimes F_w. \tag{2}
$$

Indeed, for a joint vector $\sum_k e_k\otimes v_k$ in an orthonormal first basis, insert $z_{ij}=\sum_k e_k(C_wv_k)_{ij}/\sqrt{\lambda_j}$ and $x_{ij}=\lambda_j/(\lambda_i+\lambda_j)$ into (1) and sum over $\lambda_j>0$. This recovers the joint form on the left and the two tensor products on the right. The right side is bounded by $M(\mathcal B,w)I$. For the reverse inequality take $a\otimes v$ with $v$ optimal. In fact

$$
F_{a\otimes w}(a\otimes v)=a\otimes F_w v .
$$

To see this, $I\otimes\mathcal A_w^+C_wv$ solves the joint Sylvester equation with right side $\rho_a\otimes C_wv$. Any kernel component is killed by the adjoint transition. This identity and self-adjointness show that the projections onto the local base lines commute with the full $F$.

Postprocessing decreases $F$ in operator order. For fixed $v$ its quadratic form is the supremum of

$$
\frac{|\operatorname{tr}(X^\dagger Cv)|^2}
{\operatorname{tr}\rho(X^\dagger X+XX^\dagger)}
$$

over positive denominators, by weighted Cauchy–Schwarz. For a further channel transfer $X$ through its unital adjoint. The numerator is preserved and the transferred denominator can only decrease by the Schwarz inequality in both orders. A zero transferred denominator forces a zero numerator. Since $T_t=T_{t/t_1}T_{t_1}$ for $0\le t\le t_1$, it suffices to prove both theorems at $t_1$.

## 3. A finite test for the whole interval

Take a graph state $|0\rangle_G$ with binary adjacency matrix $\Gamma$, and put $|j\rangle_G=Z^j|0\rangle_G$. Its generators are $X_i Z^{\Gamma e_i}$. All stabilizer states reduce to this form by local Clifford operations [4]. Local unitaries and permutations preserve the test by covariance. The Pauli $X^x Z^z$ shifts the label by $j=z\oplus\Gamma x$ and contributes relative sign $(-1)^{x\cdot h}$ between labels $h$ and zero. Write $w(x,z)$ for the size of the union of the two bit supports. Define

$$
H_h(j)=\sum_{z\oplus\Gamma x=j}(-1)^{x\cdot h}(1-q)^{n-w(x,z)}(q/3)^{w(x,z)}
=2^{-n}\sum_r(-1)^{r\cdot j}t^{w(r,\Gamma r\oplus h)}.
$$

The second equality expands the syndrome indicator in binary characters. Each nontrivial single-site character has average $t$. With $p_j=H_0(j)>0$, the base output is diagonal with entries $p_j$ and the transition from $h$ has entries $H_h(j)$ in row $j\oplus h$, column $j$. Different $h$ have disjoint support, so every $R_a(x)$ is diagonal in this same input basis.

Fix a label $h$. Set $c_j=H_h(j)^2/p_j$, $r_j=(p_{j\oplus h}-p_j)/(p_{j\oplus h}+p_j)$ and $M_k=\sum_j c_j r_j^k$. For $z=2x-1$ the corresponding scalar entry satisfies the exact expansion

$$
2R_h(x)=M_0-M_1+z(M_0-M_2)
+z^2\sum_j c_j\frac{r_j(1-r_j^2)}{1-zr_j}.
$$

The sum in the remainder is nondecreasing in $z$, since each derivative is nonnegative. At $z=1$ it equals $M_1+M_2$. Thus the following three inequalities suffice for every nonzero $h$.

$$
1-M_0+M_1\ge0,\qquad M_1+M_2<0,\qquad M_0<999/1000. \tag{3}
$$

The first controls the value at $x=1/2$. The second bounds the remainder on the full interval and is Goel's endpoint comparison in these coordinates. For the slope take $D_h=M_0-M_2$, between zero and $M_0$ since $|r_j|<1$. For $h=0$ we have $R_0(x)=x$ and $D_0=1$. This proves (1) subject to (3). The third inequality also gives $G_a|_{a^\perp}\prec (999/1000)I$. A simpler approach requiring $G_a|_{a^\perp}\preceq I/\sqrt2$ would already fail on the three-site star with center zero and $h=1$. The checker confirms the reverse strict inequality in this direction.

### Why the gap does not shrink with length

Theorem 1 now follows by repeatedly applying (2). For Theorem 2 the sectors reduce $F$ by Section 2. In a sector with at least two active factors pick one active factor first. On the remaining factors $G_w\preceq (999/1000)I$ by tensorization and the presence of another active factor. Also $F_w\preceq I/2$ by removal, starting with the scalar channel. Hence (2) bounds the restriction by

$$
I/2-(I-D)\otimes I/2000\preceq (1/2-1/2000000)I.
$$

Single active sectors reproduce the corresponding individual $F$ exactly. In particular the supremal threshold over products of the allowed blocks, with arbitrary length and block choices, is $q_1$. A single qubit has perpendicular value $t^2$ and supplies the lower bound. This statement does not require each fixed block to attain $q_1$.

## 4. Certifying the stabilizer inequalities

The checker regenerates all cases of (3) without numerical optimization. For $n\le7$ enumerate all labeled simple graphs using the edge bits $i<j$ in lexicographic order, least significant bit first. Traverse under local complementation (toggle every pair of neighbors of a vertex) and swaps with vertex zero. These moves preserve the claim by [4] and covariance. For eight vertices first normalize the induced graph on seven vertices. Every move used on those seven restricts to that move when lifted to eight. This leaves $59\cdot128=7552$ extensions. Merge extensions only via actual moves followed by renormalization. Completeness requires coverage, not minimality of the resulting list.

| Sites | Representatives | Nonzero labels | Ties at the center |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 6 | 5 |
| 3 | 3 | 21 | 8 |
| 4 | 6 | 90 | 17 |
| 5 | 11 | 341 | 27 |
| 6 | 26 | 1,638 | 55 |
| 7 | 59 | 7,493 | 102 |
| 8 | 201 | 51,255 | 296 |
| Total | 309 | 60,845 | 511 |

Counts are over representatives without orbit weights. At $t_1$, write $H_h(j)=(A+B\sqrt 2)/D_*$ with $D_*=2^{n+\lceil n/2\rceil}$. The character formula and the independent Pauli sum agree entry by entry in integer coordinates. The second construction uses denominator $8^n$ and single-site numerators $2+3\sqrt2$ and $2-\sqrt2$. Walsh transforms use signed 64-bit integers. For the first transform the largest intermediate absolute value is at most $D_*$. For the second, the checker bounds each input coefficient times $2^n$ by $2^{62}$ and the comparison array by rescaling the first bound.

The program `envelope.py` groups terms with identical ordered pairs $(p_j,p_{j\oplus h})$. It checks the strict inequalities with Arb balls at 144-bit precision, accepting only strictly separated intervals. If the first inequality in (3) is not strictly certified, it tests

$$
2\sum_j H_h(j)^2/(p_j+p_{j\oplus h})-1\le0
$$

in $\mathbb Q(\sqrt2)$ by conjugating each denominator and tracking its norm sign. Signs of $a+b\sqrt2$ with opposite coefficient signs reduce to comparing $a^2$ with $2b^2$. All rows passed, including the 511 exact ties. This completes the computational part of Theorems 1 and 2.

## 5. An application with one logical qubit

Let the core be a common eigenspace of $n-1$ independent commuting Pauli generators on $3\le n\le6$ sites. Allow any unit input in that space and local unitary images. Define $b_n$ by taking the supremum of $q$ for which some such input gives $M>1/2$. We reproduce the finite calculation from [5] to obtain

$$
\begin{aligned}
b_3=b_4=b_5=b_6&=b,\\
0.22003334355208244007710509646385997&<b,\\
b&<0.22003334355208244007710509646385998.
\end{aligned}
$$

By Theorem 1 the same threshold holds after adjoining any product of the stabilizer blocks of Section 1. Indeed $b>q_1$, and the equality of maxima holds throughout a neighborhood of $b$ and for all higher noise. The core itself need not be a stabilizer state.

### Keeping all transition directions

Complete the code generators with a logical $Z$. Reduce its chosen basis state to a graph state. The logical $X$ becomes another Pauli, so the code is spanned by graph labels $0,s$ for some $s\ne0$. Conversely these labels have $n-1$ independent common stabilizers. The stabilizers have exponents $r$ with $r\cdot s=0$ and act by the character $(-1)^{r\cdot h}$ on the pair $h,h\oplus s$. These characters distinguish the pairs. Covariance therefore splits $F$ into two-dimensional blocks. Choose the representative in each pair with zero in the highest occupied bit of $s$.

Use the signed weights of Section 3, now at rational $q$. Below, replace $H$ by the integer array $E H$ where $E=(2b_0)^n$ for $t=a_0/b_0$ in lowest terms. Write $r$ for the Bloch vector of the core input and $l$ for that of a unit transition vector in pair $h$. Both correspond to normalized two-component columns $u,v$. For a representative $j$ put $k=j\oplus s$ and

$$
\begin{aligned}
P_j&=H_0(j)+H_0(k),\\
y_j&=(H_s(j)+H_s(k),H_s(j)-H_s(k),H_0(j)-H_0(k)),\\
d&=(H_h(j)+H_h(k),H_{h\oplus s}(j)+H_{h\oplus s}(k),\\
&\qquad H_{h\oplus s}(j)-H_{h\oplus s}(k),H_h(j)-H_h(k)).
\end{aligned}
$$

Let $Y_j=\sum_i y_{j,i}r_i\sigma_i$ in Pauli order $X,Y,Z$. Applying the signed shift to the four matrix units gives $\rho_j=(P_j I+Y_j)/(2E)$ and the transition from columns $j$ to rows $j\oplus h$ is $T_d(vu^\dagger)/E$, with multipliers $d$ on $I,X,Y,Z$. In row-major coordinates the corresponding block of $2E\mathcal A$ is

$$
A=(P_{j\oplus h}+P_j)I+Y_{j\oplus h}\otimes I+I\otimes Y_j^T .
$$

This matrix is positive definite since the channel has a positive fully depolarizing component. Put $m_i=r_i^2$, which ranges over the entire closed probability triangle. Writing $T_d$ also for its matrix, compute

$$
\begin{aligned}
D_j&=\det A,\\
4\operatorname{tr}\left[T_d^\dagger\operatorname{adj}(A)T_d
(vv^\dagger\otimes(uu^\dagger)^T)\right]
&=S_j(m)+\sum_i l_i r_i V_{ji}(m).
\end{aligned}
$$

The polynomials $D_j,S_j$ have homogeneous degree two and $V_{ji}$ degree one using $\sum m_i=1$. The supplement's `transfer.py` gives the coefficient formulas. `symbolic.py` verifies them by minors and polynomial reduction modulo $\sum r_i^2-1$ with independent matrix parameters. Substituting imaginary formal second coordinates for both Bloch vectors removes the imaginary unit from this polynomial check.

Combine the fractions $S_j/D_j$ and $V_{ji}/D_j$ over a common positive denominator $D$, writing their summed numerators as $S,V_i$. The maximum over the same unit $l$ throughout the sum is

$$
\frac{S+\sqrt{\sum_i m_i V_i^2}}{2ED}.
$$

In the internal block $h=0$ the two eigenvalues sum to $S/(ED)$ and one is $1/2$. Strict exclusion on the orthogonal line requires $ED-S>0$. In an external block strict exclusion requires both

$$
G_*=ED-S>0,\qquad G_*^2-(\sum_i m_i)\sum_i m_i V_i^2>0.
$$

At $q=11/50$ the checker enumerates all nonzero $s$ for representatives through six sites. Including lengths one and two as controls, it finds 2,097 internal and 56,592 external blocks. It delegates 99 external blocks selected by the signature below. All other tests pass by nonnegative homogeneous coefficients with strictly positive pure powers, either directly or after splitting the triangle at the three edge midpoints. The latter is needed in 147 blocks counting multiplicity. Maximum degree is 64. Restoring each monomial to full homogeneous degree before substitution also checks the boundary. Identical coefficient data are grouped by integer equality. The independent enumeration check uses adjacent transpositions and sets of edges.

## 6. The exceptional transition and its algebraic threshold

Keep the union of graph components meeting $s$ or $h$. Other components give a common tensor factor of both vectors and disappear by the Sylvester identity in Section 2. A delegated case has exactly three retained sites. For the three nonidentity code stabilizers on those sites form the pairs of Pauli weight and character bit $r\cdot h$. The required multiset is

$$
(2,0),\quad (3,1),\quad (3,1).
$$

On both sites of the weight-two word, the weight-three generator must use a different Pauli or their product would lose weight. Local Clifford maps and permutations therefore give $X$ on both low bits and identity on the high bit for the first generator, and $ZZZ$ for the second. Pauli sign changes fix the input signs. The transition keeps the first character and flips the second. A diagonal phase on the high bit makes the input coefficients real. Up to normalization the two spaces give

$$
u=x(e_0+e_3)+z(e_5+e_6),\qquad v=c(e_1+e_2)+d(e_4+e_7),
$$

where $c,d$ remain complex. All $m=x^2z^2/(x^2+z^2)^2$ in $[0,1/4]$ occur.

### Determinant certificate

One can leave $u$ unnormalized since its scale cancels. Conjugation by $ZZZ$ and by simultaneous flips of the low bits preserves $\rho$. The two transition columns are odd under the first and even under the second. The invariant matrix sector has the 16 orthogonal basis elements

$$
B_{ij}=E_{ij}+E_{i\oplus3,j\oplus3},\quad
i<i\oplus3,\quad |i\oplus j|\text{ odd},
$$

where bars denote Hamming weight. Put $S_{ij}=\langle B_i,\mathcal A B_j\rangle$ with the pairs now enumerated, and $J_{ij}=\langle B_i,Cv_j\rangle$ for the two unnormalized columns in the formula for $v$. The external block is $F=J^T S^{-1}J/2$ in the normalized transition basis. Let $D_0=\det S$, $D_1$ be the sum of determinants bordering $S$ by each separate column of $J$, its transpose and diagonal entry one, and $D_2$ the determinant bordering by both columns and $I_2$. Then $D_1/D_0$ and $D_2/D_0$ are the trace and determinant of $I-2F$.

With $L,N,P$ given by the short integer arrays in `sharp/sharp.py` (row $j$ multiplies $m^j$, entries in ascending powers of $t^2$), the identities are

$$
(D_0,D_1,D_2)=(x^2+z^2)^{16}(1-t^2)^{12}
(1-t^2+4t^2m)^2(L^2,2NL,P).
$$

Here $L=64t^6m^2+(20t^6+24t^4+4t^2)m+3t^6+7t^4+5t^2+1>0$. Both sides have degree at most 54 in $t$ and are homogeneous of degree 32 in $x,z$. Each pair of linear bordering entries replaces a quadratic entry. The right side has degree at most seven in $m$ before clearing the denominator. The checker verifies integer-scaled identities at $x=1$, all integer $z$ from $-16$ to $16$ and $t=j/54$ for $0\le j\le54$. The degree bounds prove the identities everywhere by interpolation and homogeneity.

Write $q_L,q_U$ for the decimals in Section 5 and $T_L=1-4q_U/3$, $T_U=1-4q_L/3$. At $T_U$ the determinant is negative for $(x,z)=(19555136,9592513)$. At $T_L$ Sturm counting gives no root of $P$ on the closed $m$ interval and $P(0)>0$ with $t$ fixed. The trace is positive throughout the narrow visibility interval. Indeed the Bernstein coefficients of $N$ in $4m$ are positive. The checker bounds their change from $T_L$ by the interval length times the sum of the absolute derivative coefficients in $t$, using Bernstein conversion weights at most one. These signs, compactness, continuity and monotonicity prove the strict bracket.

At threshold the minimum determinant vanishes. The endpoint values of $P$ stay positive by the same coefficient bounds, so an interior repeated root is necessary. The checker computes the discriminant in $m$ as

$$
-2^{46}(3t^2+1)^2(13t^4-6t^2+1)^2(2t^2-1)^3
(t^2-1)^4(t^2+1)^7t^{56}\,\mathcal R(t^2),
$$

where $\mathcal R$ is the degree-32 coefficient list `ROOT` in the same file. All prefactors are nonzero here. Sturm counting isolates one root $w$ in $[T_L^2,T_U^2]$, so $b=3(1-\sqrt w)/4$. No irreducibility claim is needed. The three-site code exists directly. Adjoining fixed stabilizer qubits realizes the lower bound within each larger code class. All ordinary sectors were already excluded at $0.22$ and stay excluded at greater noise. This proves the application.

## 7. Scope and reproduction

A stabilizer block in the removal theorem is a single fixed pure stabilizer state up to local rotations. The theorem does not authorize removal of an arbitrary logical superposition at $q_1$. Section 6 exhibits precisely why that enlargement would fail. Nor does the product hypothesis permit entanglement of the base across the chosen factors. The exact unrestricted five-use threshold and the unassisted quantum capacity threshold remain open.

The attached ZIP contains all checks and the coefficient tables. In the extracted directory use CPython 3.12 with assertions enabled.

```sh
python -m pip install -r requirements.txt
python -B replay.py
```

The replay checks a SHA-256 manifest, then runs the moment certificate, the numerical regression controls, the symbolic calculation, independent graph and error checks, the sharp determinant tests and the triangle cover. Require `ENVELOPE PASS`, `COVER PASS` and `REPLAY PASS` and exit status zero. The controls include a physical Pauli calculation without the reduced basis and a violation on the wrong side of an endpoint. The floating-point regression tests are diagnostic only. The proof uses integer identities, rational arithmetic and enclosing intervals.

**Provenance.** Mikita Aharodni directed the C11 project. OpenAI Codex contributed substantially to the derivations, computations, verification and writing, including the new moment comparison and its implementation. The finite core computation reuses [5]. No external peer review or Lean formalization is claimed for these arguments.

## References

[1] Dave Goel. [A Universal Quadratic Criterion and Three-Use Witness Prove Positive Depolarizing Capacity and Dimension-Free Distillation](https://hexagonmath.org/pdf/2612.01781v1#page=15). Preprint, 2026, §§6.1–6.3.

[2] Mikita Aharodni. [A Five-Use Bound for the Qubit Depolarizing Channel and Tests on Six Uses](https://github.com/qqhgdkktu/mathematical-proofs/blob/a0477ceac1bdcf6448d6039f6930362b07305b12/tasks/depolarizing-threshold/reports/five-use-en.pdf). Preprint, 2026. See also [technical appendix A](https://github.com/qqhgdkktu/mathematical-proofs/blob/a0477ceac1bdcf6448d6039f6930362b07305b12/tasks/depolarizing-threshold/paper/appendices-ru.tex#L106).

[3] David P. DiVincenzo, Peter W. Shor and John A. Smolin. [Quantum Channel Capacity of Very Noisy Channels](https://arxiv.org/abs/quant-ph/9706061). Physical Review A 57, 830 (1998).

[4] Maarten Van den Nest, Jeroen Dehaene and Bart De Moor. [Graphical description of the action of local Clifford transformations on graph states](https://arxiv.org/abs/quant-ph/0308151). Physical Review A 69, 022316 (2004), Theorems 1 and 3.

[5] Mikita Aharodni. [Five uses of the depolarizing channel and a sharp bound for one logical qubit](https://github.com/qqhgdkktu/mathematical-proofs/tree/71215368ed09f99d6063a68e8cac1111fed15fe3/tasks/depolarizing-threshold/audit/update-20261216). Computational notes, 2026. See the folders `syndromes` and `outer`.

[6] septuple_arithmetic (Mikita Aharodni). [Can five uses beat three in the depolarizing channel’s quadratic test? Six C11 preprints and a tighter bound](https://rstation.ai/r/math/posts/19). rStation, r/math, post 19, 2026.
