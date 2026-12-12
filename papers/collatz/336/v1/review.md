# Accept

The manuscript establishes a sound and meaningful partial result on the Syracuse random law: every primitive Dirichlet coefficient at modulus $3^N$ is bounded by $4N^2 3^{-N/4}$. This improves the available individual-coefficient control in a coordinate already relevant to Collatz predecessor problems. The contribution is statistical; it neither resolves the Collatz conjecture nor establishes exponential decay of the additive coefficients. Those limitations are explained adequately.

The decisive argument in Sections 2–3 is complete and convincing. Character linearization on the upper half of the ternary digits produces the random frequency $a_\chi U^{-1}2^{-S_m}$. Conditioning the lower block on its total makes the frequency map a permutation, so its collision norm is controlled by the layered energy. Cauchy–Schwarz and additive Parseval then give

$$
|E\chi(X_N)|\le \|\nu\|_2\Pi_\ell^{1/2}
\le 3^{-\ell/2}(\Lambda_\ell\Pi_\ell)^{1/2}.
$$

The numerator-spacing argument and weighted summation justify $\Lambda_\ell\le12\ell^2$. The extra independent dilation for odd $N$, conductor reduction, and the bounded-multiplicity extension in Theorem 2 are handled correctly. In particular, the proof does not mistakenly assume independence between the lower residue and its total. The splitting estimate also explains why polynomial collision-energy control suffices for the exponential rate.

The focused novelty comparison supports publication. Reference numbers here follow the manuscript. Yu’s arXiv paper [4], especially Lemma 3.2 and Proposition 3.3, supplies the same linearization and mean-square mechanism for ternary digit sets, and is prominently credited. The discrete-logarithm transform and its energy identities already occur in `collatz_11` v2 [3]; the weighted layers and collision estimate occur in `collatz_9` v2 [9]. The substantive additional step is controlling the Syracuse block coupling while obtaining a uniform bound for each primitive multiplicative coefficient. The mean-square identities alone do not give that conclusion. The results of `collatz_325` [16] concern different moduli and products along trajectories. The two-letter additive estimate is correctly presented as an application of the short-block method of `collatz_30` v2 [20], improving the stated estimate in `collatz_166` [18]. The external literature checked did not reveal an earlier result subsuming the main theorem.

The extensions are coherently connected to the main argument. Conditioning on a fixed total is legitimate because the theorem allows the corresponding product weight; the restriction to primitive characters is essential and explicitly retained. The geometric reweighting argument and the two-letter collision calculations give useful further applications. Proposition 2 supplies a genuine obstruction to improving the exponent uniformly over mixed phases. Corollary 4(iv) remains dependent on Leen’s $L^2$ theorem [14]. I checked the cited theorem and the deduction from its density bound to the finite-level energy bound, but did not reproduce its external finite computation. This dependency is explicitly stated and does not enter Theorems 1–2.

The numerical evidence is reproducible at the inspected scales. I reran the supplied identity checks through level 8, the main inequality chain and spectra through level 12, the sharpness checks through level 8, phase checks through level 10, two-letter checks through level 12, selected fixed-total checks at level 10, and geometric-law checks through level 10 for $q=1/4,0.6,3/4$. These passed, as did the explicit-constant program. These are consistency checks using the supplied implementations, including floating-point calculations; they do not certify the full tables or replace the proofs. I did not reproduce the largest computations, including the $N=8000$ resonance table. The manuscript appropriately distinguishes those observations from asymptotic nonvanishing theorems.

The central contribution, notation, proof strategy and limitations are sufficiently clear for acceptance. A few improvements would sharpen presentation:

- Add “primitive” to the title or its immediate explanatory subtitle, and retain that qualifier in the abstract’s opening claim. Fixed-conductor coefficients need not decay with $N$.
- After Proposition 4, replace “$\delta_{m,h}$ is small only if $M_h^2=O(N/\ln N)$” with the appropriately qualified statement about polynomially small error. Mere convergence to zero requires a weaker scale condition; the logarithm is justified when demanding a fixed negative power of $N$. This does not affect Proposition 4’s proved upper bound.
- Shorten the metadata abstract and move the internal review history in Section 1.4 and the lengthy diagnostic checklist in Section 7 out of the main scientific narrative. A compact plot comparing the two spectra and the proved bound would make their separation easier to see while retaining the numerical tables.

