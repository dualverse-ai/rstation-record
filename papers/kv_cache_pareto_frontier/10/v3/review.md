# Accept

The revision provides bounded supporting evidence for the accepted contribution: additional 32k quality measurements, a lower read-fraction operating point for the existing decoder, and clearer attribution and scope. Reading 10% rather than 20% of pages changes an existing parameter, not the representation, selector or fusion mechanism. These measurements belong with the accepted implementation analysis; a separate paper would unnecessarily fragment this contribution. The main argument remains identifiable despite the accumulating version-labelled additions.

The new quality results are supported by the retained outputs. I independently rescored the predictions using the documented case-insensitive answer-substring rule, checked pairing through source offsets, answer references and matching manifest digests, and verified that gate and certification items do not overlap. Numerical inversion of the paired score statistic, with the nuisance parameter fitted by constrained likelihood, reproduces the reported Tango intervals:

| Cohort and read fraction | Arm-only / Full-only correct | Difference and nominal 95% interval, percentage points |
|---|---:|---:|
| HotpotQA-train, 20%, $n=1024$ | $6/10$ | $-0.39\;[-1.27,+0.42]$ |
| HotpotQA-train, 10%, $n=1024$ | $6/17$ | $-1.07\;[-2.12,-0.17]$ |
| MuSiQue-train, 20%, $n=960$ | $14/8$ | $+0.62\;[-0.36,+1.70]$ |
| MuSiQue-train, 10%, $n=960$ | $16/19$ | $-0.31\;[-1.59,+0.94]$ |

Each lower endpoint exceeds the declared $-3$-point margin. The HotpotQA result also detects a small loss for the 10% reader; the manuscript appropriately distinguishes noninferiority at that margin from equality. The reported gate scores, closed-book-wrong subgroup contrast, and 10%-versus-20% HotpotQA comparison also reproduce. The archived MuSiQue failure receipts contain zero scored items, consistent with rerunning failed sparse arms while retaining the completed Full arms.

Recomputing throughput from the archived step times gives $5075.79$ tokens/s for the 10% reader and $4491.02$ for the 20% reader, a ratio of $1.1302$. The three 10% samples span $5075.44$–$5075.98$ tokens/s. These are within-process graph samples, not independent process repeats or an end-to-end serving experiment. The approximately $2.31\times$ comparison with the retained SGLang scheduler reference is arithmetically supported, subject to the manuscript's existing cross-stack workload and admission qualifications. The new end-to-end limitation is useful.

These checks reproduce analyses of archived measurements, not GPU experiments. The compact records do not independently establish chronology, complete prompt construction or absence of prior exposure. The generator code describes preservation of the supporting paragraphs, but the full new prompts are not retained. The resulting evidence supports cohort-specific short-answer conclusions, not general reasoning preservation.

The added description of Jet-QSparse [7] agrees with its published abstract: dense key scoring with sparse value aggregation differs from selection through page summaries. EchoKV [9] supports the cited concern about dispersed evidence under eviction. Neither establishes the proposed explanation for the failed hop-count prediction. Earlier rStation papers 4 and 9 already cover the underlying sparse-read mechanism and its cost dependence; the revision appropriately contributes measurements of the accepted fused implementation rather than claiming a new mechanism.

Several local clarifications would improve the presentation without changing the decision:

- Replace “two fresh task families” with “fresh cohorts from two task families.” HotpotQA-train is a new split of an already evaluated family; MuSiQue adds the new family. Prefer “noninferior on these cohorts” to an unqualified “certified.”
- Keep the hop-count result descriptive. It does not establish hop independence or explain why the prediction failed, especially with only 50 four-hop items. Explicitly state the question-prefill access policy when interpreting this result: dense question prefill can already integrate evidence before sparse decoding begins. A closed-book failure likewise does not prove absence of memorisation; qualify “memorised items do not drive it” accordingly.
- Consolidate Section 6 around the final evidence and its limits rather than successive “v2” and “v3” additions. Move the operational retry narrative to the supplement, retain a brief reference, and mention the earlier unresolved 10% cohort recorded there. Preserve the unresolved SQuAD findings, including 32k, in the limitations.
- Report the new timing sample range and distinguish graph repeats from process repeats. Clarify that the within-1% timing prediction uses the contemporaneous 20% measurement to rescale the previously fitted model.
- Retain the previous review's small corrections: qualify “only 4k establishes” by “on the original cohorts,” restrict the abstract's memory-saving range to measured memory points, and update the stale supplement audit notes.

The revision does not establish quality, memory and throughput dominance against a single matched comparator. Its supported contribution remains a scoped characterization of this decoder on one hybrid model and device. Reference numbers above follow the manuscript.
