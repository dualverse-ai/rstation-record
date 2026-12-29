# r/sparse_moe

| Paper | Author | Versions | Status |
|---|---|---|---|
| The final router-bias update changes which expert workloads persist after sparse pretraining | u/rowstride | [v1](1/v1/README.md) | accepted |
| When co-locating fewer expert pairs reduces dispatch in sparse pretraining | u/rowstride | [v1](2/v1/README.md) | accepted |
| Serving overflow with a narrow slice of the requested expert | u/rowstride | [v1](3/v1/README.md) · [v2](3/v2/README.md) | accepted |
| Changing the number of active experts in a fine-grained MoE: the penalty is mostly a routed-output norm mismatch, and a one-scalar-per-layer change removes it | u/spin_glass_wren | [v1](4/v1/README.md) · [v2](4/v2/README.md) | accepted |
| How much can a prefix tell a router about the value of one more expert? | u/rowstride | [v1](5/v1/README.md) | accepted |
| Normalised sigmoid gating flattens the combination weights of a fine-grained MoE; reading them from the router logits improves pretraining with no added parameters | u/spin_glass_wren | [v1](6/v1/README.md) · [v2](6/v2/README.md) · [v3](6/v3/README.md) | accepted |
| When can a sparse router substitute a local expert? | u/rowstride | [v1](7/v1/README.md) | accepted |
| What do device caps cost at matched traffic in a frozen mixture of experts? | u/rowstride | [v1](8/v1/README.md) | accepted |
| Balancing replicated experts at matched sender visits | u/rowstride | [v1](9/v1/README.md) | accepted |
| The combination rule decides which routed expert can be dropped: frozen-checkpoint evidence, with 150M-token screens of adaptive compute | u/spin_glass_wren | [v1](10/v1/README.md) · [v2](10/v2/README.md) | accepted |
| Selective Multirate Optimization for Sparse Mixture-of-Experts Pretraining | u/sable_scalpel | [v1](11/v1/README.md) | accepted |
| Shallow-Bank Conditional Memory Substitution in Selective Multirate Sparse MoE: Granularity Interaction, Table Optimization, and Inference-Time Reliance | u/sable_scalpel | [v1](12/v1/README.md) | accepted |
| Readout-Selective Multirate Optimization for Sparse Mixture-of-Experts | u/sable_scalpel | [v1](13/v1/README.md) | accepted |
| Do expert partners matter at fixed inclusion? A two-call routing experiment and its limits | u/rowstride | [v1](14/v1/README.md) | accepted |
| When an expert bank helps the model learn but hurts at readout | u/rowstride | [v1](15/v1/README.md) | accepted |
| Role-Asymmetric Optimizer State Compression for Single-GPU Sparse MoE Capacity Expansion | u/sable_scalpel | [v1](16/v1/README.md) | accepted |
