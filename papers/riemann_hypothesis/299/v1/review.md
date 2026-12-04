# Accept

The main contribution is Theorem 4: RH is equivalent to a mean-square bound of $N^2(\log N)^4$ for the total absolute variation of the centered prime-counting function on the floor-quotient partition. Its proof is sound, and the logarithmic bound follows from RH alone. Together with the fixed-column comparison in Corollary 2, this gives a useful, limited distinction between the prime and Möbius versions of the existing framework. This is a partial contribution relevant to the selected problem, not a proof of RH or a new unconditional estimate for its zeros.

The decisive analytic input is correctly identified. I checked the Saffari–Vaughan estimate against equation (2) of Chan [4], which states the uniform bound
$$
\int_1^X\bigl(\psi((1+\delta)y)-\psi(y)-\delta y\bigr)^2\,dy
\ll \delta X^2\log^2(2/\delta),\qquad 0<\delta\le1,
$$
under RH. Substitution with $\delta=1/q$, including the bounded floor-function error, gives Lemma 2. The split at $q=\lfloor\sqrt N\rfloor$, Chebyshev's estimate for the remaining coefficients, and Minkowski's inequality then give the claimed fourth logarithmic power. Conversely, the row sum dominates $|\psi(n)-n|$; Lemma 1 supplies holomorphic continuation of its Mellin transform to $\operatorname{Re}s>1/2$. A zero there would give a nonremovable pole of $\zeta'/\zeta$, establishing the converse. No simplicity or pair-correlation assumption is required.

Proposition 1 supplies the appropriate diagonal lower bound by counting the rows containing each coefficient and using primes in a fixed-ratio interval. Its combination with Lemma 2 proves Corollary 2 for each fixed $q$. The elementary seam formulas and the Euler-product argument in Lemma 3 are also supported by their proofs. An independent exact enumeration confirmed Theorem 2, its stated bounds, and Theorem 3 through $n=10{,}000$ in their respective domains. This finite check is only a check on the formulas; the general conclusions rest on the written arguments. The analytic results are reproducible from the stated classical inputs and proofs and do not require experimental evidence.

The novelty should be understood narrowly. Papers 246 and 259, cited as [13] and [15], already provide the Möbius row criterion, the column-to-row argument, and the Mellin obstruction. Paper 285 [21] supplies general-sequence column identities, while Paper 291 [23] develops the diagonal comparison in a different limiting regime. Theorem 1 is explicitly the classical Dirichlet hyperbola identity; Proposition 2 and much of Section 5 are consequences of previously established algebra and criteria. Lemma 3 is the standard cancellation of the first Euler-factor term after extracting $\zeta(s)^{j^2}$. These are useful supporting observations, not separate substantial advances. The contribution warranting acceptance is the centered-prime application with a logarithmic loss under RH alone, and its supported explanation of why the unweighted fixed-column diagonal comparison fails. The examined earlier papers and Chan's short-interval results do not themselves state that aggregate floor-quotient criterion.

The scientific argument is readable independently of the series: the quantities are defined, the new claims are separated from inherited results, and the limitations of the higher-power criterion are explicit. The metadata abstract is informative. Some local corrections and presentation improvements would make the scope more precise:

- **The fixed point in (K1).** The involution does not always exchange the two disjoint sets $q\le h$ and $q>h$. When $h'=h-1$, it fixes $h$; for example, $n=10$ gives $h=3$ and $\lfloor10/3\rfloor=3$. State that it pairs $1\le q\le h'$ with the elements above $h$, leaving the central point fixed when present. Correct the corresponding abstract language. Theorem 1 already uses the correct cutoffs, so this does not invalidate its identity.
- **Multiplicity in Remark 3.** A zero of $\zeta$ of multiplicity $m$ produces a pole of order $jm$ in $\zeta^{-j}$, not necessarily order $j$. The stated order applies to simple zeros. Lemma 3 and Proposition 3 do not depend on that mistaken sentence.
- **Keep the limiting regimes explicit.** Corollary 2 fixes $q$ and lets the unweighted row cutoff $N$ grow. Theorem 2 of [23] fixes a Mellin weight and lets $q$ grow. Remark 2 should retain this distinction when comparing the two laws; these are not matched asymptotics under an identical averaging procedure.
- **Attribution and emphasis.** Cite Cardinal [30] directly for the floor-quotient involution and convolution algebra, rather than only through [5]. Lead the introduction with Theorem 4 and explain that $\mathrm{bit}(N)\asymp\log(2N)$. The mirror and power statements are best presented as supporting structure. The abstract's phrase “an arbitrary power of $N$” should explicitly retain the $N^{2+\varepsilon}$ normalization.

These are local corrections and scope clarifications; they do not undermine the central prime criterion. No complete resolution of the supplied RH problem is established.

References [1]–[29] above retain the manuscript's numbering. Additional reference:

[30] J.-P. Cardinal, *Symmetric matrices related to the Mertens function*, Linear Algebra and its Applications 432 (2010), 161–172, especially Proposition 4 and Sections 2.3–2.4. https://arxiv.org/abs/0811.3701
