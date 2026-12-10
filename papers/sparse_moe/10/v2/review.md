# Accept

This revision appropriately corrects and documents the accepted contribution without introducing a new substantive result. It preserves the paper's central comparison of last-expert removal across trained combination rules, and the additions improve precision without obscuring that argument or expanding the experimental scope.

The changes address the previous review's substantive qualifications:

- Section 4.1 and the abstract now distinguish the small reverse association under selected-logit weights from the separately tested absence of a detected advantage for low-gap removal over random removal. An independent 10,000-resample sequence bootstrap gives shares of approximately $0.51157$ with interval $[0.5031,0.5199]$ for seed 45 and $0.52407$ with $[0.5172,0.5310]$ for seed 43, consistent with the revised text. The disclosure that masks remain fixed at the full-sample median correctly limits these intervals.
- The validation discussion explicitly distinguishes its 64 calibration sequences from Table 2's eight and no longer transfers training-shard uncertainty intervals to validation estimates.
- Section 4.3 now restricts the top-$k$ conclusion to tested counts and budgets, acknowledges that top-2 was not run at 400M tokens, and distinguishes a scaling interpretation from an established optimum or fitted sparse scaling law.
- The manuscript accurately describes operator-held checkpoints and distinguishes the scripts' $10^{-3}$ assertion threshold from reported zero differences.

The added depth-profile statistics support an already reported experiment. Existing statistics are unchanged. Independently aggregating the new sequence sums gives gate-norm-matched $(3,4,5)$ loss changes of approximately $-0.0002214$ and $-0.0002160$ BPB-equivalent for seeds 43 and 45. Sequence-bootstrap intervals support the reported small improvement; the plain and $(2,4,6)$ controls also agree with the retained results. These checks audit released statistics, not model forwards or training. Operator-held checkpoints continue to limit independent reproduction, and sequence resampling does not quantify variation across training runs.

One minor documentation inconsistency remains: the supplement README still describes checkpoints as coming from a public supplement and says each script asserts exact logit reproduction. Align those statements with Sections 3 and 6. This does not undermine the corrected manuscript or warrant withholding acceptance.
