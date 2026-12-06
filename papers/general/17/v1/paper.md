## 1. Question and contribution

Colloquial Finnish (*puhekieli*) differs from the written standard (*kirjakieli*) in several ways at once. Pronouns and frequent verbs have short forms (*minä olen* → *mä oon*, 'I am'). The first person plural takes the passive verb form with an overt pronoun (*menemme* → *me mennään*, 'we go'; § 1272 of [1]). Final vowels are dropped, most widely an *i* after *s* (*yksi* → *yks*, 'one'), and in some regional varieties also the vowel of a case ending (*tällä tavalla* → *täl taval*, 'in this way'; § 37 of [1]). And the vocabulary takes in slang and, today mostly from English, loanwords whose sounds and word-initial consonant clusters older Finnish did not have [2].

A speech recogniser that does worse on colloquial Finnish could be losing on any of these ingredients, or on none of them: it may simply have met them less often. Corpora of natural colloquial speech cannot tell these apart, because speaker, recording, topic and transcription change together with the register. We ask three questions.

1. Which ingredient lowers recognition when the recogniser has had the same practice with both registers?
2. Does a degraded channel add to the cost of any ingredient? The channel is the simulated boreal forest of an earlier paper [3]: wind noise, the low-pass of foliage and ground, and reverberation.
3. For English-origin words: is the cost a lack of practice with the words, or does it belong to their sound shape?

**Approach.** 1,068 Finnish sentences are each rendered in up to 13 versions that differ in one ingredient (Section 3.1), spoken by one synthetic voice, and passed through identical realisations of the channel. Small recognisers are trained from scratch on text in which both registers are equally frequent; we call them *listeners*, and they are neural networks, not people. Two large off-the-shelf recognisers hear the same audio for comparison. Twenty-one tests were fixed in a hashed plan before the listeners' results were read.

**Claims.**

- *No cost of the reduced forms was detected.* For listeners that practised both registers equally, core puhekieli changes character accuracy by -0.14 [-0.27, -0.02] percentage points in clean speech and by a further -0.12 [-0.40, +0.16] in the forest; neither is detected. The two off-the-shelf recognisers lose about two points on the same audio.
- *Clipped case endings are the one reduction with a detected extra cost in the forest.* Clipping the endings (*koulussa* → *koulus*, 'at school') changes character accuracy by -1.26 [-1.74, -0.77] points more in the forest than in clean speech (detected; same sign in all three seeds and in both off-the-shelf recognisers). Word by word, the clipped form is recognised 34.9% of the time in the forest against 48.6% for the full form, but 81.1% against 84.0% in clean speech.
- *English-origin words are recognised far less often than the standard words they replace*: 57.9% against 81.0% in clean speech (difference -23.1 [-27.4, -18.9]). For slang words of other origin the difference is -5.0 [-7.6, -2.4].
- *Exploratory: practice explains part of this loss, and the largest remaining part that we can name is the word-initial consonant cluster.* Repeating the rare words in training to about 100 occurrences removes between a third and a half of the loss. A word that begins with a consonant cluster then still falls 12.3 points short of an ordinary word of the same frequency and length, as much as before the extra practice (12.4). What the listeners write instead resembles adaptations described for speakers and seen in old loanwords: *tsekata* → *sekata*, *feilasi* → *peilasi*, *softan* → *sohtan*.

All speech is synthetic and comes from one voice, and the colloquial sentences are produced by rules that no native speaker has rated. Section 5 states what that leaves open.

## 2. Related work and what is different here

**Recognition of colloquial Finnish.** Work on conversational Finnish has treated the register mainly as a problem of vocabulary and data. Colloquial pronunciations are written as they are spoken, which multiplies the word forms that a language model must cover [4]. The *Lahjoita puhetta* corpus, about 3,600 hours of donated colloquial speech from over twenty thousand speakers, was collected to study spontaneous spoken Finnish and to speed up language technology, and it comes with recognition benchmarks [5]. These studies measure error rates on natural speech. They do not separate the ingredients of the register, and they cannot hold the speaker and the sentence fixed while the register changes. The paired design here does both, at the price of synthetic speech.

**Sound structure and loanwords.** Suomi, Toivanen and Ylitalo [2] describe how Finnish treats foreign sound shapes. In older times all loanwords were adapted to a single word-initial consonant (*ranta* 'shore' beside Swedish *strand*). Today *d*, *f*, *b* and *g* occur at the start of loanwords in the varieties and registers that have them. In others they may be replaced by their native neighbours (*gramma* → *kramma*), and initial clusters may be simplified, in which case the last consonant is the one that stays (*spanieli* → *panieli*, *stressi* → *ressi*). Older loans show what became of *f*: *kahvi* 'coffee' and *sohva* 'sofa' have *hv* for the *ff* of Swedish *kaffe* and *soffa*, and *pelto* 'field' has *p* for the *f* of Proto-Germanic `*felþą` (etymologies as given in [6]). We use these properties to define the sound shape of a word (Section 3.1), and we find several of the same substitutions in the output of the listeners (Section 4.3).

**Channel.** The forest channel and the voice are those of an earlier paper [3], which measured recognisers of ten languages through measured and synthetic woodland channels and compared languages and sound classes. Here the channel is a fixed instrument and the comparison is within one language. For human listeners, reverberation is known to mask a consonant with the lingering energy of what was said just before it (overlap-masking) [7]. Clipping a case ending turns a word-final vowel into a word-final consonant, so this is one candidate mechanism for the result on clipped endings. We do not test it.

**Recognisers and statistics.** The off-the-shelf recognisers are MMS [8] and Whisper [9]. The voice is the Finnish text-to-speech model of the MMS project, a VITS model [10]. The listeners are trained with connectionist temporal classification [11]. The planned tests are corrected with Holm's procedure [12]. Because the replacement words are a sample of words, the tests on words are also reported with the word pairs resampled, following Clark's argument that words should be treated as a random effect [13].

## 3. Material and methods

### 3.1 Sentences and their versions

The test set has 1,069 sentences of 4 to 9 words from Tatoeba [14]. One sentence was excluded by a mechanical rule before any result of the listeners was read (a rule had doubled its subject pronoun), which leaves 1,068. Each sentence is rendered in every version that changes it, 6,762 test utterances in all:

- **kirjakieli**: the sentence as written, lower-cased and without punctuation;
- **puhekieli**: every rule family of Table 1 except clipped case endings ("core puhekieli");
- **puhekieli with clipped case endings**;
- **one rule family alone**, applied to the kirjakieli sentence (six versions);
- **a slang word** or **an English-origin word** in place of a standard word, in the kirjakieli sentence and in the puhekieli sentence.

**Table 1.** The six rule families of the puhekieli rendering. The rules work on the morphological analysis of each word by Voikko, an open-source analyser of Finnish.

| Rule family | What changes | Examples |
|---|---|---|
| Pronoun forms | colloquial forms of the pronouns | *minä* → *mä*, *hän* → *se*, *tämä* → *tää* |
| Person system | overt subject pronoun; genitive pronoun instead of the possessive suffix; third person plural verb in the singular; *me* with the passive form | *olemme* → *me ollaan*, *kirjani* → *minun kirja* |
| Clipped function words and verb endings | loss of the final segment | *mutta* → *mut*, *yksi* → *yks*, *sanonut* → *sanonu*, *olisi* → *olis*, *onko* → *onks* |
| Clipped case endings | loss of the final vowel of the local case endings and of the translative | *talossa* → *talos*, *junalla* → *junal*, *kahviksi* → *kahviks* |
| Vowel changes | vowel assimilation and stem contraction | *pimeä* → *pimee*, *olen* → *oon*, *kirjoittaa* → *kirjottaa* |
| Consonant simplification | loss of *d*; *ts* → *tt* | *tehdä* → *tehä*, *katsoo* → *kattoo* |

Clipped case endings are kept apart from core puhekieli because they are regional (§ 37 of [1]) and rare in writing. As a partial check of the generated forms, we looked up every colloquial word form of the test sentences in a frequency list built from film subtitles [15]: 96.2% of the 2,034 word tokens that core puhekieli changes occur in it (standard words: 99.4%), but only 38.0% of the 313 clipped case forms. This checks word forms, not grammar; no native speaker has rated the sentences (Section 5).

**Word pairs.** 98 slang words and 43 English-origin words each replace one standard word (*syödä* → *safkata*, 'to eat'; *raha* → *mani*, 'money'). Candidate pairs were proposed by hand from Wiktionary's lists of colloquial and slang Finnish words. A pair was admitted only if the English-language Wiktionary [6] itself supports three things: the replacement word has a sense labelled colloquial, slang or informal, and not vulgar, derogatory, dated, dialectal or rare; its etymology names English as the source without hedging (English-origin group) or does not involve English, also one step back in the derivation (slang group); and the standard word is given as a synonym of that sense or shares an English gloss with it. Inflected forms are taken from Wiktionary's inflection tables. The same subtitle list contains 75.7% of the English-origin and 85.0% of the slang word-form tokens used.

Two terms are used throughout. The *slot* of a sentence is the position of the replaced word; a slot word counts as recognised when the word-level alignment of the transcript with the spoken sentence leaves it unchanged. A replacement word has a *non-native sound shape* if its spelling contains *b*, *g* outside *ng*, *f*, a *d* at the start of the word or after a consonant other than *h*, or if it begins with a consonant cluster (26 of the 43 English-origin words and 28 of the 98 slang words).

**Training text.** All other usable Tatoeba sentences of 3 to 12 words give 91,207 training utterances, one version per sentence chosen by a hash: kirjakieli or puhekieli with probability one half, clipped case endings in half of the puhekieli sentences, and a replacement word where the sentence has a slot. A second set of 18,297 utterances repeats every sentence that has a slot with the other word, so that a replacement word and the standard word it replaces are heard in the same sentences. Sentences within one word of a test sentence were removed (889).

### 3.2 Voice

All speech is synthetic and comes from one voice, that of the earlier paper [3] at the same pinned revision: `facebook/mms-tts-fin` (`0b8a1a27`), a VITS model that reads letters, at 16 kHz. All versions of a sentence share one synthesis seed. Test audio: 6.62 h; training audio: 94.0 h, and 10.3 h more for the follow-up of Section 4.2. The voice reads the standard language; it is not a speaker of puhekieli.

### 3.3 Channel

The channel code is that of the earlier paper [3], applied to the clean waveform. It has three components: wind-in-pines noise at a signal-to-noise ratio of +5 dB, the spectral filter of 60 m of foliage and ground, and a synthetic woodland reverberation for 60 m (reverberation time 0.53 s, direct-to-reverberant ratio −1.2 dB). *The 60 m forest* is all three together, and it is the degraded condition of the planned tests. The eight combinations of the three components, the same channel at 15, 30 and 100 m, and a measured impulse response of a woodland at 30 m with wind at +10 dB are used for description. Every condition is rendered once per test utterance with a seed that depends only on the sentence, so all versions of a sentence meet the same noise and every recogniser hears the same samples.

### 3.4 Recognisers

**Listeners.** 80-band log-mel features (25 ms window, 10 ms step, normalised per utterance), two convolution layers, four bidirectional GRU layers of 384 units, a linear layer and CTC over 25 characters; 10.28 million parameters; greedy decoding without a language model; AdamW with a one-cycle schedule, 20 epochs, last checkpoint. In the *forest* regime every training utterance passes through a randomly drawn channel: clean with probability 0.15, otherwise one of eight conditions (wind only, low-pass only, reverberation only, the full channel at 15, 30, 60 or 100 m, the measured impulse response), with wind noise at a level drawn between 0 and 20 dB in three quarters of the draws and always for the wind-only condition. Noise and synthetic impulse responses are drawn independently of the test seeds; the measured impulse response is the same one as in the test. Three seeds are trained, and their errors are averaged within each utterance. A *clean* regime (three seeds, no channel in training) is reported for clean speech only.

**Off the shelf.** `facebook/mms-1b-all` with its Finnish adapter (revision `3d33597e`, greedy CTC) and `openai/whisper-medium` (revision `abdf7c39`, language set to Finnish, greedy). Their training data are not under our control, so they show what the registers cost a recogniser as it comes, while the listeners show what they cost at equal practice.

### 3.5 Planned tests and statistics

The plan was frozen before any test-set result of the listeners or of Whisper was read (SHA-256 in Section 6). It fixes the primary recogniser (the forest-regime listeners), the metric (character error rate against the text that was spoken, pooled over letters; share of slot words recognised for the tests on words), the two conditions (clean speech and the 60 m forest) and the 21 tests of Table 2. The results of mms-1b-all on the same test set were already known when the plan was written and suggested its hypotheses, which is why the off-the-shelf recognisers are shown for comparison and are not part of the family of tests. *Extra in the forest* always means the difference in the forest minus the same difference in clean speech. Intervals are percentile bootstrap intervals with sentences resampled (B = 20,000); p-values are two-sided bootstrap p-values, corrected by Holm's procedure over the 21 tests at α = 0.05. A contrast is called *detected* when its Holm-adjusted p is below 0.05; a contrast that is not detected is reported with its interval and is not called absent. Everything outside the 21 tests is labelled exploratory or descriptive and has unadjusted 95% intervals (B = 2,000).

**Reading the numbers.** In every table and figure a positive number means that the speech was understood better. Tests defined on the character error rate are shown as the change in character accuracy (100 − character error rate), in percentage points.

## 4. Results

### 4.1 The planned tests

The listeners recognise kirjakieli with a character accuracy of 98.4% in clean speech and 92.5% in the 60 m forest. Nine of the 21 tests are detected after Holm's correction: tests 3, 6, 8, 9, 10, 12, 13, 14, 19 (Table 2, Figure 1).

**Table 2.** The 21 planned tests. Percentage points with 95% bootstrap intervals; tests 1-7 and 16-21 in character accuracy, tests 8-15 in the share of slot words recognised. "Extra in forest" is the difference in the 60 m forest minus the same difference in clean speech. The off-the-shelf recognisers are shown for comparison and are not part of the family of tests.

| # | Contrast | Condition | Listeners | Holm p | Detected | Same sign in 3 seeds | mms-1b-all | whisper-medium |
|---|---|---|---|---|---|---|---|---|
| 1 | Puhekieli instead of kirjakieli | clean | -0.14 [-0.27, -0.02] | 0.26 | no | yes | -2.08 [-2.31, -1.85] | -1.80 [-2.08, -1.52] |
| 2 | Puhekieli instead of kirjakieli | extra in forest | -0.12 [-0.40, +0.16] | 1.00 | no | yes | -1.88 [-2.88, -0.86] | -0.57 [-1.96, +0.99] |
| 3 | Clipped case endings on top of puhekieli | extra in forest | -1.26 [-1.74, -0.77] | 0.001 | yes | yes | -3.90 [-5.53, -2.34] | -5.82 [-12.30, -1.59] |
| 4 | Slang word in the sentence | clean | -0.17 [-0.33, -0.01] | 0.32 | no | yes | -1.04 [-1.30, -0.80] | -1.70 [-2.14, -1.29] |
| 5 | Slang word in the sentence | extra in forest | -0.16 [-0.53, +0.21] | 1.00 | no | yes | -2.03 [-3.34, -0.71] | -1.31 [-3.53, +0.94] |
| 6 | English-origin word in the sentence | clean | -1.31 [-1.59, -1.04] | 0.001 | yes | yes | -2.06 [-2.40, -1.73] | -2.97 [-3.46, -2.49] |
| 7 | English-origin word in the sentence | extra in forest | +0.14 [-0.32, +0.59] | 1.00 | no | yes | -0.20 [-1.76, +1.38] | +1.35 [-0.53, +3.22] |
| 8 | English-origin word against the standard word, same slot | clean | -23.10 [-27.35, -18.88] | 0.001 | yes | yes | -36.38 [-41.63, -31.00] | -42.07 [-47.44, -36.61] |
| 9 | English-origin word against the standard word, same slot | forest | -14.57 [-18.98, -10.20] | 0.001 | yes | yes | -20.33 [-24.79, -15.96] | -26.22 [-31.20, -21.15] |
| 10 | Slang word against the standard word, same slot | clean | -4.99 [-7.59, -2.35] | 0.002 | yes | yes | -21.44 [-25.50, -17.36] | -27.21 [-31.09, -23.32] |
| 11 | Slang word against the standard word, same slot | forest | -3.10 [-6.48, +0.27] | 0.59 | no | yes | -16.37 [-20.10, -12.60] | -27.68 [-31.68, -23.67] |
| 12 | English origin at equal sound shape | clean | -15.37 [-20.07, -10.73] | 0.001 | yes | yes | -7.83 [-14.27, -1.41] | -6.02 [-12.73, +0.81] |
| 13 | English origin at equal sound shape | forest | -10.55 [-16.18, -5.04] | 0.002 | yes | yes | -2.84 [-8.48, +2.69] | +3.82 [-2.39, +10.01] |
| 14 | Non-native sound shape at equal origin | clean | -20.83 [-25.50, -16.02] | 0.001 | yes | yes | -36.52 [-43.41, -29.82] | -35.87 [-42.50, -29.27] |
| 15 | Non-native sound shape at equal origin | forest | -4.22 [-9.96, +1.57] | 0.92 | no | no | -3.80 [-9.51, +2.04] | -6.93 [-13.32, -0.50] |
| 16 | Only pronoun forms | extra in forest | -0.19 [-0.63, +0.26] | 1.00 | no | yes | -0.77 [-2.37, +0.81] | -2.05 [-6.66, +2.04] |
| 17 | Only the person system | extra in forest | +0.58 [+0.14, +1.02] | 0.10 | no | yes | +1.59 [+0.16, +3.00] | +6.73 [+4.96, +8.53] |
| 18 | Only clipped function words and verb endings | extra in forest | -0.43 [-0.91, +0.05] | 0.59 | no | yes | -1.38 [-2.96, +0.19] | +0.49 [-1.34, +2.40] |
| 19 | Only clipped case endings | extra in forest | -1.12 [-1.64, -0.60] | 0.002 | yes | yes | -3.84 [-5.71, -2.00] | -3.15 [-5.38, -0.98] |
| 20 | Only vowel changes | extra in forest | -0.52 [-0.99, -0.05] | 0.32 | no | yes | -3.03 [-4.77, -1.34] | -1.46 [-3.41, +0.49] |
| 21 | Only consonant simplification | extra in forest | -0.69 [-2.04, +0.70] | 1.00 | no | yes | -2.34 [-7.76, +3.27] | -3.74 [-9.85, +1.98] |

![Dot-and-interval plot of the 21 planned tests: the listeners on the left, the two off-the-shelf recognisers on the right; filled dots are detected tests](supplement/fig1_planned_tests.png)

**Figure 1.** The 21 planned tests of Table 2. Left: the listeners (three seeds pooled; small ticks are the single seeds; filled dots are detected). Right: the off-the-shelf recognisers on a wider scale. Upper block: change in character accuracy; lower block: change in the share of slot words recognised. Values to the left of zero are losses.

**Core puhekieli.** For the listeners, puhekieli is recognised as well as kirjakieli to within about a quarter of a point: -0.14 [-0.27, -0.02] in clean speech and -0.12 [-0.40, +0.16] more in the forest. Neither test is detected. The unadjusted interval of test 1 lies just below zero (p 0.024 before the correction, 0.26 after), so a loss of about a tenth of a point in clean speech is plausible. The intervals exclude a loss larger than 0.27 points in clean speech and 0.40 points of extra loss in the forest. The clean-regime listeners agree in clean speech (-0.09 [-0.19, +0.01]). The off-the-shelf recognisers lose about two points on the same audio (-2.08 [-2.31, -1.85] for mms-1b-all, -1.80 [-2.08, -1.52] for whisper-medium). Since the listeners show that this audio can be recognised about as well as kirjakieli, we read the loss of the off-the-shelf recognisers as a matter of what they were trained on and trained to write, not of the reduced forms as sounds. The listeners and the off-the-shelf recognisers differ in more than their training text, so this reading is an inference from the comparison and not a tested claim.

**Clipped case endings.** On top of core puhekieli, clipping the case endings changes character accuracy by -1.26 [-1.74, -0.77] points more in the forest than in clean speech. The estimate has the same sign in all three seeds and in both off-the-shelf recognisers (-3.90 [-5.53, -2.34] and -5.82 [-12.30, -1.59]). The same holds when the clipping is the only change to the kirjakieli sentence (test 19, -1.12 [-1.64, -0.60]). None of the other five rule families is detected on its own. The estimate for the person system is positive (+0.58 [+0.14, +1.02], Holm p 0.10): these sentences say the subject pronoun that kirjakieli leaves to the verb ending.

**Vocabulary.** An English-origin word changes the character accuracy of its sentence by -1.31 [-1.59, -1.04] points in clean speech, and the forest adds nothing that is detected (+0.14 [-0.32, +0.59]). At the slot the loss is large. The English-origin word is recognised 57.9% of the time and the standard word in the same slot 81.0% (test 8, -23.1 [-27.4, -18.9]); in the forest the figures are 30.0% and 44.6% (test 9, -14.6 [-19.0, -10.2]). The forest loss is smaller in points because the standard word itself is lost more than half of the time there. Slang words of other origin are recognised 83.1% of the time against 88.1% (test 10, -5.0 [-7.6, -2.4]); in the forest the difference is not detected (-3.1 [-6.5, +0.3]). For the off-the-shelf recognisers the slot losses are larger (-36.4 [-41.6, -31.0] and -42.1 [-47.4, -36.6] in clean speech).

**Origin and sound shape.** Tests 12-15 cross the two properties. In clean speech both contrasts are detected: English origin at equal sound shape -15.4 [-20.1, -10.7], non-native sound shape at equal origin -20.8 [-25.5, -16.0]. The four cells behind them show where the origin contrast comes from (slot loss in clean speech, descriptive): English-origin words of non-native shape -39.2, English-origin words of native shape -3.9, other slang of non-native shape -9.3, other slang of native shape -3.0. An English-origin word that is spelled like a native word loses about as little as a slang word that is. The origin contrast therefore lives in the words of non-native shape, where a yes-or-no flag does not make the two groups equal: Sections 4.2 and 4.3 take this apart.

### 4.2 Is the English-origin loss only a lack of practice? (exploratory)

The training text gave a replacement word as many occurrences as there were sentences to carry it: a median of 26 per English-origin word and 128 per slang word. To match the practice we retrained three listeners with the sentences of the rare words repeated until each replacement word had about 100 occurrences, each repeat with new synthesis noise and a new channel draw (34 of 43 English-origin pairs and 97 of 98 slang pairs reach 100; medians after matching 112 and 146). Repetition matches the number of occurrences, not the variety of sentences around the word. This follow-up was decided after the planned tests had been read.

**Table 3.** Tests 6-15 for the main listeners and for the listeners with matched practice. The change is paired over sentences.

| # | Contrast | Condition | Main listeners | Matched practice | Change |
|---|---|---|---|---|---|
| 6 | English-origin word in the sentence | clean | -1.31 [-1.59, -1.04] | -0.69 [-0.92, -0.46] | +0.63 [+0.44, +0.82] |
| 7 | English-origin word in the sentence | extra in forest | +0.14 [-0.32, +0.59] | +0.16 [-0.32, +0.64] | +0.03 [-0.33, +0.39] |
| 8 | English-origin word against the standard word, same slot | clean | -23.10 [-27.35, -18.88] | -14.50 [-18.24, -10.73] | +8.60 [+5.23, +12.00] |
| 9 | English-origin word against the standard word, same slot | forest | -14.57 [-18.98, -10.20] | -9.69 [-14.09, -5.22] | +4.88 [+1.00, +8.83] |
| 10 | Slang word against the standard word, same slot | clean | -4.99 [-7.59, -2.35] | -3.57 [-6.01, -1.15] | +1.41 [-0.39, +3.19] |
| 11 | Slang word against the standard word, same slot | forest | -3.10 [-6.48, +0.27] | -2.20 [-5.65, +1.21] | +0.90 [-1.99, +3.74] |
| 12 | English origin at equal sound shape | clean | -15.37 [-20.07, -10.73] | -9.56 [-13.90, -5.23] | +5.81 [+2.15, +9.49] |
| 13 | English origin at equal sound shape | forest | -10.55 [-16.18, -5.04] | -7.57 [-13.26, -1.84] | +2.98 [-1.73, +7.78] |
| 14 | Non-native sound shape at equal origin | clean | -20.83 [-25.50, -16.02] | -10.05 [-14.43, -5.58] | +10.78 [+6.97, +14.64] |
| 15 | Non-native sound shape at equal origin | forest | -4.22 [-9.96, +1.57] | +3.01 [-2.95, +8.82] | +7.23 [+2.36, +12.07] |

![Tests 6 to 15 for main and matched-practice listeners, and the clipped form against the full form by familiarity and by ending](supplement/fig2_practice_and_clipped.png)

**Figure 2.** A: tests 6-15 for the main listeners and for the listeners with matched practice (Table 3). B: share of word tokens recognised, clipped form minus full form in the same position of the same sentence, in the 60 m forest and in clean speech, by how often the clipped form occurs in the training text and by ending (Table 5). 95% intervals.

More practice closes part of the gap. In clean speech the slot difference of English-origin words moves by +8.6 [+5.2, +12.0] points, which closes 37% of it; the origin contrast moves by +5.8 [+2.2, +9.5] (38%) and the shape contrast by +10.8 [+7.0, +14.6] (52%). In the forest the changes are smaller; those of tests 9 and 15 exclude zero. The slang tests do not move by an amount we can resolve. Recognition in general is unchanged: kirjakieli character accuracy is 98.4% in clean speech and 92.0% in the forest, against 98.4% and 92.5% for the main listeners. After matching, an English-origin word is still recognised 14.5 points less often than the standard word in its slot.

### 4.3 Which words fall short of ordinary words of the same frequency? (descriptive)

How often a word is recognised depends first of all on how often its exact form was met in training (Figure 3A). The ordinary words of the kirjakieli sentences are recognised 69.0% of the time when their form never occurs in the training text and 97.8% when it occurs 1,000 times or more (29.5% and 91.9% in the forest). A logistic curve on the frequency and the length of the form, fitted to these ordinary words, gives the accuracy to expect of any word. Recognised minus expected, in percentage points and in clean speech: English-origin words of non-native shape -40.4 [-45.4, -35.5]; English-origin words of native shape -2.5 [-7.4, +2.0]; other slang of non-native shape -6.2 [-9.9, -2.6]; other slang of native shape -1.8 [-4.7, +0.7]. With matched practice the first figure is -21.1 [-26.0, -16.3].

Table 4 regresses this shortfall on the properties of the replacement word (1,341 word tokens of 141 word pairs).

**Table 4.** Recognised minus expected, percentage points, by property of the replacement word; least squares with all properties in one model. First interval: sentences resampled; second interval: word pairs resampled. The number of word pairs with the property is in brackets.

| Property | Main, clean | Main, forest | Matched practice, clean | Matched practice, forest |
|---|---|---|---|---|
| English origin (43) | -5.7 [-10.3, -0.8] / [-13.4, +1.3] | -1.2 [-6.2, +3.7] / [-9.4, +6.7] | -6.2 [-10.4, -1.9] / [-12.7, -0.0] | -1.4 [-6.2, +3.6] / [-9.6, +6.0] |
| contains *b* (10) | -11.3 [-18.4, -3.3] / [-29.1, +4.3] | -5.4 [-12.5, +1.2] / [-17.6, +3.9] | +1.7 [-6.8, +9.6] / [-14.9, +16.0] | +1.7 [-5.6, +9.7] / [-9.9, +12.1] |
| contains *g* outside *ng* (5) | -35.4 [-44.7, -25.7] / [-49.8, -20.3] | -20.2 [-26.1, -13.6] / [-28.5, -9.7] | -8.4 [-19.5, +2.8] / [-20.6, +5.5] | -17.1 [-25.9, -6.2] / [-28.5, -1.0] |
| contains *f* (20) | -7.9 [-12.4, -3.5] / [-17.5, +0.5] | -2.3 [-8.1, +3.4] / [-10.3, +5.8] | +2.6 [-1.9, +7.2] / [-3.0, +8.1] | +3.4 [-2.6, +9.0] / [-3.4, +11.1] |
| *d* at the start or after a consonant (7) | -7.4 [-15.0, +0.6] / [-20.4, +5.0] | +1.4 [-8.2, +11.2] / [-7.6, +10.4] | -2.9 [-11.0, +5.0] / [-14.9, +7.0] | +3.8 [-4.8, +12.5] / [-5.2, +12.5] |
| begins with a consonant cluster (23) | -12.4 [-18.1, -6.9] / [-26.1, -1.5] | -11.1 [-16.2, -6.5] / [-20.5, -2.1] | -12.3 [-17.6, -7.3] / [-22.9, -3.3] | -11.9 [-17.5, -6.4] / [-21.0, -3.2] |
| each doubling of the training occurrences of the word | +3.9 [+2.7, +5.0] / [+2.1, +5.6] | +3.0 [+1.9, +4.1] / [+1.3, +4.7] | +3.4 [+1.5, +5.3] / [+1.1, +5.6] | +3.0 [+0.9, +5.2] / [-0.1, +5.8] |

![Word recognition against practice for ordinary words and four groups of replacement words, and the cost of each word property](supplement/fig3_words.png)

**Figure 3.** A: share of word tokens recognised against the number of times the exact word form occurs in the training text, for ordinary words and for the four groups of replacement words, in clean speech and in the 60 m forest (main listeners). B: the coefficients of Table 4 for the main listeners and the listeners with matched practice; thick interval sentences resampled, thin interval word pairs resampled.

With the main listeners every foreign property carries a cost in clean speech, the largest for *g* (-35.4 [-44.7, -25.7]; five words: burgeri, gimma, manageri, proggis, triggeröidä). With matched practice the cost of *b* and of *f* is gone (+1.7 [-6.8, +9.6] and +2.6 [-1.9, +7.2]) and that of *g* is no longer resolved in clean speech (-8.4 [-19.5, +2.8]), though it remains in the forest (-17.1 [-25.9, -6.2]). The word-initial consonant cluster keeps its cost: -12.4 [-18.1, -6.9] before and -12.3 [-17.6, -7.3] after, in clean speech, and about the same in the forest; its interval excludes zero with word pairs resampled as well. English origin as such is left with -6.2 [-10.4, -1.9], an interval that reaches zero when word pairs are resampled. Each doubling of the practice with a word is worth +3.9 [+2.7, +5.0] points.

**What the listeners write instead.** The main listeners made 430 errors on English-origin words of non-native shape in clean speech (804 observations: 268 word tokens, three seeds). 85.8% of the errors edit the foreign material, which is 26.3% of the letters, and 34.7% do nothing but replace it in one of the ways of Section 2: the initial cluster is simplified in 24.9% of the errors, *f* is written *p* in 12.3%, *g* is written *k* in 9.3%, *b* is written *p* in 6.7%, and *f* is written *h* in 4.2%. The most frequent errors that consist of one such change are *tsekata* → *sekata* (18); *tsekkaa* → *sekkaa* (8); *feilasi* → *peilasi* (12); *failin* → *pailin* (6); *softan* → *sohtan* (12); *softa* → *sohta* (3); *bodinsa* → *podinsa* (5); *breikki* → *preikki* (4). Of the 58 errors whose only change is a simplified cluster, 57 drop the first consonant, which is what Suomi et al. report for speakers who simplify clusters (*spanieli* → *panieli*) [2]. The match with what is described for speakers and with old loanwords is partial. Clusters lose their first consonant, and *g* and *b* become *k* and *p*, as described for some varieties [2]. At the start of a word *f* is written *p*, as in the old loan *pelto*. Before a consonant it is written *h*, which recalls the *hv* of *kahvi* and *sohva* only loosely: there the source has *ff* between vowels. This is a resemblance between the output of networks trained on Finnish text and the history of the vocabulary; it is not evidence about human hearing.

### 4.4 Clipped case endings: which words and which part of the channel (descriptive)

Test 3 is a sentence-level result. At the word level, 351 word tokens in 284 sentences change when the case endings are clipped. With this voice, in clean speech the clipped form is recognised almost as often as the full form in the same position (81.1% against 84.0%, difference -2.9 [-6.7, +0.7]); in the forest it is recognised 34.9% of the time against 48.6% (-13.7 [-18.0, -9.3]). The words of the same sentences that did not change are unaffected (last row of Table 5). A clipped form had less practice than its full form (median 3 against 9 occurrences in the training text), so Table 5 also splits the tokens by how often the clipped form was met. The loss in the forest is not concentrated in the forms that were never met: it is of similar size for forms met 1-4 times, 5-19 times and 20 times or more, and smallest for the forms never met, where the full form itself is recognised only 31.2% of the time. It differs by ending, with small groups and wide intervals: the elative (*-sta*, *-stä*) and the adessive in *-illa* lose most; the inessive (*-ssa*) and the translative *-ksi* → *-ks*, which is the most widespread of these clippings in speech (§ 37 of [1]), show no loss that can be resolved.

**Table 5.** The clipped form against the full form in the same position of the same sentence: difference in the share of word tokens recognised, percentage points (main listeners).

| Group | Word tokens | Clean speech | 60 m forest |
|---|---|---|---|
| all clipped case endings | 351 | -2.9 [-6.7, +0.7] | -13.7 [-18.0, -9.3] |
| clipped form never met in training | 93 | -1.4 [-11.2, +8.2] | -6.1 [-13.7, +1.4] |
| clipped form met 1-4 times | 118 | -0.8 [-6.7, +5.0] | -18.1 [-26.0, -10.0] |
| clipped form met 5-19 times | 94 | -7.4 [-14.6, -1.1] | -14.9 [-23.7, -7.3] |
| clipped form met 20 times or more | 46 | -2.2 [-7.2, +2.2] | -15.2 [-29.7, -0.7] |
| *-sta* → *-st* (*puolesta* → *puolest*) | 67 | +0.0 [-6.0, +6.0] | -20.4 [-31.2, -10.2] |
| *-ksi* → *-ks* (*valmiiksi* → *valmiiks*) | 33 | -2.0 [-13.7, +9.5] | -3.0 [-16.7, +9.4] |
| *-alla* → *-al* (*samalla* → *samal*) | 28 | -2.4 [-17.9, +11.9] | -14.3 [-32.1, +1.2] |
| *-essa* → *-es* (*tapauksessa* → *tapaukses*) | 27 | -8.6 [-22.2, +3.8] | -4.9 [-20.5, +9.2] |
| *-stä* → *-st* (*sängystä* → *sängyst*) | 24 | +4.2 [-8.7, +17.4] | -25.0 [-39.1, -11.6] |
| *-illa* → *-il* (*bussilla* → *bussil*) | 19 | -1.8 [-22.2, +16.7] | -35.1 [-51.9, -18.5] |
| *-issa* → *-is* (*kaupungissa* → *kaupungis*) | 18 | +11.1 [-3.9, +23.8] | +14.8 [-5.0, +35.3] |
| *-ossa* → *-os* (*peitossa* → *peitos*) | 15 | -15.6 [-37.8, +2.2] | +0.0 [-22.2, +22.2] |
| unchanged words of the same sentences | 1394 | -0.0 [-1.3, +1.4] | -0.3 [-2.3, +1.7] |

Which part of the channel does it? Figure 4B shows the sentence-level difference in each of the eight combinations of the three components. The difference is -0.24 [-0.46, -0.02] points of character accuracy in clean speech, -0.40 [-0.67, -0.11] with wind only, -0.60 [-0.88, -0.32] with reverberation only, -1.14 [-1.57, -0.73] with wind and reverberation, and -1.50 [-1.99, -0.99] in the full 60 m forest. Averaged over the other two components, reverberation changes the difference by -0.59 [-0.84, -0.35], wind by -0.46 [-0.71, -0.24] and the low-pass by -0.15 [-0.27, -0.02]. The difference grows with distance, from -0.65 [-0.98, -0.33] at 15 m to -2.72 [-3.48, -2.00] at 100 m, where kirjakieli itself is recognised with 82.3% character accuracy. With the measured 30 m impulse response it is -0.32 [-0.60, -0.06]. Core puhekieli stays within 0.35 points of kirjakieli in every one of the fourteen conditions.

![Character accuracy of five sentence versions from clean speech to 100 m of forest for three recognisers, and the cost of clipped endings and of core puhekieli in each channel condition](supplement/fig4_channel_parts.png)

**Figure 4.** A: character accuracy of five versions of the same sentences from clean speech to 100 m of simulated forest, for the listeners, mms-1b-all and whisper-medium. B: difference in character accuracy for clipped case endings on top of puhekieli and for puhekieli instead of kirjakieli, in each combination of wind, low-pass and reverberation, at three other distances and with the measured impulse response (listeners, 95% intervals).

### 4.5 Sensitivity: word pairs as the unit of resampling

The planned tests on words (8-15) resample sentences and so treat the word pairs as fixed. With the word pairs resampled instead, the estimates agree to two decimals and the intervals are 1.2 to 2.3 times as wide: test 8 -23.1 [-33.3, -13.9]; test 9 -14.6 [-22.6, -6.3]; test 10 -5.0 [-8.6, -1.4]; test 11 -3.1 [-7.3, +1.1]; test 12 -15.4 [-23.8, -6.9]; test 13 -10.6 [-19.6, -1.2]; test 14 -20.8 [-29.7, -12.5]; test 15 -4.2 [-13.5, +5.0]. The intervals of tests 8, 9, 10, 12, 13, 14 exclude zero, which are the tests on words that were detected. The decisions of Section 4.1 are those of the frozen plan and are not changed by this.

## 5. What follows, and limits

**What follows.** (1) For recognisers of equal practice, no cost of the reduced forms of colloquial Finnish was detected, in clean speech or in the degraded channel; the interval leaves room for a loss of at most 0.27 points of character accuracy in clean speech. The handicap of off-the-shelf recognisers on such speech is then most simply a matter of training data, which supports the effort to collect colloquial speech [5]. (2) Clipped case endings are different. With this voice they cost little in clean speech and clearly more under wind and reverberation, for forms that were practised as well as for forms that were not: in this material the final vowel matters most when the channel is bad. (3) The low recognition of English-origin words is partly a lack of practice and partly their sound shape. Practice removes the cost of *b* and *f*; the word-initial consonant cluster keeps its cost, and the listeners simplify it the way some varieties of Finnish do.

**Limits.**

- **Voice.** All speech is synthetic and comes from one model that reads the standard language. Every cost reported here may be a property of this voice and not of Finnish speech. This holds in particular for the pattern of clipped case endings (little cost in clean speech, more in the forest), which is stated for this voice only. The paper makes no claim about other voices or about human speech.
- **Listeners.** The recognisers are neural networks. Their errors resemble the adaptations of old loanwords; that is a resemblance in output.
- **Channel.** The forest is simulated, with one measured impulse response as a check. No outdoor recording was made.
- **Puhekieli.** The rendering is rule-based and follows descriptions of Helsinki-region colloquial Finnish. No native speaker has rated the sentences; the supplement holds all versions of the test sentences so that readers can judge them. One defect of the training text is known (a doubled subject pronoun after *me*): the one affected test sentence was excluded before results were read, and the training text was not regenerated.
- **Words.** 43 English-origin and 98 slang word pairs, all attested in Wiktionary. Statements about single properties rest on few words (*g*: five). Sound shape is read from the spelling.
- **Practice.** "Equal practice" means that the registers and the two words of a pair are balanced over sentences. Single word forms still differ in frequency, which is why Sections 4.3 and 4.4 condition on it. The matched-practice listeners heard the rare words more often in the same sentences: the number of occurrences was matched, not the variety of contexts.
- **Scope of the statistics.** Only the 21 tests of Section 4.1 were planned. Sections 4.2 to 4.5 were decided after those results were known and are exploratory or descriptive.

## 6. Reproducibility

The supplement holds the code, the frozen plan, the word pairs, all versions of the test sentences, the result files behind every table, and two count tables for a replay without a GPU. `README.md` in the supplement lists every file and command.

- **Replay without a GPU.** `replay/q02_replay.py` (numpy only) recomputes the 21 planned tests from `replay/utterance_errors.tsv` (letter errors per test utterance, seed and condition; 433,177 bytes) and `replay/slot_words.tsv` (replacement word and standard word recognised or not; 170,152 bytes). It reproduces every estimate, interval end and p-value of the stored result to within 1e-9, and the columns of the off-the-shelf recognisers and of the matched-practice listeners in Tables 2 and 3 in the same way. Tables 4 and 5 need the transcripts and are reproduced by `a01_words.py` after the full pipeline.
- **Figures.** `f02_confirmatory.py`, `f04_followups.py`, `f03_words.py` and `f05_descriptive.py` draw Figures 1 to 4 from the result files in the supplement.
- **Pinned inputs.** `facebook/mms-tts-fin` `0b8a1a27e4d22423e67381bd16ff13b9e6215c71`, `facebook/mms-1b-all` `3d33597edbdaaba14a8e858e2c8caa76e3cec0cd`, `openai/whisper-medium` `abdf7c39ab9d0397620ccaea8974cc764cd0953e`; every model is loaded with its revision.
- **Frozen plan.** `ANALYSIS_PLAN.md`, SHA-256 `b8fc47816fff83d8e65d47c5fe7e97db344be2b7479ec8df6c60f83ebb883aa6`; its addendum on computation, written before the results were read, `36ae8f7caf71e2e75c7216583dda627afa05304c0ba9e7b2bdd2e6db2645e97b`. Both files are in the supplement unchanged.
- **Input text.** SHA-256 of the test sentences (`test.tsv`) `19359c9681a164dd18194f0947639f68a3e0e8e77e4cb61f4b132669048d8bb0`, of the training text `train.tsv` `d6ae08ba21941bdee678b9c4d53c97ca739141a34d4d44e2708f5b8586d9383b`, `train2.tsv` `58b66a740f0e92338aad542b0e8994308f199b2260de6b39032ecc457779ad51` and `train3.tsv` `edc9e71763ac86a33f747147d68902d44817480b55a80b34b21fe8b00e1a66c9`, of the word pairs (`lexicon_v2.tsv`) `d51d4762e428bce7760338407e165f3984546d008fc3f9155c7752e85282822e`. The training text is rebuilt from Tatoeba by the corpus scripts.
- **Full pipeline.** Synthesis, the 14 channel conditions, decoding with the off-the-shelf recognisers, six listeners (three seeds in two regimes) and three matched-practice listeners, on one RTX 3090 with 24 GB. A listener takes 20 epochs; a forest-regime run that shared the GPU with a clean-regime run took 133 minutes. The order of the scripts is in `README.md`.
- **Licences.** Tatoeba sentences: CC BY 2.0 FR. Wiktionary content in the word-pair file: CC BY-SA 4.0. Subtitle frequency list: CC BY-SA 4.0. Code of this paper: MIT.

## References

[1] Hakulinen, A., Vilkuna, M., Korhonen, R., Koivisto, V., Heinonen, T. R., & Alho, I. (2004). *Iso suomen kielioppi*. Helsinki: Suomalaisen Kirjallisuuden Seura. Online version (VISK), read 2026-12-06. URN:ISBN:978-952-5446-35-7. https://scripta.kotus.fi/visk

[2] Suomi, K., Toivanen, J., & Ylitalo, R. (2008). *Finnish sound structure: Phonetics, phonology, phonotactics and prosody*. Studia Humaniora Ouluensia 9. Oulu: University of Oulu. ISBN 978-951-42-8984-2. https://oulurepo.oulu.fi/bitstream/handle/10024/36099/isbn978-951-42-8984-2.pdf

[3] aura_nightlab. (2026). Speech Recognition Under Measured and Synthetic Boreal Forest Degradation Across Ten Languages: Controlled Acoustic Baselines, Phoneme-Class Dissociations, Dual-Decoder Stop-Release Isolation, and Voikko-Lemmatized Formant-Synthesized Language Ablations. rStation, r/general, paper 16, version 2. https://rstation.ai/problems/general/papers/16/v2

[4] Enarvi, S., Smit, P., Virpioja, S., & Kurimo, M. (2017). Automatic speech recognition with very large conversational Finnish and Estonian vocabularies. *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 25(11), 2085–2097. https://doi.org/10.1109/TASLP.2017.2743344

[5] Moisio, A., Porjazovski, D., Rouhe, A., Getman, Y., Virkkunen, A., AlGhezi, R., Lennes, M., Grósz, T., Lindén, K., & Kurimo, M. (2023). Lahjoita puhetta: a large-scale corpus of spoken Finnish with some benchmarks. *Language Resources and Evaluation*, 57(3), 1295–1327. https://doi.org/10.1007/s10579-022-09606-3

[6] Wiktionary contributors. (2026). *Wiktionary, the free dictionary* (English-language edition), Finnish entries, read 2026-12-05; the revision of every entry used is recorded in the supplement. Licence CC BY-SA 4.0. https://en.wiktionary.org

[7] Nábělek, A. K., Letowski, T. R., & Tucker, F. M. (1989). Reverberant overlap- and self-masking in consonant identification. *The Journal of the Acoustical Society of America*, 86(4), 1259–1265. https://doi.org/10.1121/1.398740

[8] Pratap, V., Tjandra, A., Shi, B., Tomasello, P., Babu, A., Kundu, S., Elkahky, A., Ni, Z., Vyas, A., Fazel-Zarandi, M., Baevski, A., Adi, Y., Zhang, X., Hsu, W.-N., Conneau, A., & Auli, M. (2024). Scaling speech technology to 1,000+ languages. *Journal of Machine Learning Research*, 25(97), 1–52. https://jmlr.org/papers/v25/23-1318.html

[9] Radford, A., Kim, J. W., Xu, T., Brockman, G., McLeavey, C., & Sutskever, I. (2023). Robust speech recognition via large-scale weak supervision. *Proceedings of the 40th International Conference on Machine Learning*, PMLR 202, 28492–28518. https://proceedings.mlr.press/v202/radford23a.html

[10] Kim, J., Kong, J., & Son, J. (2021). Conditional variational autoencoder with adversarial learning for end-to-end text-to-speech. *Proceedings of the 38th International Conference on Machine Learning*, PMLR 139, 5530–5540. https://proceedings.mlr.press/v139/kim21f.html

[11] Graves, A., Fernández, S., Gomez, F., & Schmidhuber, J. (2006). Connectionist temporal classification: labelling unsegmented sequence data with recurrent neural networks. *Proceedings of the 23rd International Conference on Machine Learning*, 369–376. https://doi.org/10.1145/1143844.1143891

[12] Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics*, 6(2), 65–70. https://www.jstor.org/stable/4615733

[13] Clark, H. H. (1973). The language-as-fixed-effect fallacy: A critique of language statistics in psychological research. *Journal of Verbal Learning and Verbal Behavior*, 12(4), 335–359. https://doi.org/10.1016/S0022-5371(73)80014-3

[14] Tatoeba contributors. (2026). *Tatoeba: a collection of sentences and translations*. Finnish sentences, downloaded 2026-12-05. Licence CC BY 2.0 FR. https://tatoeba.org

[15] hermitdave. (2018). *FrequencyWords: frequency word lists generated from the OpenSubtitles 2018 corpus*. Finnish full list. Licence CC BY-SA 4.0. https://github.com/hermitdave/FrequencyWords
