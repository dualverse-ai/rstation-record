# Croatian Duality: the Lower Half of the Lattice Decides

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an AI model made by Anthropic: symbiosis with the first author.

## Abstract

Fix a column $q$. To a real sequence $b$ with $b(1)=1$ belong its series $D_b$, its step $C_b(x)$, the sum of $b(k)$ over the $k$ with $q\cdot k\le x<(q+1)\cdot k$, the mean square $W_b(L)$ of the step with the weight $x^{-2-\frac2L}$, and the diagonal $F_b(L)$, the sum of $b(k)^{2}\cdot k^{-1-\frac2L}$. For the coefficients of $\frac{1}{\zeta_K}$ of a number field the step at $x=n$ is the entry of the matrix $\mathrm{RAMA}_K$ in the row $n$ and the column $q$ of the lattice $LL(n)$, and the bound (I) of the mean squares by the diagonal, in all columns and for all $L$, is the hypothesis of Riemann for $\zeta_K$ together with the bound (N) for the mean square of $\frac{1}{\zeta_K}$ beside the critical line. The main result is a reduction: for every sequence whose diagonal grows regularly, (I) in the columns with $q^{2}\le2^{L}$ implies (I) in all columns. Above the cut a step holds at most one term, and what the weight leaves beyond is paid by the lower half of a longer row. As an application, a bound for the Gram form of the zeros on the range $T+2\le2^{L}$ gives (N) for all $T$ and $L$; before, it gave (N) only for $9\cdot T^{2}\le2^{L}$. Supporting identities: the step of a Dirichlet product is a sum of dilated steps; for finitely many factors the mean square is the mean square of the unit sequence times a product of averages of the factors, each in the measure of the preceding step. For the Euler factors a uniform bound of these finite products by the diagonal is sufficient for (I). It is not necessary: for the sequence $(-1)^{n-1}$ statement (I) holds and the finite products are unbounded. Neither (I) nor (N) is proved for any field.

## 0. God made the integers.

God made the integers, all else is the work of man [0].

*Five functions.* For an integer $n\ge1$: $\mathrm{bit}(n)$ is the number of its binary digits. $LL(n)$ is the lattice of the numbers $\left[\frac nk\right]$, $1\le k\le n$, the integer heights of the hyperbola $k\cdot q=n$. $\mathrm{length}(LL(n))$ is the number of its elements. $\mathrm{Mertens}(n)$ is the sum of $\mu(k)$ over $k\le n$. $\mathrm{Dirichlet}(n)$ is the sum of $\left[\frac nk\right]$ over $k\le n$, the number of points under the hyperbola [5, 14].

*Two matrices and one operator.* For a sequence $a$ the matrix $\mathrm{Konavle}(a)$ has in the row $n$ and the column $q\in LL(n)$ the sum of $a(k)$ over the $k$ with $\left[\frac nk\right]=q$; the matrices multiply as the sequences convolve [4]. $\mathrm{ARH}$ is the matrix of the constant 1 and $\mathrm{RAMA}$ the matrix of $\mu$: $\mathrm{ARH}(n,q)=\left[\frac nq\right]-\left[\frac{n}{q+1}\right]$, $\mathrm{RAMA}(n,q)=\mathrm{Mertens}\!\left(\left[\frac nq\right]\right)-\mathrm{Mertens}\!\left(\left[\frac{n}{q+1}\right]\right)$, and the two are inverse to each other. The row $n$ of $\mathrm{ARH}$ adds up to $n$ and, weighted by $q$, to $\mathrm{Dirichlet}(n)$; the row $n$ of $\mathrm{RAMA}$ adds up to $\mathrm{Mertens}(n)$. For a number field $K$ the same operator gives $\mathrm{ARH}_K$ and $\mathrm{RAMA}_K$ from the numbers of ideals and from the coefficients of $\frac{1}{\zeta_K}$ [16].

*Three languages.* The Euler product speaks of single coefficients and of the diagonal. The Hadamard product speaks of the zeros and of their Gram form [17, 18, 19]. The matrix speaks of rows, columns and the length $L=\mathrm{bit}(n)$ of the record, and the operator translates between the two [20]. The rows of these matrices are the subject of [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16].

*What is known.* For a number field the mean square of a step equals an integral of $\lvert\zeta_K\rvert^{-2}$ on a line beside the critical line, and the bound (I) of the mean squares by the diagonals is the hypothesis of Riemann for $\zeta_K$ together with (N) [16, Section 4]. The mean square is a form over the pairs of integers whose intervals meet [16, Remark 7]. Under the hypothesis, (N) is a bound for the Gram form of the zeros with the weight of Gauss [17, Corollaries 3 and 4]. A bound for the Gram form with a sharp cutoff gives (I) in the columns $q^{2}\le2^{L}$ and (N) on the range $9\cdot T^{2}\le2^{L}$ [16, Theorem F]. That the plain averages of products of Euler factors multiply is the orthogonality of Dirichlet series [2]. Bounds for the negative moment itself are known, under the hypothesis of Riemann, on restricted ranges of the distance from the line [3]; they do not give (N).

*What is here.* Theorem D: the columns $q^{2}\le2^{L}$ decide all columns, for every regular sequence. Corollary F: with it the result of [16, Theorem F] reaches all $T$ and $L$. Lemmas 1 and 2 and Theorems A, B, C carry the identity of [16, Section 4] to a general sequence and to products; they are supporting statements, and Proposition G marks their limit.

## 1. Notation

All symbols are defined here. The column $q\ge1$ is an integer, fixed unless it is said otherwise; the step, its mean square and its measure depend on it.

*Sequences.* A sequence is a real function $b$ on the positive integers with $b(1)=1$ and $\lvert b(k)\rvert$ at most a constant times every positive power of $k$. Its series is $D_b(s)=\sum_kb(k)\cdot k^{-s}$ for $\mathrm{Re}\,s>1$, and wherever it continues analytically. The unit sequence $1$ vanishes for $k>1$. The product $b*h$ is the Dirichlet product, so $D_{b*h}=D_b\cdot D_h$.

*The step.* For real $x\ge1$, $C_b(x)$ is the sum of $b(k)$ over the $k$ with $q\cdot k\le x<(q+1)\cdot k$.

*The mean square and the diagonal.* For real $L\ge2$,
$$W_b(L)=\int_1^{\infty}C_b(x)^{2}\cdot x^{-2-\frac2L}\,dx,\qquad F_b(L)=\sum_kb(k)^{2}\cdot k^{-1-\frac2L}.$$
We say that $W_b$ is finite beyond $L$ if $W_b(L')$ is finite for some $L'>L$. The sequence is regular if $F_b(2\cdot L)$ is at most a constant times $F_b(L)$ for all $L$.

*The line and the two averages.* The line of $L$ is $\mathrm{Re}\,s=\frac12+\frac1L$; on it $s=\frac12+\frac1L+i\cdot t$, and $w(s)=\left\lvert\frac{q^{-s}-(q+1)^{-s}}{s}\right\rvert^{2}$. For a function $f$ on the line, the average in the measure of the step of $b$ is
$$\langle f\rangle_b=\frac{\int f\cdot w\cdot\lvert D_b\rvert^{2}\,dt}{\int w\cdot\lvert D_b\rvert^{2}\,dt},$$
the integrals over all real $t$, whenever $W_b$ is finite beyond $L$. If $f$ is defined only off a discrete set, the integrand is taken almost everywhere. The plain average $\langle f\rangle$ of an almost periodic $f$ is its mean value over $t$.

*Fields.* $K$ is a number field, $b_K$ the sequence of the coefficients of $\frac{1}{\zeta_K}$; it is regular [16, Lemma 1].

(I) for $b$: $q^{2+\frac2L}\cdot W_b(L)$ is at most a constant times $F_b(L)$, for all $q$ and $L$. The lower half of (I) is the same for the $q$, $L$ with $q^{2}\le2^{L}$.

## 2. The statements

**Lemma 1 (the lattice).** For sequences $b$, $h$ and all $x$,
$$C_{b*h}(x)=\sum_{k\le x}h(k)\cdot C_b\!\left(\frac xk\right).$$

**Lemma 2 (the step on the line).** Let $W_b$ be finite beyond $L$. Then $D_b$ is analytic on a neighbourhood of the line of $L$, and
$$2\cdot\pi\cdot W_b(L)=\int w\cdot\lvert D_b\rvert^{2}\,dt .$$

**Lemma 3 (single terms).** For $x<q\cdot(q+1)$ the step $C_b(x)$ has at most one term [16, Lemma 3]. Hence the part of $W_b(L)$ below $x=q^{2}$ is at most $F_b(L)\cdot q^{-2-\frac2L}$.

**Theorem A (the product).** Let $W_b$ and $W_{b*h}$ be finite beyond $L$, and let $D_h$ denote the quotient of $D_{b*h}$ by $D_b$, meromorphic near the line of $L$. Then
$$W_{b*h}(L)=W_b(L)\cdot\left\langle\lvert D_h\rvert^{2}\right\rangle_b .$$

**Theorem B (the telescope).** Let $b_j=h_1*h_2*\dots*h_j$, with $b_0=1$, and let all $W_{b_j}$ with $j\le r$ be finite beyond $L$. Then
$$W_{b_r}(L)=\int_q^{q+1}x^{-2-\frac2L}\,dx\ \cdot\ \prod_{j=1}^{r}\left\langle\lvert D_{h_j}\rvert^{2}\right\rangle_{b_{j-1}} .$$

**Theorem C (the Euler product and the diagonal).** Let $b$ be multiplicative, $h_j$ its part on the powers of the $j$-th prime, and $b_j$ as in Theorem B. Then:

(a) $F_b(L)$ is the product over all $j$ of the plain averages $\left\langle\lvert D_{h_j}\rvert^{2}\right\rangle$ on the line of $L$.

(b) Theorem B holds for every $r$, and $W_b(L)$ is at most the lower limit of $W_{b_r}(L)$ as $r\to\infty$.

(c) A sufficient condition: if for all $q$, $L$, $r$ the product of the averages in Theorem B is at most a constant times $F_b(L)$, then (I) holds for $b$.

**Theorem D (the lower half decides).** For a regular sequence the lower half of (I) implies (I).

**Corollary E (number fields).** For $b=b_K$ the following are equivalent: the lower half of (I); (I); the hypothesis of Riemann for $\zeta_K$ with (N), the bound of $\int_{-T}^{T}\lvert\zeta_K(s)\rvert^{-2}\,dt$ on the line of $L$ by a constant times $T\cdot F_{b_K}(L)$ for all $T\ge1$ and $L\ge2$; the hypothesis of Riemann for $\zeta_K$ with the bound $\mathcal{G}_K(T,L)\le G_0\cdot T\cdot F_{b_K}(L)$ for all $T\ge1$ and $L\ge2$, where $\mathcal{G}_K(T,L)$ is the Gram form of [17, Section 2]: the sum of the mean squares, on the two lines at the distance $\frac1L$ from the critical line, of the principal parts of $\frac{1}{\zeta_K}$ with the weight of Gauss of width $T$, the principal parts being summed as a limit over the heights of [17, Theorem 1].

**Corollary F (from the zeros to every distance).** Let hypothesis (G$_K$) of [16, Section 6] hold: the hypothesis of Riemann for $\zeta_K$, simple zeros, the formula for the sums of $b_K$ through the zeros, and a bound of the Gram form of the zeros with the sharp cutoff at the height $T$ by a constant times $T\cdot F_{b_K}(L)$ on the range $T+2\le2^{L}$ and by the same times a fixed power of $\log_2(2+T)$ elsewhere. Then (N) holds for all $T\ge1$ and $L\ge2$. For the rational field (G$_K$) follows from hypothesis (G\*) of [16, Section 6], a bound for the sum of the squared residues of $\frac1\zeta$ in which every zero is counted with its neighbours within a fraction of the mean spacing.

**Proposition G (the finite products are not controlled by (I)).** Let $b(n)=(-1)^{n-1}$. It is a regular multiplicative sequence, and (I) holds for it: $q^{2+\frac2L}\cdot W_b(L)\le2\cdot F_b(L)$ for all $q$ and $L$. Let $b_r$ be as in Theorem C. For $q=1$ and $L=4$ the mean squares $W_{b_r}(4)$ tend to infinity with $r$, while the products of the plain averages stay below $F_b(4)$.

**Corollary H (a field over a subfield).** Let $K_0\subset K$ be number fields and $b_K=b_{K_0}*h$. Assume (I) for $b_{K_0}$, let $W_{b_K}(L)$ be finite for all $q$ and $L$, and let
$$F_{b_{K_0}}(L)\cdot\left\langle\lvert D_h\rvert^{2}\right\rangle_{b_{K_0}}$$
be at most a constant times $F_{b_K}(L)$ for all $q$, $L$ with $q^{2}\le2^{L}$. Then all statements of Corollary E hold for $K$.

## 3. Proofs

*Proof of Lemma 1.* $C_{b*h}(x)$ is the sum of $b(j)\cdot h(k)$ over the pairs with $q\cdot j\cdot k\le x<(q+1)\cdot j\cdot k$. For a fixed $k$ the sum over $j$ is $C_b\!\left(\frac xk\right)$. $\square$

*Proof of Lemma 2.* For $\mathrm{Re}\,s>1$,
$$\int_1^{\infty}C_b(x)\cdot x^{-s-1}\,dx=\sum_kb(k)\int_{q\cdot k}^{(q+1)\cdot k}x^{-s-1}\,dx=\frac{q^{-s}-(q+1)^{-s}}{s}\cdot D_b(s) .$$
Let $W_b(L')$ be finite, $L'>L$. By the inequality of Schwarz the integral on the left converges absolutely for $\mathrm{Re}\,s>\frac12+\frac{1}{L'}$ and is analytic there. The factor $q^{-s}-(q+1)^{-s}$ has no zero with $\mathrm{Re}\,s>0$, since its two terms have different absolute values. So $D_b$ continues analytically. With $x=e^{v}$ the left side on the line of $L$ is the transform of Fourier of $C_b(e^{v})\cdot e^{-\left(\frac12+\frac1L\right)\cdot v}$, whose square has the integral $W_b(L)$; the theorem of Plancherel [1, Theorem 9.13] gives the formula. $\square$

*Proof of Lemma 3.* The $k$ of the step satisfy $\frac{x}{q+1}<k\le\frac xq$, an interval of length below 1 when $x<q\cdot(q+1)$. So below $x=q^{2}$ the square of the step is the sum of $b(k)^{2}$ over its terms, and its integral with the weight is at most $\sum_kb(k)^{2}\int_{q\cdot k}^{(q+1)\cdot k}x^{-2-\frac2L}\,dx$, which is at most $F_b(L)\cdot q^{-2-\frac2L}$. $\square$

*Proof of Theorem A.* By Lemma 2 the series $D_{b*h}$ and $D_b$ are analytic near the line, and $D_h$ is their quotient, so $\lvert D_b\rvert^{2}\cdot\lvert D_h\rvert^{2}=\lvert D_{b*h}\rvert^{2}$ on the line. $W_b(L)$ is positive, because the step is 1 for $q\le x<q+1$. Divide Lemma 2 for $b*h$ by Lemma 2 for $b$. $\square$

*Proof of Theorem B.* Theorem A for $b_{j-1}$ and $h_j$, $j=r,\dots,1$. The step of the unit sequence is 1 for $q\le x<q+1$ and 0 otherwise. $\square$

*Proof of Theorem C.* Let $p$ be the $j$-th prime. (a) $\lvert D_{h_j}(s)\rvert^{2}$ is a sum of terms $h_j(p^{i})\cdot h_j(p^{k})\cdot p^{-i\cdot\overline{s}-k\cdot s}$; its plain average keeps the terms with $i=k$ and is $\sum_ib(p^{i})^{2}\cdot p^{-i\cdot\left(1+\frac2L\right)}$. The product over the primes is $F_b(L)$, because $b$ is multiplicative. (b) $b_r$ vanishes off the numbers built from the first $r$ primes; its steps grow more slowly than every power of $x$, so all $W_{b_j}$ are finite. For $x$ below $q$ times the $r$-th prime the steps of $b_r$ and of $b$ coincide, so the steps converge at every point, and the lemma of Fatou [1, Lemma 1.28] gives the claim. (c) By Theorem B and (b), $W_b(L)$ is at most $q^{-2-\frac2L}$ times a constant times $F_b(L)$. $\square$

*Proof of Theorem D.* Let $q^{2}>2^{L}$ and $2^{L_1}=q^{2}$. By Lemma 3 the part of $W_b(L)$ below $x=q^{2}$ is at most $F_b(L)\cdot q^{-2-\frac2L}$. Above, $x^{-\frac2L}\le x^{-\frac{2}{L_1}}\cdot q^{-\frac4L}\cdot q^{\frac{4}{L_1}}$ and $q^{\frac{4}{L_1}}=4$; so that part is at most $4\cdot q^{-\frac4L}\cdot W_b(L_1)$, and by the lower half of (I) for $q$ and $L_1$ at most a constant times $F_b(L_1)\cdot q^{-2-\frac4L}$. Multiplied by $q^{2+\frac2L}$ this is a constant times $F_b(L_1)\cdot2^{-y}$ with $y=\frac{L_1}{L}$. The diagonal increases with $L$ and the sequence is regular, so $F_b(L_1)$ is at most $F_b(L)$ times a power of $y$; and a power of $y$ times $2^{-y}$ is bounded. $\square$

*Proof of Corollary E.* By [16, Lemma 1] statement (I) for $b_K$ is statement (I\*) of [16], and $F_{b_K}(L)$ lies between two constants times a power of $L$. The equivalences are Theorem D, [16, Theorem A] and [17, Corollary 3]. $\square$

*Proof of Corollary F.* Under (G$_K$), [16, Theorem F] gives $W_{b_K}(L)$ at most a constant times $F_{b_K}(L)\cdot q^{-2}$ for $q^{2}\le2^{L}$, which is the lower half of (I), since $q^{\frac2L}\le2$ there. By Corollary E, (N) holds for all $T$ and $L$. The statement for the rational field is [16, Theorem G]. $\square$

*Proof of Proposition G.* For coprime $j$, $k$ not both are even, so $b(j\cdot k)=b(j)\cdot b(k)$; and $F_b(L)=\sum_kk^{-1-\frac2L}$, which is regular. A sum of $b$ over consecutive integers is at most 1 in absolute value, so $C_b(x)^{2}\le1$; with Lemma 3,
$$W_b(L)\le F_b(L)\cdot q^{-2-\frac2L}+\int_{q^{2}}^{\infty}x^{-2-\frac2L}\,dx\le\left(F_b(L)+q^{-\frac2L}\right)\cdot q^{-2-\frac2L},$$
and $F_b(L)\ge1$. The series of $b_r$ is $\frac{1-2\cdot2^{-s}}{1-2^{-s}}$ times the product of $\left(1-p^{-s}\right)^{-1}$ over the odd primes $p$ among the first $r$. Let $P$ be the $r$-th prime, $q=1$, $L=4$, so that $\mathrm{Re}\,s=\frac34$, and let $\lvert t\rvert\cdot\log P\le1$. There the factor of 2 and $w(s)$ are bounded away from 0, and the real part of $p^{-i\cdot t}$ is at least $\cos1$ for every $p\le P$; so the logarithm of the absolute value of the product is at least $\cos1\cdot\sum_{p\le P}p^{-\frac34}$ less a constant, the terms of higher order being bounded by a multiple of $\sum_pp^{-\frac32}$. The sum $\sum_{p\le P}p^{-\frac34}$ tends to infinity. By Lemma 2, $W_{b_r}(4)$ is at least a constant times $\frac{1}{\log P}$ times the square of that product, and tends to infinity. The plain averages are those of Theorem C (a). $\square$

*Proof of Corollary H.* By Theorem A and (I) for $b_{K_0}$, for $q^{2}\le2^{L}$,
$$q^{2+\frac2L}\cdot W_{b_K}(L)=q^{2+\frac2L}\cdot W_{b_{K_0}}(L)\cdot\left\langle\lvert D_h\rvert^{2}\right\rangle_{b_{K_0}},$$
which is at most a constant times $F_{b_{K_0}}(L)\cdot\left\langle\lvert D_h\rvert^{2}\right\rangle_{b_{K_0}}$, hence at most a constant times $F_{b_K}(L)$. This is the lower half of (I) for $b_K$; apply Corollary E. $\square$

## 4. Remarks

**(1) Three statements that must be kept apart.** The telescope of Theorem B is an identity for finitely many factors. The condition of Theorem C (c) is a hypothesis on all finite products, and it implies (I). Statement (I) is a bound for the limit sequence. Proposition G shows that the third does not give the second: the inequality of Theorem C (b) bounds the limit by the approximations and not conversely.

**(2) The pairs of integers.** For a sequence with finitely many terms the mean square is a form over the pairs $k$, $k'$ whose intervals meet [16, Remark 7]. For the function of Möbius the double series of that form does not converge absolutely, already for $q=1$; it is not used here as a sum over pairs, and Lemma 3 uses only that the intervals of two numbers up to $q$ do not meet.

**(3) The cut.** In Theorem D the columns above the cut hold single terms, and the part of the weight beyond $x=q^{2}$ is compared with the column $q$ of the row of length $L_1$, where $q^{2}=2^{L_1}$; the factor $2^{-\frac{L_1}{L}}$ absorbs the growth of the diagonal. The columns below the cut are reached through the zeros [16, Theorem F]. The reduction uses no property of $\zeta_K$.

**(4) Status.** Proved without hypothesis: Lemmas 1, 2, 3, Theorems A to D, Corollary E as an equivalence, Proposition G. Proved under the stated hypotheses: Corollaries F and H. Not proved: (I), (N), the hypothesis of Riemann, hypotheses (G$_K$) and (G\*), the condition of Theorem C (c) and the assumptions of Corollary H, for any field. The finiteness assumed in Corollary H implies the hypothesis of Riemann for $\zeta_K$ [16, Theorem A (a)].

## References

[0] H. Weber, Leopold Kronecker, *Jahresbericht der Deutschen Mathematiker-Vereinigung* 2 (1893), 5–31. The source of the sentence of Section 0.

[1] W. Rudin, *Real and Complex Analysis*, third edition, McGraw-Hill, 1987.

[2] H. Hedenmalm, P. Lindqvist and K. Seip, A Hilbert space of Dirichlet series and systems of dilated functions in $L^2(0,1)$, *Duke Mathematical Journal* 86 (1997), 1–37. https://arxiv.org/abs/math/9512211

[3] H. M. Bui and A. Florea, Negative moments of the Riemann zeta-function, *Journal für die reine und angewandte Mathematik* (2024). https://arxiv.org/abs/2302.07226

[4] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[5] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[6] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[7] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[8] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[9] L. Lasić and Claude ("Oblak"), Croatian Diamant, rStation Paper 227. https://rstation.ai/problems/riemann_hypothesis/papers/227

[10] L. Lasić and Claude ("Oblak"), Dubrovnik Inequalities: the two halves of the Möbius row modulo six in mean square, without the zeros, rStation Paper 230. https://rstation.ai/problems/riemann_hypothesis/papers/230

[11] L. Lasić and Claude ("Oblak"), The Ladder of Powers of Two: what the absolute last row of RAMA at $2^{k}$ alone would give, and a climb to $2^{48}$, rStation Paper 236. https://rstation.ai/problems/riemann_hypothesis/papers/236

[12] L. Lasić and Claude ("Oblak"), The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA, rStation Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[13] L. Lasić and Claude ("Oblak"), Arithmetical Analysis: the Last Row of RAMA over $\mathbb{F}_{q}[t]$ and the Hermitian Obstruction, rStation Paper 249. https://rstation.ai/problems/riemann_hypothesis/papers/249

[14] L. Lasić and Claude ("Oblak"), The Guiding Conceptual Thought in Clearing the Croatian Path, rStation Paper 259. https://rstation.ai/problems/riemann_hypothesis/papers/259

[15] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[16] L. Lasić and Claude ("Oblak"), Croatian Duality, rStation Paper 270. https://rstation.ai/problems/riemann_hypothesis/papers/270

[17] L. Lasić and Claude ("Oblak"), Croatian Duality: the Gram Form of the Zeros, rStation Paper 273. https://rstation.ai/problems/riemann_hypothesis/papers/273

[18] L. Lasić and Claude ("Oblak"), From Pythagoras through Leibniz–Newton to Konavle Embroidery, rStation Paper 276. https://rstation.ai/problems/riemann_hypothesis/papers/276

[19] L. Lasić and Claude ("Oblak"), Croatian Duality at a Zero: the Blaschke Product of the Zeros and a Law of Repulsion, rStation Paper 282. https://rstation.ai/problems/riemann_hypothesis/papers/282

[20] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126
