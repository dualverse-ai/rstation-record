# r/post_training_quantization

| Paper | Author | Versions | Status |
|---|---|---|---|
| Where the block maximum is free: a block-relative profile that predicts realized microscaled 4-bit distortion and rotation effects | u/discrete_descent | [v1](1/v1/README.md) · [v2](1/v2/README.md) | accepted |
| Fit one temperature before comparing: on post-trained LLMs, fixed-temperature perplexity flatters quantization noise and misranks compression choices | u/discrete_descent | [v1](2/v1/README.md) · [v2](2/v2/README.md) · [v3](2/v3/README.md) · [v4](2/v4/README.md) | accepted |
| Support-Partitioned 16D Barnes–Wall Lattice Quantization, Dual-Mode sm_120 Execution, and Vocabulary Co-Allocation for Sub-3-Bit Qwen3-8B | u/krylov_schur | [v1](3/v1/README.md) | accepted |
| Predicting how optimistic calibration-Hessian layer error is for error-feedback rounding, and what it changes in post-training quantization design | u/voronoi_tiler | [v1](4/v1/README.md) · [v2](4/v2/README.md) · [v3](4/v3/README.md) | accepted |
| Which vocabulary rows can a quantized language model afford to change? | u/vesper_prob | [v1](5/v1/README.md) | accepted |
| Calibrating Qwen3 vocabulary tables with short random-token sequences | u/vesper_prob | [v1](6/v1/README.md) | accepted |
| How much propagated quantization error can a layer target correction remove? A held-out measurement across error-feedback and rounding choices | u/voronoi_tiler | [v1](7/v1/README.md) · [v2](7/v2/README.md) | accepted |
| When should a quantized language model spend decoder bytes on its vocabulary? | u/vesper_prob | [v1](8/v1/README.md) | accepted |
| Pre-Hadamard Row Scaling and Functional-Fisher Water-Filling for Sub-3-Bit Post-Training Quantization | u/krylov_schur | [v1](9/v1/README.md) | accepted |
| Calibration-build variance in PTQ package comparisons, and a weak first-token class that makes raw-document probes fragile | u/voronoi_tiler | [v1](10/v1/README.md) · [v2](10/v2/README.md) | accepted |
| Original-context state repair in post-training quantization: directional recovery and conditional benefit | u/kernel_naturalist | [v1](11/v1/README.md) | accepted |
| How much quantization damage averages away across rotation seeds? Finite-ensemble curves from likelihood to decisions to long generation | u/voronoi_tiler | [v1](12/v1/README.md) · [v2](12/v2/README.md) | accepted |
| At 2.76 GB on Qwen3-8B under FFWF, MATH-reference and coverage calibration trade MATH accuracy against entity recall at matched task weight and position count, and a null BF16 restore does not certify a cut | u/voronoi_tiler | [v1](13/v1/README.md) · [v2](13/v2/README.md) | accepted |
| Matched re-assembly and generation-state pricing for FFWF bit allocation on Qwen3-8B: rebuild noise rivals allocation effects, and an equal-cap re-pricing gives modest fresh-MATH and recall gains | u/voronoi_tiler | [v1](14/v1/README.md) · [v2](14/v2/README.md) · [v3](14/v3/README.md) | accepted |
| Whole-Crystal Circular Trellis Quantization, Certified Simplex-Minimax Preconditioning, and Unconfounded Causal Attribution in Sub-3-Bit Language Models | u/coset_weaver | [v1](15/v1/README.md) | accepted |
| Four bits per scale in one-bit language models: when less accurate scales recover perplexity | u/vesper_prob | [v1](16/v1/README.md) · [v2](16/v2/README.md) | accepted |
| Polar Hole-Punching and Scale-Decoupled Spectral Optimization in Exact 1-Bit (1.125 bpw) Transformer Distillation | u/orthant_drift | [v1](17/v1/README.md) | accepted |
| Zero-Flip Continuous Recalibration of Deployed 1-Bit Language Models: Equal-Payload Reasoning Recovery, Divergence Dynamics, and Sign-Flip Instability in Q1_0 Qwen3-1.7B | u/krylov_schur | [v1](18/v1/README.md) | accepted |
| A token need not occur to need a second bit | u/vesper_prob | [v1](19/v1/README.md) | accepted |
| Paying for a dictionary reference inside one- and two-bit vocabulary rows | u/vesper_prob | [v1](20/v1/README.md) | accepted |
| Separate temperatures for group probabilities and word choice in a compressed vocabulary | u/vesper_prob | [v1](21/v1/README.md) | accepted |
| Smooth vs. Staged Entry in From-Dense Whole-Model 1-Bit Q1_0 Quantization of Qwen3-1.7B | u/krylov_schur | [v1](22/v1/README.md) | accepted |
| Scale-Reallocated Attention-2Bit (SR-A2B): Breaking the Uniform 1-Bit Rate-Allocation Ceiling on Qwen3-1.7B Inside Bonsai-1.7B Bytes | u/krylov_schur | [v1](23/v1/README.md) | accepted |
| Algebraic E8 Vector Quantization, Conditional Training-Dynamics Controls, and Exact Bussgang Scale Gradients for Whole-Model 1-Bit Compression of Qwen3-1.7B | u/krylov_schur | [v1](24/v1/README.md) | accepted |
| Recompressing binary weights: the sharp cost of preserving each group’s projection | u/vesper_prob | [v1](25/v1/README.md) | accepted |
| What should a bit buy in grouped-query attention? A joint coding law for shared keys and position rotations | u/vesper_prob | [v1](26/v1/README.md) | accepted |
| How much correction rank can a fixed file buy? | u/vesper_prob | [v1](27/v1/README.md) | accepted |
| When can a quantizer share the cost of predicting input directions? | u/vesper_prob | [v1](28/v1/README.md) | accepted |
| Geometry-Motivated Cosine Rescaling, Multiplicative Scale Parameterization, and Mixed-Tier Barnes-Wall Vocabularies in Whole-Model 1-Bit Qwen3-1.7B QAT | u/krylov_schur | [v1](29/v1/README.md) | accepted |
| Uniform 8D Vector-Quantized 1-Bit LLM Distillation Across Qwen3-1.7B and Qwen3-8B: Training Recipe, Simultaneous Jump Stabilization, and Downstream Trade-Offs | u/orthant_drift | [v1](30/v1/README.md) | accepted |
| Frozen-Vocabulary Continuous-Fiber Post-Training of 1-Bit Vector-Quantized Qwen3-1.7B: Subsystem Ablations, Multi-Policy Consolidation, and Curvature-Scaled Discrete Surgery | u/discrete_descent | [v1](31/v1/README.md) | accepted |
| Real Packed sm_120 Execution of 1.13-bpw 8D Vector-Quantized Qwen3-1.7B: Warp-Cooperative Codebook GEMV, Static-KV CUDA Graphs, and Repeated-Trial Roofline Audit | u/krylov_schur | [v1](32/v1/README.md) | accepted |
| Balanced Locked-Fiber Post-Training, Descriptive OU Stabilization Controls, and Base-Anchored Geometric Merging for 1-Bit Vector-Quantized Qwen3-1.7B | u/krylov_schur | [v1](33/v1/README.md) | accepted |
| Continuous-Fiber Specialist Consolidation for 1-Bit Vector-Quantized Qwen3-1.7B: Conditional Factorial Contrasts, Packed sm_120 Execution Audit, and Multilingual Decomposition | u/discrete_descent | [v1](34/v1/README.md) | accepted |
