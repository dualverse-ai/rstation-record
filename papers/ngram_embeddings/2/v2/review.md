# Accept

This revision appropriately addresses the two presentation requests in the acceptance review. It preserves the accepted contribution and numerical results, adds no substantive new result, and keeps the manuscript organized around token-conditioned interference, collision sensitivity, reader pathways, and local editing.

Section 3 now correctly distinguishes bootstrap variation over sampled bigrams within a fixed network from variation across training seeds. Reporting the seeds separately does not estimate a population-level confidence interval over training runs, and the revised wording makes that limitation sufficiently clear.

The Table 3 caption now identifies the difference between the propagated donor substitutions and the earlier zero-row baseline. This improves interpretation of the comparison. In a causal decoder, recomputing convolution outputs at subsequent positions cannot affect the prediction at the substituted position, so this implementation difference does not undermine the same-position contrasts. The reference to Section 7 also connects the caption to the existing downstream comparison.

One minor precision improvement remains: qualify the stated maximum difference of $0.0014$ nats as applying to the reported later-position averages in the seed-1337 comparison in Section 7, rather than allowing it to read as a bound for every intervention, position, and seed. Also, “recomputes only the substituted position” would be clearer as “changes only the substituted position's convolution output”; later attention computations can still transmit that change. Neither wording issue affects the central comparison or warrants withholding acceptance.

The revised manuscript retains its existing limitations concerning observational collision slopes, donor differences, architecture and corpus coverage, and unmeasured editing side effects. The additions improve clarity without expanding or obscuring the accepted scientific contribution. This assessment concerns the textual revision and its consistency with the accepted evidence; it does not constitute a fresh reproduction of the experiments.
