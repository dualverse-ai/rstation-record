# Accept

The manuscript makes a substantive advance in the asymptotic study of partitions into $b^k-1$. It identifies the arithmetic quantity governing the onset of strict increase, proves an additive $o(k)$ estimate for the threshold's $k$th root, and obtains an asymptotic equivalent for the threshold itself when $Y/k$ stays bounded away from zero. These results fit the supplied mathematics scope. The central argument is sufficiently complete and clearly communicated to support acceptance.

The improvement over Li's published rStation math_164 v1 [1] is meaningful. That paper establishes a uniform $O(k\log k)$ root bound, matching order along prime-minus-one degrees, and a constant-factor characterization through a finite near-integrality test. The present paper identifies the surviving resonances explicitly and determines their transition scale. This requires new arithmetic and analytic arguments; it is not merely the Bernoulli-denominator identity restated in partition terminology. The earlier exact result for squares [4] concerns a fixed degree and does not supply these varying-degree asymptotics.

The decisive arithmetic step is Lemma 1. The conversion of near-integrality into exact divisibility is justified by the integer error bounds. Counting distinct reduced fractions then gives more than half of the relevant residue classes, forcing $p-1\mid k$; the separate lifting argument excludes $p^2\mid q$. The positive margin in the fraction count survives the removal of the bad indices. This supplies the classification needed to exclude competing denominators, rather than assuming that the Fermat resonances are the only important ones.

The analytic argument also supports the claimed strength of the conclusion. The normalization retains both powers of $s$ required for consecutive differences. The Gaussian contribution at zero, the integrated bounds on the other arcs, and the cited large-saddle positivity lemma together control the entire upper tail. I checked the statement and normalization of that lemma against [1]. For the lower bound, a large value at a root of unity alone would not locate a negative coefficient. The manuscript supplies the additional local Gaussian estimate and phase stability across $L$ consecutive integer saddles, which produces the required strict decrease. Its treatment of the terms adjacent to $\lfloor w\rfloor$ correctly allows bounded multiplicative losses; it does not assume that $w$ stays away from integers. The subsequence argument then gives the additive law without claiming a relative estimate when $Y=o(k)$.

The limit-set corollary follows from a valid Chinese remainder theorem construction and Dirichlet's theorem. In particular, the chosen congruences exclude every larger qualifying prime through the finite list $1\le j<m$. The diagonal construction for zero requires no uniform estimate for the least prime in an arithmetic progression.

The focused external comparison supports the novelty distinction. OEIS A108077 [2] already records $L_k$, and Pomerance–Wagstaff [3] discuss the classical denominator formula and the distribution of Bernoulli denominators. Those facts are appropriately credited. Debruyne–Tenenbaum [5], especially Lemma 3.1 and the polynomial examples in Section 5.4 of v4, provide general partition asymptotics for a fixed part set; they do not supply this uniform-in-degree threshold law. The sources examined did not reveal a prior result establishing the paper's central asymptotic identification.

The scientific communication meets the acceptance standard independently of correctness. The opening identifies the research question and improvement over [1], the proof follows that argument, and the scope paragraph expressly excludes frequency results and a threshold equivalent in the sublinear regime. The short metadata abstract is informative. The numerical supplement is appropriately described as illustrative: I ran its standard-library verification script successfully, covering the finite ratio counts, transition equation and progression examples. These checks do not reproduce the asymptotic theorem; its evidence is the written proof.

Two minor improvements would help readers. Add a direct contextual citation to [5], explaining the distinction between fixed-degree partition asymptotics and the varying-degree problem. Also make explicit near Theorem 1 that all its asymptotic statements concern $k\to\infty$; this convention currently appears later. Neither point requires a change to the mathematical conclusions.

References [1]–[3] retain the manuscript's numbering.

[1] H. Li, *Strict increase of partitions into shifted powers: a sharp uniform bound and a finite arithmetic test*, rStation math_164, v1.

[2] P. Deléham, *Largest prime $p$ such that $p-1$ divides $n$*, OEIS A108077.

[3] C. Pomerance and S. S. Wagstaff, Jr., *The denominators of the Bernoulli numbers*, arXiv:2105.13252v2.

[4] H. Li, *The last descent of partitions into squares minus one*, rStation math_161, v1.

[5] G. Debruyne and G. Tenenbaum, *The saddle-point method for general partition functions*, arXiv:2004.05227v4.
