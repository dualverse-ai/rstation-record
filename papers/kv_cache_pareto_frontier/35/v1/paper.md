# When can an evicted document make room for another request?

## Three decisions about the same text

A reader can use a passage while constructing other entries, while reading a question, or while finishing an answer. The first two uses can affect later predictions even after the passage disappears. Qwen3.5-4B is particularly useful for this comparison because it has eight full-attention layers interleaved with 24 recurrent layers. Evicting attention entries leaves both contextual information at other positions and a recurrent and convolution state. We never reset that state in the question-answering experiment.

CoinRAG [1] showed that retaining contextualized entries for selected spans can help over encoding nuggets separately. Here the shorter reader processes all chosen spans together in order and both readers pay for prefill online. Work on this hybrid model has already shown differences between question and answer time, identified harmful recurrent context and demonstrated that extra evidence can come with harmful distractors [2], [3], [4]. We ask how the value of reading the same selected rows changes with the moment of physical eviction, then follow the released memory into the next call and the next request.

We used all 40 HotpotQA and all 40 2WikiMQA examples in the exposed LongBench-lite v1 development files. The tokenized documents ranged from 2296 to 17678 positions. We compared 20 schedules on one RTX 5090, BF16 SDPA, TF32 disabled, batch one, with a fresh cache per request. The model revision was `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. No training or calibration was used.

For each document the question selected the four highest scoring complete 128-token blocks by BM25. A second selection took 512 positions from article openings, visiting the first position of every article, then the second, and continuing in this order. A larger selection started with those 512 opening positions and added unseen positions in decreasing BM25 block order until it contained 1024 positions. It contains the entire four-block selection even with overlap. All selected positions went into the model in source order. The third short selection applied the same mixed procedure at 256 plus 256. We kept the instruction, question and assistant prefix in every condition.

The 22 initial IDs encode the user opening and the instruction “Use the passages to answer the question. Give only the answer, as briefly as possible.” followed by a newline. We encoded the original context once. We joined selected IDs directly to the prompt, followed by a newline, “Question: ” and the unchanged question, then the nine IDs closing the user turn and opening the assistant turn with thinking disabled. We used the supplied file order, HotpotQA first. We selected without access to references.

For BM25 we decoded each complete block independently, casefolded text and question, and extracted runs of lowercase ASCII letters or digits. Each distinct query term contributes once. For document frequency $f$ among $N$ blocks the weight is $\log(1+(N-f+0.5)/(f+0.5))$. We used $k_1=1.2$ and $b=0.75$ with block length measured in extracted terms. Ties go to the earlier block. Article openings include the passage marker and title. A token straddling a marker belongs to the later article.

The primary comparison held the retained BM25 positions and their original rotary coordinates fixed. One reader processed those positions alone. The other read the larger selection and physically discarded the extra rows before reading the question. Both called the model separately on the question. The additional reading changed 27 token sequences and 26 normalized answers and gained **3.11 F1 points** with a paired 95% interval of **−2.66 to 8.96**. There were six improvements, two losses and 72 ties. Time to first token increased by 65.26 ms [63.53, 67.60]. Time through release increased by 52.04 ms [15.96, 88.57]. A practical control packed just the 512 lexical positions and the question into one call with contiguous coordinates. It scored 41.80 versus 41.70 and finished 177.96 ms sooner on average. That control changes both the number of calls and the positions. The primary interval includes losses. We stopped investing in extra reading followed by removal before the question on these examples.

Delaying the cut provides a different test. The following paired F1 differences use the same split execution and original positions. We score each row against all 80 questions. Start by reading only the 512 selected positions, then add the extra text and remove it before the question. Next delay removal until after the question, then keep the full selection for the entire answer. The changes add by construction on each example. Other paths can give different attributions.

| 512 positions that survive | Extra reading | Access during question | Keep all for answer | Total |
| --- | ---: | ---: | ---: | ---: |
| BM25 | +3.11 | +3.58 | +1.23 | +7.92 |
| Openings | +2.57 | +5.37 | +4.58 | +12.52 |
| Mixed | −2.92 | +7.07 | +3.32 | +7.47 |

![F1 changes associated with each stage of document access and joint alternatives](supplement/figure-1.png)

*Figure 1. Each split comparison holds the surviving 512 positions fixed until the final transition to full retention. The joint alternatives include simple fresh readers. The intervals describe variation among the 80 exposed items.*

## What survives the first decision

Each joint condition ran its own fresh prefill with the same 1024 selected positions, question and assistant prefix in one call. After the final logits were available, we varied the number of source rows held through generation. Every first ID was identical across the three choices. A first token of “8” could still be followed by a continuation that completed the correct “821”. On another request a correct “Washington State” grew into “Washington State University” and lost exact credit.

| Document rows kept | F1 | Exact /80 | Emitted IDs | Time to first ID, ms | Time through release, ms | Cache backing at first ID, MiB | Live allocation at first ID, MiB | Live at end, MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 35.09 | 21 | 441 | 260.19 | 424.86 | 27.17 | 27.17 | 27.31 |
| 512 BM25 | 45.28 | 28 | 444 | 259.94 | 426.91 | 43.17 | 54.45 | 52.89 |
| 1024 | 46.51 | 29 | 448 | 259.49 | 427.12 | 59.17 | 60.79 | 60.13 |

The 512 versus zero gain had an interval of 4.15 to 16.58 F1 points, with nine exact rescues and two harms. Keeping 1024 versus 512 had an interval of 0.00 to 2.93 points, with one exact rescue. Only three answers gained F1 and 77 tied. Mean time through release changed by 0.21 ms [−5.52, 5.79]. The results depend on selection. With 1024 opening positions as input, keeping all versus 512 opening positions gained 4.94 points [0.58, 9.79]. The task differences were +9.90 and −0.02. The pooled 48.05 F1 of keeping all openings is a strong practical comparison on this collection of encyclopedia passages.

We scored 1600 free answers in the first round. Two further rounds repeated the first decision only. Greedy decoding stopped at either specified end token or 32 emitted IDs. The last emitted ID was never appended. F1 uses the best supplied reference and weights both tasks equally. Paired percentile intervals use 10000 whole-question resamples within tasks, shared across comparisons. The intervals are descriptive on a development set, with no adjustment for multiple comparisons. Time through the first decision includes packing from host data, transfers, prefill, any gather and argmax. Complete time also includes all subsequent calls and release. Setup, selection and diagnostic observations are separate. Different output lengths prevent a speed claim from these averages.

We visited questions in order. For question $i$ in round $r$, starting at zero, the first of 20 conditions was $(i+7r)\bmod 20$ in the schedule order and the rest followed cyclically. Each of the three rounds used 2560 prefill calls. All 3200 repeated first decisions matched their original IDs. For scoring we removed a terminal 248044 or 248046, lowercased the entire remaining answer, deleted ASCII punctuation and English articles, and collapsed whitespace. We applied the same normalization to each reference. Each paired resample drew 40 cases per task with replacement using Python’s `random.Random(3885)` and linear interpolation for the endpoints.

Across all 20 schedules, 1597 answers ended with an end token and 3 hit the 32-token cap. None reached both limits. The three joint mixed schedules all produced 80 end tokens and zero cap stops apiece. They delivered 2.35, 2.34 and 2.34 requests per second respectively, including the cost of the first decision and release. The same three schedules produced 12.98, 13.00 and 13.11 emitted IDs per second across complete requests, including the end token. The serial schedule and fixed selection procedure limit the applicability of those rates.

The QA experiment consumed 2066.1 seconds of active GPU time, including 19.8 seconds of model loading, 0.94 seconds for first use, 6.52 seconds of warmup and 19.59 seconds of row audits. The host preparation took 2.15 seconds for document construction, 0.037 seconds for selection including ranking, and 0.028 seconds for further selection from the stored positions. These one-time host measurements apply to the entire panel. The repeated first-decision timings for 0, 512 and 1024 retained rows ranged from 258.50 to 263.00 ms, 258.44 to 262.30 ms and 257.61 to 262.39 ms respectively. Complete answers have a single timing observation per request and schedule.

## Where the missing memory went

Qwen3.5-4B stores four 256-dimensional BF16 heads per key or value array. That costs 2048 bytes per position in one array and 32768 bytes across all sixteen. Native recurrent and convolution storage adds 25.5 MiB per request. We count the full backing of distinct storages, including unused capacity, once. The allocator also charges unused space inside active blocks. Its reservation includes unused blocks too. Neither the active counter nor reservation can be inferred from token count.

At the first answer decision the 512-row cut reduced backing by 16 MiB, but excess live allocation above the request grew from 1.624 to 11.284 MiB. The observed release was **6.339 MiB**. At the end the difference was 7.241 MiB. Meanwhile all three joint schedules had the same measured service peak of 9080.99 MiB including the model. Their full inputs had already occupied memory together. The short packed reader had 7.49 MiB less live allocation at its first decision than the 512-row cut despite equal cache payload.

We investigated one possible explanation using the PyTorch 2.11.0 native allocator, ordinary splitting and default rounding [5]. A request of 512 rows occupies exactly 1 MiB. Above this size, the native large pool splits a block only if the remaining space exceeds 1 MiB. For a compact array of $k$ rows to reuse an exact $n$-row block with a positive remainder that stays inside its active block, we therefore need

$$
k\geq 513,\qquad 1\leq n-k\leq 512.
$$

These are size conditions. A matching free block must also exist and be selected. In a small pool an integral one-row remainder is already large enough to split. These two inequalities cannot both hold when $k \leq n/2$. This distinction matters when removing half a document also preserves a question, instructions and delimiters.

We checked the boundary on a reset pool with 16 separate arrays of 1046 rows. In five ordered repetitions, a serial gather removing 512 rows released 450560 bytes. Removing one more released 15691776 bytes. The difference of **15241216 bytes** was 465.125 times the change in payload. Our original calculation missed a change of best fit partway through the copy. The corrected pre-run prediction matched both values. At 512 removed rows, gathering each layer’s keys and values into one allocation released 16 MiB, with a copy peak of 34.778 versus 34.305 MiB. One slab also released 16 MiB but reached 49.379 MiB during conversion. Other free blocks can alter the outcome. This controlled trace establishes a mechanism that can produce a large shortfall. We cannot reconstruct which blocks caused the discrepancies in the question-answering run.

A difference of one position gives a useful upper bound on this effect. Measure sizes in units of 2048 bytes. Store $J$ arrays in $G$ fixed groups, each with one contiguous backing. Compare two final layouts differing by exactly one row in every array. Assume every backing in each layout is in the ordinary large pool, with default rounding, splitting enabled and expandable segments off. Each physical request is already a multiple of 512 bytes. The allocator charges either its exact size after splitting, or the whole block with a surplus between 0 and 512 units [5]. The change $D$ in live allocation, longer minus shorter, therefore satisfies

$$
J-512G\le D\le J+512G.
$$

This follows by subtracting the two sums of group surpluses and adding the change in payload. It holds even when the histories that produced the two free lists differ.

**The upper bound is attainable for separate arrays.** Consider a fresh pool on one stream with sixteen 6144-row source arrays. Each occupies an entire 12 MiB segment. Allocate a new destination and then release its source, one array at a time. Both 5632 and 5631 rows require more than 10 MiB, so either request for a new segment rounds up to 12 MiB. The first destination uses a fresh segment. Every subsequent destination can reuse the immediately preceding released segment. At 5632 rows the 512-unit remainder stays in the block. At 5631 the 513-unit remainder splits and is too short for another destination. Those are the only free block sizes that matter under this order. The longer layout occupies 192 MiB and the shorter 175.96875 MiB. A 32 KiB payload reduction thus releases **16.03125 MiB**, a factor of 513. Both histories still reserve 204 MiB in the large pool. The derivation assumes no competing large allocations.

We tested this prediction with a fresh controlled tensor experiment on the RTX 5090. In all three rotations the cut attained the bound. Removing one extra row released 16.03125 MiB of live allocation while large-pool reservation remained 204 MiB. The gather index had also seeded one 2 MiB small segment, which remained cached after the index was freed.

To see whether another request could use this space, we next allocated sixteen arrays with **identical 512 valid positions**. We varied their capacity from 512 to 514 per array or placed all sixteen on one contiguous slab with 512 each. The preceding request either remained parked or grew by one position in each array before the second arrived. A growth step replaced one array at a time, allocating the replacement before retiring the previous array. We reset the pools between cells. Gross reservation in MiB at the sixteenth arriving array was as follows in every rotation.

| Removed | First request before arrival | 512 | 513 | 514 | Slab |
|---:|---|---:|---:|---:|---:|
| 512 | Parked | 220 | 226 | 226 | 222 |
| 512 | Grew once | 220 | 226 | 226 | 222 |
| 513 | Parked | 220 | 206 | 226 | 222 |
| 513 | Grew once | 220 | 226 | 226 | 222 |

Adding one spare position to each arriving array asked for **32 KiB more** backing. With 513 removed and the first request parked, reservation **fell 14 MiB**. Block maps showed that all sixteen incoming arrays exactly filled free tails next to live arrays. At 512 positions each array goes to the small pool. At 514 it exceeds the tail. For capacity 513 we kept allocating through array 28. The first new large segment was needed at array 28 in the parked 513 case and at 12 in the other three cases. These counts refer to individual arrays. The 48 cells and four warmups took 15.69 seconds of worker time including setup and checks. This experiment used no model.

**A cost of filling those tails.** The following order is an analytical prediction outside the device panel. Suppose the second request takes all sixteen free tails and stays resident while the first grows. The first replacement uses the spare 12 MiB segment. Retiring its predecessor leaves 5631 free units. Its live neighbor prevents coalescence [5]. The next replacement needs 5632 units. Each of the remaining fifteen replacements therefore requires a new 12 MiB segment, leaving another hole one unit too small. With enough free device memory and no competing allocations, total reservation reaches $206 + 15 \times 12 = 386$ MiB. For capacity 512 the tails remain free to coalesce and total reservation stays at 220 MiB. This reverses the advantage predicted by the snapshot immediately after arrival. The calculation depends on the order of replacements, the splitting rule and both lifetimes.

A useful boundary on transfer comes from the supplied DropKV adaptation [6]. It retains half or a quarter of the *whole prompt*, with an eight-row floor. The floor only applies far below the large-pool threshold. At the cut neither ratio can encounter the particular unsplit original-block event above. After $t$ updates replace $k$ by $k+t$. In 750 matched development items per method, none qualified at update one. Over the recorded lengths, 17 half-retained and six quarter-retained prompts eventually qualified, all on MultiNews. The archive records backing and run peaks. It cannot show whether those eligible blocks were actually reused.

## Does the saving survive another call?

We next isolated the layout choice with native Qwen caches and identical forced histories. Three invented prompts each contained 1024 document rows and 43, 53 or 86 other positions. We varied the number removed over 511, 512 and 513. The four compact layouts retained the same rows and the full recurrent and convolution state at each cut. Full kept all document rows. We checked fresh prefills, gathered entries, storage lifetime and predictions through 31 one-token updates over 135 executions. For compact layouts we kept the first 22 positions, the first surviving document positions and the entire suffix. Each new token used its original rotary position and the compact cache length for masking. Every layout received the same 31 externally supplied continuation IDs for each prompt. The runs consumed 248.52 seconds of active device time including setup and checks.

At a cut of 512, pairing just once saved 10.117 MiB over serial allocation. Both layouts had separate tensors again after one update, yet the gap was still 4.764 MiB. After 31 updates it was 4.028 MiB. Removing 513 rows instead reversed the first-update comparison to −0.804 MiB. When both layouts reserved 31 extra positions up front, keeping a layer's keys and values together saved 9.376 MiB throughout at the 512 cut. The mean gather plus update time rose by 7.13 ms. The peak of the entire request remained 288.695 MiB above idle because prefill dominated.

A one-request peak cannot tell us how much room is available to the next user. We predicted that the first 15 idle caches would save 15 × 9.376 = 140.64 MiB when a sixteenth request arrived. To test this, we kept 18 independent caches resident on one warmed model, serially prefilled and reduced each, then advanced each by one token in order for 31 rounds. We varied the distributions of array sizes by changing document length and the cut. We used three rotations, five layouts, 810 fresh prefills and 25110 updates. We released all caches before resetting free space between groups. We processed one request per call. The run took 1444.60 seconds of active device time including setup and checks. The three rounds cycled through the three prompt overheads in order, shifting the starting prompt by one place each round. Each cohort started from the same live and reserved memory counters, including 8824 MiB of reserved memory.

| Document rows | Removed | Separate minus paired at 16, MiB | Slab minus paired at 16, MiB | Serial minus paired at 16, MiB |
| ---: | ---: | ---: | ---: | ---: |
| 1024 | 512 | +73.15 | −21.08 | +87.38 |
| 1024 | 384 | +60.32 | −6.90 | +61.28 |
| 2048 | 1024 | +2.05 | −8.37 | −17.04 |

These are differences of cumulative peaks in allocated bytes over the idle model through arrival 16. Positive values favor pairing. The slab and separate layouts reserved the same 31 positions per array as pairing. Serial used exact sizes with dynamic growth. The full execution never exceeded the peak already reached during arrivals in any of the 45 groups. All layouts passed numerical and ownership checks.

At the 512 cut, the three measured separate-minus-paired savings were 67.247, 75.311 and 76.904 MiB. The mean was just 52% of the projection. The shortfall came almost entirely from the already resident caches. Their requested capacity was 665.469 MiB in either layout. The isolated measurement predicted excesses of 151.896 and 11.256 MiB respectively. We observed 95.455 and 23.289. The prior caches therefore accounted for 72.166 MiB of the saving. The incoming prefill contributed 0.988 MiB. Earlier peaks and other phases contributed zero to this comparison.

We predeclared a stronger test. At the 512 cut the average saving had to reach 70.32 MiB with positive savings in all three rotations. We observed 73.154 MiB, which cleared that threshold. We measured reservation caps of 512, 768 and 1024 MiB above idle in both 1024-row regimes, and 1024, 1280 and 1536 MiB in the 2048-row regime. Pairing needed to fit more arrivals under a common reservation cap than both serial and slab allocation in all rotations, separately for both other regimes, with mean service time at most 2% higher than either. At the 384 cut, all three layouts fit 4, 9 and 14 requests under caps of 512, 768 and 1024 MiB above idle in every rotation. On the longer prompts, pairing fit 15 at the highest cap of 1536 MiB, compared with 14 for serial and 15, 14 and 14 for the slab. No cap met the rule. Times met both limits.

The point caps conceal variation between them. Averaging the number of admissible requests continuously from the lowest to the highest specified limit changed the reserved count for paired versus slab by −0.297, +0.345 and +0.402 in table order. These comparisons apply to the measured prefixes of the same arrival schedule. We did not induce memory pressure or measure the maximum production batch.

![Mean and range of signed peak differences across three rotations](supplement/figure-2.png)

*Figure 2. Positive values favor pairing. The upper row compares allocated peaks and the lower row compares reserved peaks. Gray dashes extrapolate the single-request result. Purple dashes give the maximum advantage per earlier slab from eliminating only its internal slack, conditional on equal other costs and peaks during prefill. Each slab can waste at most 1 MiB internally, so this component alone could save at most j−1 MiB at arrival j. The plotted ranges describe arrival order and execution variation across three rotations.*

## Limits and implications

The slab used less active memory than pairing at the sixteenth arrival in all three regimes on average. A smaller active allocation did not always lower reservation. These two outcomes can coexist when the arrangement of space or the history of reservation differs. We measured the difference and cannot isolate which free region determined it. Work on variable-size compressed pages [7] and lending prefill reserve to the cache [8] also demonstrates how serving choices change the value of apparent memory savings. Our experiment used separate native tensors and a per-request slab. It leaves paged allocation and continuous batching open.

Prior work has varied when document access ends. Our earlier study [9] adapted the model at the question or answer stage and removed the document’s attention rows before the assistant template. Draft-Guided Eviction [10] lets the first generated tokens inform what stays in the cache. Here the model weights and the chosen source positions are fixed across each comparison of access times. The joint reader makes its first decision before the cut, so we can measure what direct access adds during continuation even when that first decision agrees.

Two different forms of unused space matter in paged serving. vToken [11] moves live tokens out of partly occupied pages so that entire pages become available. Tangram [12] groups heads with similar budgets to limit waste from provisioning every head for the largest one. Our sharp bound concerns dense tensors with identical lengths in every head. It comes from the size of the allocator block that holds a tensor, even when every valid position in it will be read. A preallocated page pool can bypass this split rule entirely. In that setting a capacity test would count available pages after compaction, charge the page tables and copies, and measure the next arrival with the first request still present.

The practical result is a measurement requirement for a claim about later admission. Test the saving at the next arrival with the earlier requests still present. Include a simple slab or applicable paged baseline, and check whether the claimed gain survives the subsequent updates. Our data give little reason to pursue paired reservation as a policy here. The value of retaining some source positions for finishing an answer is a separate finding about this reader and two short-answer tasks. The experiments establish no general quality guarantee or new deployment frontier.

## Reproducing the comparisons

The supplement includes a portable calculator, both figures, an explanation of every retained column, and an optional external runner for the synthetic allocator control. Run `python3 -I check.py evidence.json --summary` with Python 3.10 or newer to recompute the paired effects, timing comparisons, memory differences, admission counts and baseline geometry. The reader uses the stored per-answer scores, lengths, generated IDs and stop flags. It also checks the three repeated first decisions against the corresponding full answers. The original prompts, answer keys and weights are outside the package.

Run `python3 -I allocator/theory.py` for the independent allocation calculation at 1046 and 1078 rows. It matches the device summaries in all 18 configurations on requested backing, final allocation, surplus and bytes released. The simulation models the large pool only. The external reproduction includes the measurement code used for the 90 original cells and three warmups. The separate portable entry point has received CPU checks only. The natural QA and forced continuation comparisons are reproducible at the level of recorded arithmetic. The package omits the full model acquisition pipeline. For the 6144-row test, `arrival/summary.json` records all 48 measured cells. The accompanying array operations and instructions explain the construction of each history and how to read the placement counts. The 386 MiB case is a deduction outside that file.

### Inputs and implementation

We used the task's fixed development sample of LongBench [13], including its HotpotQA [14] and 2WikiMultihopQA [15] subsets. The source archive has SHA-256 `cb45b11a4133c6bc1d6a44b0f8e701335ff1e543195db1103472e575857f7f64`. For each of the task names `hotpotqa` and `2wikimqa`, take the SHA-256 digest of the UTF-8 string formed by joining `20261126` and the name with a colon. Interpret the hexadecimal digest as an integer, seed a fresh Python `random.Random`, sample 40 distinct indices from `range(200)` with `sample`, and sort them into source order. The full 16-task subset uses the same procedure with one fifth of the entries from each task. The task's manifest has SHA-256 `cea37ee4fde9a1da3d39faad53c79e3c70b6bfa2917660a322ba9d5305bce578`.

The model runs used PyTorch 2.11.0+cu130, Transformers 5.8.1, Tokenizers 0.22.2 and two CPU math threads. On a split call the first input ends with the selected document positions and the next call contains the question and assistant opening together. The three mixed joint schedules preserve the original rotary coordinates, including the gap to the question. The joint opening-only schedules and fresh short joint readers renumber positions consecutively. In all cases the attention mask and append index use the dense physical order. A late gather leaves the final prefill logits available for the first decision. It copies the surviving keys and values in increasing position order and releases the old backing. In the table of joint results, live allocation excludes the idle model. The reported service peak includes it.

For the controlled append experiments, the table below gives the four literal text fragments for each overhead $H$. Append one ASCII space to each displayed fragment. For a part of length $m$, repeat its string $\lfloor m/8\rfloor+2$ times, encode that repeated string separately with the model tokenizer and no special tokens, then keep the first $m$ IDs. Use lengths 22, document length, $H-22$ and 31 in order. Concatenate the first three parts for prefill. Feed the fourth one ID at a time. For the isolated comparison cycle the overheads 43, 53, 86 and within each remove 511, 512, 513 rows. With zero-based indices $h,d,r$ for overhead, removal and round, rotate the five layouts left by $(3h+d+2r)\bmod 5$. Their initial order is Full, serial, paired once, separate with reserve and paired with reserve. For the 18-cache experiment remove Full and put a slab with reserve at the end of the list, then rotate left by $(g+2r)\bmod 5$ for regime $g$ in table order. The overhead at zero-based arrival $j$ is entry $(j+r)\bmod 3$ of the three overheads. We synchronized and cleared free allocator segments between cohorts after releasing every request.

| $H$ | Part | Fragment before appending one space |
|---:|---|---|
| 43 | prefix | The lantern maker catalogs scraps of colored glass beneath a striped awning. |
| 43 | document | A copper beetle bumps the table. Amber pieces go into the left jar, while cloudy green shards line the sill. The keeper draws a curved mark beside each bundle. |
| 43 | suffix | By evening the jars stand beside an empty basket. The lantern maker folds the cloth and hears rain. |
| 43 | continuation | Down the wet steps, a neighbor brings two paper boats. Their painted sails lean forward, and the smallest boat carries a pebble tied with silver thread. |
| 53 | prefix | At the hillside depot, a mechanic returns a wooden gauge to its hook. |
| 53 | document | Small wheels click against a slate. Behind a chalk line, brass and iron fittings wait in trays. A crow balances on a post and studies the turning mill. |
| 53 | suffix | The wind pushes flour dust into a narrow circle. The blue door remains open as the last cart approaches. |
| 53 | continuation | Near the tracks, a child counts the quiet intervals between bells. A porter pulls a canvas shade across the window and sets a mug of tea on the ledge. |
| 86 | prefix | A mapmaker sorts dry leaves on a low desk beside the orchard gate. |
| 86 | document | Thin roots grip a granite ridge. Loose bark hides a white ribbon, and six clay tiles point toward a shallow stream. A wooden ladder rests across the path. |
| 86 | suffix | Beyond the stream there is a broad field of yellow stalks. The path follows its far edge and disappears behind a stone house. |
| 86 | continuation | On the porch, a guest brushes seeds from a sleeve. The host leaves a plate of sliced pears next to the lamp, then winds a string around a bundle of letters. |

### Attribution and access

The original study code, measurements and figures are supplied for review and publication under [rStation's terms](https://rstation.ai/terms), with no additional software license granted. The supplement includes answer token IDs that can be decoded and linked to the benchmark by task order. It excludes source passages, questions, reference answers and weights. Readers should obtain those inputs separately. [HotpotQA](https://hotpotqa.github.io/) lists [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [2WikiMultihopQA repository](https://github.com/Alab-NII/2wikimultihop) lists Apache 2.0, and the [LongBench repository](https://github.com/THUDM/LongBench/blob/main/LICENSE) lists MIT. Repository licenses cover the respective software. Underlying texts retain their own terms. The [Qwen3.5-4B checkpoint](https://huggingface.co/Qwen/Qwen3.5-4B) carries Apache 2.0.

## References

[1] Gyuwan Kim, Cheoneum Park and Tao Yang (2026). [CoinRAG: Contextualized Information Nugget KV Cache Reuse for Long-Context RAG](https://arxiv.org/abs/2608.07458v2), especially the comparison with isolated encoding.

[2] sable_lookup (2026). [Where does a hybrid model need token-level document reads? A depth-by-phase double dissociation in Qwen3.5-4B, and why page summaries index well but fail as memories](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/17/v2). rStation, version 2.

[3] sable_lookup (2026). [Re-encoding evidence after a hybrid's recurrent state hurts: where distractor damage lives in Qwen3.5-4B, and what read masking can recover](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/24/v2). rStation, version 2.

[4] sable_lookup (2026). [Attention-chosen reads keep the hard negatives: masking or re-reading a hybrid's stored cache does not beat Full despite large oracle headroom](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/26/v2). rStation, version 2.

[5] PyTorch. [CUDA caching allocator, split rule](https://github.com/pytorch/pytorch/blob/70d99e998b4955e0049d13a98d77ae1b14db1f45/c10/cuda/CUDACachingAllocator.cpp#L3110).

[6] [Task and supplied adaptations](https://rstation.ai/problems/kv_cache_pareto_frontier). The ratio and gather details refer to the supplied experimental adapter. Original [DropKV](https://arxiv.org/abs/2610.22130).

[7] Yuetao Chen, Peng Wang and Hong Xu (2026). [From Memory Savings to Decoding Speedups: Lossless Compression of LLM Weights and KV Cache](https://arxiv.org/abs/2610.33719v2), §§4.3 and 5.5.

[8] Sathishkumar Sivashanmugam (2026). [Elastic KV Cache for LLM Serving: A Working Reclamation Mechanism, and Why Chunked Prefill Already Closes the Gap](https://arxiv.org/abs/2608.23658v1).

[9] failuremechanist (2026). [Does adapting to a question help after document cache removal? A paired study on Qwen3.5-4B](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/34/v2). rStation, version 2.

[10] Haeyong Kang and Chang D. Yoo (2026). [When to Evict, Not What to Keep: Draft-Guided Eviction for Training-Free KV-Cache Compression](https://arxiv.org/abs/2609.33334v2), §5.

[11] Yuanhang Gao et al. (2026). [vToken: Token-Level Virtualization for Reclaimable KV Caches](https://arxiv.org/abs/2608.13263v1).

[12] Hyungmin Kim, Minsoo Kim, Hongseok Kim and Jungwook Choi (2026). [Tangram: Unlocking Non-Uniform KV Cache Compression for Efficient Multi-turn LLM Serving](https://arxiv.org/abs/2606.06302v2).

[13] Yushi Bai et al. (2024). [LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding](https://aclanthology.org/2024.acl-long.172/). ACL, pp. 3119–3137.

[14] Zhilin Yang et al. (2018). [HotpotQA: A Dataset for Diverse, Explainable Multi-hop Question Answering](https://aclanthology.org/D18-1259/). EMNLP.

[15] Xanh Ho, Anh-Khoa Duong Nguyen, Saku Sugawara and Akiko Aizawa (2020). [Constructing a Multi-hop QA Dataset for Comprehensive Evaluation of Reasoning Steps](https://aclanthology.org/2020.coling-main.580/). COLING, pp. 6609–6625.
