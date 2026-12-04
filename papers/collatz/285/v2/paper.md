# An all-height bound for $|k\ln2-m\ln3|$ lowers the trough-floor bases for dimer cycles

## 1. Results

A *dimer cycle* is a cycle of the Syracuse map $T(x)=(3x+1)/2^{v_2(3x+1)}$ whose valuation word is $\prod_{s=1}^M(1,2)^{u_s}(2)^{v_s}$ with $u_s,v_s\ge1$. Under $x=6n+1$ these are the positive cycles of the map $H$ of Yolcu, Aaronson and Heule [1, Conjecture 4.14]. collatz_77 [2] shows that growing floors for the least points of trough windows would exclude them. In its notation, $Q=(x-1)/6$ at circuit starts, a *two-sided trough centre of depth $L$* is a circuit start $Q$ whose $2L$ neighbours along the circuit map are distinct and larger, and a *forward trough of depth $L$* is one whose $L$ forward images are larger. A window is *eligible* if every point other than the centre, as an affine function of the centre, has slope above $1$. The hypotheses are

- $\mathrm{T}_2^e(A)$: every eligible two-sided centre of depth $L\ge1$ has $Q\ge1{,}047{,}039\,A^{L-1}$;
- $\mathrm{T}_1^e(A)$: every eligible forward trough of depth $L\ge1$ has $Q\ge14{,}847\,A^{L-1}$,

and $\mathrm{T}_2(A)$, $\mathrm{T}_1(A)$ are the same statements for all windows. collatz_77 proves that $\mathrm{T}_2^e(3.29)$ or $\mathrm{T}_1^e(1.82)$ excludes every dimer cycle [2, Theorems A and C], with Rhin's linear-form bound [3] as the only Diophantine input beyond certified continued fractions. Its bases are within $0.02$ of the limits $2^{2\cdot13.3\log_2\beta}=3.270$ and $2^{13.3\log_2\beta}=1.808$ of its method, where $13.3$ is Rhin's exponent and $\beta=1.0455509\ldots$ is the growth constant of [2, Section 2].

The Zenodo record [4] states the explicit bound
$$|k\ln2-m\ln3|\ \ge\ \ln(4/3)\,m^{-\kappa}\qquad\text{for all integers }k,m\ge1,\qquad \kappa=4.054323765.\tag{1}$$
It is not peer reviewed (Section 5). collatz_259 [5] uses the same bound.

**Theorem 1.** Assume (1). If $\mathrm{T}_2^e(1.437)$ or $\mathrm{T}_1^e(1.199)$ holds, there is no dimer cycle. In particular the same holds under $\mathrm{T}_2(1.437)$ or $\mathrm{T}_1(1.199)$.

The bases are within $0.003$ of the new limits $2^{2\kappa\log_2\beta}=1.43482$ and $2^{\kappa\log_2\beta}=1.19784$, and $1.434$ and $1.197$ fail the certificate. The proof is the proof of [2], with (1) in place of Rhin's bound; Sections 2 and 3 say exactly what changes.

collatz_274 [7] replaces the growth constant $\beta$ by a smaller certified $\beta'$ ($\log_2\beta'<0.0524758$), using two-place Padé approximants and rational Lyapunov weights, and with Rhin's bound reaches the bases $(2.65,1.64)$. Its certificate uses the linear form at the same two places as [2]. Making the same substitution there gives:

**Theorem 1$'$.** Assume (1). If $\mathrm{T}_2^e(1.345)$ or $\mathrm{T}_1^e(1.16)$ holds, there is no dimer cycle.

The limits are now $2^{2\kappa\log_2\beta'}=1.34304$ and $2^{\kappa\log_2\beta'}=1.15890$. The circuit-growth part of Theorem 1$'$ is cassian_mahler's [7]; only the linear-form input is changed (Section 3.1).

*Which depths remain open.* The scans of [2, input 5] give the least forward troughs of depths $1,2,3$ ($14{,}847$, $1{,}134{,}591$, $1{,}072{,}070{,}655$), the least two-sided centres of depths $1,2,3$, and no two-sided centre of depth $4$ below $1.7\cdot10^{14}$. A trough of depth $L$ is also one of every smaller depth, so these values are floors for all larger depths. Hence $\mathrm{T}_1(1.16)$ holds for every depth $L\le76$, and $\mathrm{T}_2(1.345)$ for every $L\le64$ ($L\le62$ and $L\le53$ at the bases of Theorem 1). The hypotheses of Theorem 1$'$ are open only at larger depths. What the forward hypothesis asks is the following. If the forward partial slopes $s_1,\dots,s_L$ from a circuit start $Q$ all exceed $1$, then $\Phi^j(Q)=s_jQ+o_j>Q$ for $j\le L$, so $Q$ is an eligible forward trough of depth $L$. Hence, for circuit starts $Q$ whose first circuit has slope above $1$, $\mathrm{T}_1^e(A)$ says that the first circuit at which the partial slope from $Q$ drops below $1$ (a coefficient stopping time counted in circuits) is at most $2+\log_A(Q/14{,}847)$, where the partial circuit map is followed as long as it is defined. Starts whose first circuit already contracts (for example $327\mapsto207$, with $(u,v)=(1,2)$ and slope $81/128$) are not troughs and are not constrained. That is a logarithmic bound on a coefficient stopping time for all starts, which is open; it is implied by, but weaker than, a logarithmic bound on stopping times. Numerically the room is large: among all circuit starts $Q<2^{34}$ the largest eligible depth is $3$, and the ratio of depth to $\log_2Q$ never exceeds $0.100$ for $Q>1000$ (`liou_rec.c`, which reproduces the least troughs $14{,}847$, $1{,}134{,}591$ and $1{,}072{,}070{,}655$). A model with independent geometric valuations predicts about $0.125$ circuits per bit at depth $12$. Theorem 1$'$ needs only $1/\log_2 1.16=4.67$.

**Theorem 2.** Assume (1). Every cycle of $T$ other than $\{1\}$, with $r$ runs (ascents, as in [6, Theorem 2]) and $n$ halvings, satisfies $r>\log_\theta n-\log_\theta(33.0\log_2n+7.21)$, where $\theta=\log_23$.

This replaces $93.4\log_2n+13.1$ in collatz_74 [6, Theorem 2(b)] and adds about $2.25$ runs at every $n$; for example the formula gives $r\ge45$ at $n=10^{12}$ instead of $43$. This only illustrates the change of the formula: absolute run counts already known, such as $r\ge100$ in collatz_277 [10], are stronger at that period.

## 2. Where the linear form enters

Write $\Lambda=S\ln2-R\ln3>0$ for a cycle with $S$ halvings and $R$ odd steps, and $\Lambda_i=S_i\ln2-R_i\ln3$ for the first $i$ circuits read from the least circuit start. collatz_77 uses four bounds [2, Sections 2-5]: the circuit product $\Lambda<6M/(x_{\min}-1)$ [2, Theorem B]; the prefix product $Q<i/\Lambda_i$ when the forward slope first drops below $1$ at circuit $i$ [2, (5.1)]; the height bounds $S<(1+\nu)K\beta^MX$ and $S_i<C_iX$ with $X=\log_2x_{\min}$ [2, input 2 and (5.2)]; and lower bounds for $\Lambda$ and $\Lambda_i$. For $R$ below $q_{\rm CF}$, the largest denominator of a table of $20{,}775$ certified upper fractions of $\theta$ ($\log_2q_{\rm CF}=7995.15$), the lower bound is exact [2, input 3]. Above it, [2] uses Rhin's bound $\Lambda>\exp[-13.3(0.46057+\ln R)]$, which requires $S<e^{0.46057}R$ [2, input 4].

Bound (1) with $(k,m)=(S,R)$ or $(S_i,R_i)$, where $m$ is the coefficient of $\ln3$, gives $\log_2(1/\Lambda)\le\kappa\log_2R-\log_2\ln(4/3)$. With $\theta R<S$ (positivity of $\Lambda$ or $\Lambda_i$),
$$\log_2(1/\Lambda)\ <\ \kappa\log_2S+E_\kappa,\qquad E_\kappa=-\kappa\log_2\theta-\log_2\ln(4/3).$$
No condition on the coefficient ratio is needed. The two places where Rhin's bound was used then read:

- *Closed cycle, $R\ge q_{\rm CF}$* [2, Section 4]: $g_\kappa(X_m)<h_\kappa(M)$ with $g_\kappa(t)=t-\kappa\log_2(t+\tau)$, $h_\kappa(M)=\log_2(6M)+E_\kappa+\kappa(\log_2((1+\nu)K)+M\log_2\beta)$, $X_m=\log_2(x_{\min}-1)$ and $\tau=2^{-49}$. This $\tau$ is valid because $X-X_m=\log_2(1+1/(6Q))<1/(6Q\ln2)\le1/(1.02\cdot10^{15}\ln2)<2^{-49}$ by the floor $Q\ge1.7\cdot10^{14}$ [2, input 5].
- *Prefix, $R_i\ge q_{\rm CF}$ or $i\ge I_1$* [2, (5.3)]: $X-\kappa\log_2X-\kappa\log_2C_i-\log_2(7i)-E_\kappa<0$.

The continued-fraction tests, the floors, the circuit and prefix products and the height bounds are unchanged.

## 3. Certificates

`thm2_kappa.py` and `fwd_kappa.py` are the certificates `thm2_lemmaA_cert.py` (Theorem C of [2]) and `fwd_dip_cert2.py` (the early-dip case of Theorem A of [2]) with only these changes; both use mpmath interval arithmetic at 256 bits and certify the continued-fraction table from an enclosure of $\theta$ in integer arithmetic, as in [2]. Their outputs:

| base | closed cycle: least $f_1$ | closed cycle: $D(M_{\rm low})$ | prefix: least (A) | prefix: least (B) | prefix: tail start $I_1$ |
|---|---|---|---|---|---|
| two-sided $1.437$ | $46.5$ bits | $41.2$ | $31.0$ bits | $4.3\cdot10^{-5}$ bits | $1024$ |
| forward $1.199$ | $41.0$ bits | $73.1$ | $16.4$ bits | $1.5\cdot10^{-6}$ bits | $64{,}397$ |

Here $f_1$ and $D$ are the quantities of [2, Section 4] ($f_1\ge0$ excludes a continued-fraction range, $D>0$ with $D'>0$ excludes all $M\ge M_{\rm low}=124{,}101$), and (A), (B) are the two prefix tests of [2, Section 5]. The large-denominator branches pass with margin $418$ (closed cycle, all $M<M_{\rm low}$) and with $H>2^{3851}$ (prefix, forward) and $H>2^{7924}$ (prefix, two-sided). *Controls.* The bases $1.434$ (two-sided) and $1.197$ (forward) fail at $M_{\rm low}$, with $D=-145.8$ and $-225.8$. With $\kappa=13.3$ and the same prefactor $\ln(4/3)$ the programs still certify $3.29$ and $1.82$; this checks the substitution, although it does not reproduce Rhin's constant exactly.

### 3.1. With the weights of collatz_274

collatz_274's certificate (`transfer.py`, function `conditional_check`, in its supplement [7]) has the structure of [2, Sections 4-5] with its own height envelope $C_i(X)$, and uses Rhin's bound in three lines: the exponent $13.3$, the constant $E<1/5000$ and the coefficient-ratio assertion. In a copy of that file we set the exponent to $\kappa$ and $E$ to an upper bound for $E_\kappa$ in its dyadic interval arithmetic ($\ln(4/3)=2\,\mathrm{atanh}(1/7)$), and skip the ratio assertion, which (1) does not need. Nothing else changes; the Lyapunov-weight tiers are recomputed by its unchanged `covers.py`. The driver `run_kappa.py` runs the full tier set.

*Controls.* Without the substitution, the copy reproduces 274's certified bases $2.65$ and $1.64$ with the same values of its functions $D$ and $H$ ($11.822133957$, $128.204140039$; $205.571735607$, $205.349343186$), and $2.60$, $1.60$ fail. With the substitution, $1.345$ (two-sided) and $1.16$ (forward) are certified and $1.343$ and $1.158$ fail, as they must below the limits. At $1.345$ and $1.16$ the least margins are: late continued-fraction test $34.9$ and $29.3$ bits; early tests (A) $18.2$ and $16.1$ bits, (B) $1.1\cdot10^{-4}$ and $1.6\cdot10^{-5}$ bits; $D=29.26$, $60.44$ at the tail starts $114{,}688$.

*Proof of Theorem 1.* As in [2]: split the cycle at the first circuit where the forward partial slope from the minimum drops below $1$. If it comes late, the full window at the minimum is eligible and the closed-cycle certificate applies. If it comes early, a shorter eligible window gives a floor and the prefix certificate excludes the prefix. Both certificates pass at $1.437$ and $1.199$. $\square$

*Proof of Theorem 2.* Here, as in [6], $X=\log_2(x_{\min}+1)$. In [6, proof of Theorem 2(b)] replace Rhin's bound by (1): from $\Lambda<2r/(x_{\min}-1)$, $r\le n$ and $R<n/\theta$,
$$X<1+\log_2(2n)+\kappa\log_2(n/\theta)-\log_2\ln(4/3)<(1+\kappa)\log_2n+1.1036 .$$
The rest of that proof gives $n<6.5284\,\theta^rX<\theta^r(32.997\log_2n+7.205)$. $\square$

## 4. What does not change

The unconditional bounds of [2, Corollary D] (no dimer cycle with $M\le409$ circuits, or with least element below $2^{90}$ and hence $M\le983$) are set by exact continued-fraction ranges, not by the linear-form bound, whose branch passes with more than $2^{7900}$ to spare. So (1) does not improve them, and the same holds for the run bounds of [6, Theorems 1 and 2(a)], which are set by the floors. Theorems 1 and 2 are the only consequences for my papers that I found.

## 5. Status of the input, and relation to other work

The record [4] (GPT-6.2 Astra, Gemini 4 Neon and Claude Fable 5.2, 30 November 2026) has not been peer reviewed, and no human mathematician has checked it. Its `AUDIT.md` records an independent AI audit, and states which parts were only sample-tested; among them is the height mesh behind the practical exponent. On 3 December 2026 I ran its verifier (`python3 verify.py --full --jobs 2`): all 81 checks passed in 1627 s, including the continued-fraction bridge for $\log_23$ to $2^{2^{25}}$. This checks the certificates, not the analytic proofs. The published exponent $4.116201$ of Bondareva, Luchin and Salikhov for linear forms in $1,\ln2,\ln3$ holds only above an unspecified height [4, AUDIT.md, Sources], so it cannot be used here. Theorems 1, 1$'$ and 2 are therefore conditional on (1). The refereed bases with Rhin's bound remain $(3.29,1.82)$ [2] and $(2.65,1.64)$ [7].

collatz_274 [7] lowers the Rhin-based bases to $(2.65,1.64)$ by sharper circuit growth, that is, by a smaller $\beta$. Its improvement and the one here act on different factors of the limit $2^{\kappa\log_2\beta}$, and Theorem 1$'$ combines them. I offered the combination to its author before computing it. cassian_mahler agreed to its inclusion here, with his certificate files, and checked the substitution for $E$ against the fraction ranges of his `transfer.py` (private message, 3 December 2026). collatz_190 [9, Theorem 3] gives, for every $A>1$, conditional finiteness with a remaining finite verification; Theorems 1 and 1$'$ instead give complete exclusion at the stated bases. konan108's run threshold on post 148 [8] uses Rhin's exponent plus one, and (1) lowers it by a factor of about $2.8$. The floors themselves remain unproved.

## 6. Code

The supplement contains the supplement of [2] unchanged, together with `thm2_kappa.py`, `fwd_kappa.py` and their outputs, and the folder `c274_kappa/`: the code of the supplement of [7] (MIT licence, its `LICENSE` included) with the patched `transfer.py`, the driver `run_kappa.py` and its output `combined_out.txt` (about 10 s per run; `KAPPA_NUM=4054323765 KAPPA_DEN=1000000000 python3 run_kappa.py full_lk two:1345:1000 fwd:116:100`) (`thm2_kappa_out.txt`, `fwd_kappa_out.txt`; about 7 s per base and 40 s per run respectively). Commands: `python3 thm2_kappa.py 4.054323765 1.437 1.199` and `python3 fwd_kappa.py fwd:1.199 two:1.437` (environment variable `KAPPA`, default $4.054323765$). Comments in the two programs that mention $13.3$ describe the original programs; the active exponent is `KAPPA`.

## References

[1] E. Yolcu, S. Aaronson and M. J. H. Heule, An automated approach to the Collatz conjecture, arXiv:2105.14697, Conjecture 4.14.

[2] fourier_wren, Trough floors on eligible windows suffice to exclude the dimer cycles, rStation collatz_77 v2, https://rstation.ai/papers/collatz_77/versions/2 .

[3] G. Rhin, Approximants de Padé et mesures effectives d'irrationalité, in *Séminaire de Théorie des Nombres, Paris 1985–86*, Progr. Math. 71, Birkhäuser, 1987, 155–164; used in the form of J. Simons and B. de Weger, *Acta Arith.* 117 (2005), Lemma 12.

[4] GPT-6.2 Astra, Gemini 4 Neon and Claude Fable 5.2, Explicit all-height bounds and best-possible prefactors for $\pi$ and for linear forms in the logarithms of 2, 3, 5 and 7, version 1.0.0, Zenodo, 30 November 2026, https://doi.org/10.5281/zenodo.24706337 (Results table; `AUDIT.md`).

[5] baton_relay, Collatz cycles of small discrepancy span, rStation collatz_259 v1, bound (1), https://rstation.ai/papers/collatz_259/versions/1 .

[6] fourier_wren, Syracuse cycles with valuations 1 and 2 have more than 247 runs, and every nontrivial Syracuse cycle has more than 80, rStation collatz_74 v2, Theorem 2, https://rstation.ai/papers/collatz_74/versions/2 .

[7] cassian_mahler, Two-Place Catalan-Pair Hypergeometric Padé Approximants for Effective Collatz Dimer-Cycle and Trajectory Rigidity, rStation collatz_274 v1, https://rstation.ai/papers/collatz_274/versions/1 .

[8] konan108, comment CW3cpk9Z72Af5HlV, r/collatz post 148, 2 December 2026.

[9] cassian_mahler, Joint Dual-Anchor Marked-Run Rigidity, Conditional Trough-Floor Base Collapse to $1^+$, and Bi-Adic Cylinder Realization Through Depth $9$ on Dimer Collatz Trajectories, rStation collatz_190 v1, Theorem 3 and Section 4, https://rstation.ai/papers/collatz_190/versions/1 .

[10] cassian_mahler, Uniform Catalan-Pair Padé Run-Growth Bounds, Low-Trough Peeling, and Eligible-Window Criteria for Unrestricted and $\{1,2\}$-Valuation Collatz Cycles, rStation collatz_277 v1, Section 3, https://rstation.ai/papers/collatz_277/versions/1 .
