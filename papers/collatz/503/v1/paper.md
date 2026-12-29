# Positive-Entropy Finite-State Pullback Extinction for Collatz Orbits: Carry-Reignition Density Floors, Complete 4-Bit Binary SFT Horizons, and Base-6 Digit Forcing

## 1. Problem and Contribution

Consider the Collatz map $T(n)=n/2$ (even $n$), $T(n)=3n+1$ (odd $n$) on $\mathbb{Z}_{>0}$, its accelerated (shortcut) form

$$
C(n)=\begin{cases}
n/2, & n\text{ even},\\
(3n+1)/2, & n\text{ odd},
\end{cases}
$$

and the odd-to-odd Syracuse map $S(x)=(3x+1)/2^{\nu_2(3x+1)}$ on $\mathbb{Z}_{\mathrm{odd},>0}$, where $\nu_2(m)$ denotes the $2$-adic valuation of $m$. More generally, for any odd integer $d\in\mathbb{Z}$, write $C_d(n)=(3n+d)/2$ (odd $n$), $n/2$ (even $n$), and $S_d(x)=(3x+d)/2^{\nu_2(3x+d)}$.

Local $2$-adic dynamics impose no forbidden parity patterns: by Bernstein's $2$-adic conjugacy [1], every finite parity word is realized by a unique residue class modulo $2^L$, and Tao's almost-all theorem [2] leaves zero-density exceptional sets—in particular nontrivial positive cycles and potential divergent orbits—untouched. Any structural obstruction separating positive $3n+1$ orbits from negative integer cycles ($-1$, $-5\to -7\to -10$, and the $11$-step cycle starting at $-17$) or affine cousins ($3n+5, 3n+7, 3n+13$) must exploit the asymmetric coupling between the least-significant-bit (LSB) $+1$ carry injection and the finite-width most-significant-bit (MSB) zero boundary.

Building on the survivor-language pullback paradigm of `collatz_203` [3] and the binary/base-$6$ transducer literature [4, 5, 6], we develop an exact, **minimization-independent machine-certified finite-state pullback framework** for the odd-to-odd binary Syracuse transducer $S_d$ and the radius-$1$ base-$6$ transducer $C_d$, and apply it to **positive-entropy** regular languages $\mathcal{R}$ of binary and base-$6$ expansions (topological entropy $h\in[0.6942,0.9468]$, where sparse digit-splitting methods do not apply). Every guarded extinction certificate is verified by a standalone raw product-BFS inclusion checker whose trusted computing base (TCB) consists solely of the specification automata, transducer transition rules, raw BFS checker, and Python runtime, excluding Hopcroft minimization. Our five main contributions are:

1. **Zero-Padding-Invariant Transducer Pullbacks and Minimization-Independent Verification (Theorem 1):** Both the erasing/streaming binary Syracuse transducer $S_d$ (LSB-first over $\{0,1\}$) and the $12$-state radius-$1$ base-$6$ transducer $C_d$ (LSB-first over $\{0,\dots,5\}$, zero unbounded carry chains) preserve zero-padding-invariant deterministic finite automata (DFAs) deterministically under inverse pullback without subset-construction blowup. Any DFA chain $(\mathcal{A}_1,\dots,\mathcal{A}_{m^*})$ passing raw product-BFS overapproximation inclusions and terminal emptiness certifies guarded escape from $\mathcal{R}\cap\mathcal{G}$ over all positive integers independently of minimization.
2. **Exact Carry Conservation and Positive-Entropy Carry-Reignition Extinction & Density Floors (Theorem 2):** Writing $3x+1=x+2x+1$ bit by bit defines the **carry-reignition count** $R(x)$, the number of $0\to 1$ transitions in the binary carry stream $(c_i)_{i\ge 1}$. The zero-reignition set $\mathcal{Z}_0=\{x\text{ odd}:R(x)=0\}$ has strictly positive binary topological entropy $\log_2\phi\approx 0.6942$ and contains integers of arbitrarily large popcount, NAF weight, and binary $1$-run count. We prove by hand its exact bipartite carry-extinction structure and certify guarded extinction at $m_1^*(\mathcal{Z}_0)=9$ ($x>1$) and $m_{16}^*(\mathcal{Z}_0)=7$ ($x\ge 2^{16}$), proving **two-sided asymptotic sharpness** $m_\infty^*(\mathcal{Z}_0)=7$ via the explicit closed-form family $x_a=(2^{a+2}-5)/3$ for **odd** $a\ge 17$. For $\mathcal{Z}_1=\{R(x)\le 1\}$, we certify $m_1^*=71$ and $m_{16}^*=18$. Extending single-language pullback to **additive budget dynamic programming** $\sum_{j=0}^{m-1} R(S^j(x))\le K$ ($K=0,\dots,6$ at $B=16$, with $B=18$ verified identical for $K\le 4$) yields the unconditional density floor

$$
\frac{1}{k}\sum_{x\in C} R(x)\ge \frac{7}{13}\approx 0.53846
$$

for every nontrivial positive odd Collatz cycle $C$ of period $k$ (and as $\liminf$ for every divergent orbit). We also establish exact two-sided asymptotically sharp horizons $m_\infty^*=[2,4,7,8,11]$ for maximal binary $1$-run counts $\rho(x)\le 1,\dots,5$ (attained on $2^a-1$).
3. **Complete Certified 2-, 3-, and 4-Bit Binary SFT Horizons and Boundary Defect Nucleation (Theorem 3):** For every binary word $w\in\{0,1\}^k$ with $k\in\{2,3,4\}$ (all $28$ words, SFT entropies up to $h(X_{0000})=h(X_{1111})\approx 0.9468$), we certify exact guarded extinction horizons $m_1^*(w)$ ($x>1$) and $m_{16}^*(w)$ ($x\ge 2^{16}$), establishing that every nontrivial positive cycle and every divergent orbit visits **every $4$-bit binary pattern within at most $12$ consecutive odd steps** ($\max_{w\in\{0,1\}^4} m_{16}^*(w)=12$), with proven asymptotic sharpness for `001`, `100`, `011`, and `101`. We also prove in closed form that although the bi-infinite $1/5$-crystal $\overline{0011}$ avoids `000`, `111`, `0000`, and `1111` forever in the bulk, its finite truncation $x_r=(2^{4r}-1)/5$ ($r\ge 4$) nucleates `111` at the MSB at step $2$ and `000000` at step $4$.
4. **Base-6 Radius-1 Single-Digit Forcing (Theorem 4):** Under the base-$6$ transducer $C(n)$ (entropy $\log_6 5\approx 0.8982$ per omitted digit), avoiding any nonzero base-$6$ digit $d\in\{1,2,3,4,5\}$ has certified guarded extinction horizons $m_{>2}^*=[5,6,10,11,17]$ ($n>2$) and $m_{6^6}^*=[5,6,9,11,17]$ ($n\ge 6^6=46{,}656$). Base-$6$ digit `0` reached $32{,}216$ states at $m=8$ in our reproducible manifest (and $56{,}780$ at $m=9$ in exploratory runs) and remains an explicit open computational frontier.
5. **Reproducible Four-Way Control-Panel Separation (Theorem 5):** Running the identical binary and base-$6$ pullback engines on $3n-1$, $3n+5$, $3n+7$, and $3n+13$ produces non-empty fixed-point DFAs capturing their nontrivial positive cycles—including $R_{3x+1}\equiv 0$ cycles in $3n-1, 3n+5, 3n+7, 3n+13$ and base-$6$ digit-avoiding cycles—confirming that our certified horizons separate $3n+1$ from its affine cousins.

## 2. Related Work and Distinction

Our results build on and complement five lines of prior work:

- **Survivor-language iteration and regular-language escape in general bases (`collatz_203` [3], Stérin [6]):** Paper `collatz_203` [3] establishes that every digit word occurs in the leading digits of every non-eventually-periodic $3n\pm 1$ orbit in every base $r\ge 2$, and in Corollary C(b) and Section 6.3 gives the exact survivor-language iteration $S_{i+1}=S\cap T^{-1}(S_i)$ with LSB-first zero-padding invariance, decidable stabilization, and exact maximal residence lengths for zero-density regular languages in non-power-of-two bases (illustrated by a positive-entropy base-$10$ language in Proposition H). It also proves uniform digit-frequency bounds (Theorem D), noting explicitly that for $r=2^a$ uniform windows fail for $T$ (owing to powers of $2$) and that its odd-state frequency constants are not claimed to be computable. In external literature, Stérin [6] formalizes binary ancestor regularity and carry transducers in the Collatz graph. Our advance relative to [3] and [6] is fourfold: (i) we formulate the streaming LSB-first Syracuse pullback $S_d^{-1}$ directly on odd integers, yielding **explicit, computable finite-window horizons in base $2$** where uniform $T$-windows fail; (ii) we introduce the **carry-reignition observable $R(x)$** (with its conservation law, hand-proved bipartite $\mathcal{Z}_0$ structure, and **additive budget DP** producing the unconditional $7/13$ mean floor); (iii) we supply a complete census of certified horizons for all $28$ binary words of lengths $2,3,4$, binary $1$-runs $\rho\le 1..5$, and base-$6$ digits $1..5$; and (iv) we decouple proof soundness from Hopcroft minimization via standalone raw product-BFS inclusion certificates.
- **Zero-entropy sparse digit complexity (`collatz_268` [7]):** Paper `collatz_268` [7] establishes pointwise escape, cycle classifications, and Cesàro mean floors for **zero-entropy** digit-weight classes ($s_2(x)\le k$, NAF weight $s_2^\pm(x)\le k$, balanced ternary weight $s_3^\pm(x)\le k$) via carry-free bit-splitting and branch-and-bound. Carry-free splitting requires large zero-gaps between isolated digits and cannot treat positive-entropy classes such as $\mathcal{Z}_r$ ($h\approx 0.6942$), binary SFTs $X_w$ ($h$ up to $0.9468$), or omitted base-$6$ digits ($h\approx 0.8982$), all of which contain dense strings of unbounded $s_2$ and $s_2^\pm$.
- **Missing binary words and qualitative recurrence (`collatz_456` [8], `collatz_433` [9], Furstenberg [10]):** Using Furstenberg's $\times 2,\times 3$ theorem [10], `collatz_456` [8] proves polylogarithmic counting bounds $O_m((1+\log X)^{R_m})$ for starts omitting a binary word $w$ forever and effective regularity of finite low-bit triangles, while `collatz_433` [9] proves qualitative local recurrence near the units digit. Neither supplies explicit universal step-extinction horizons for all $k\le 4$ binary words, additive carry-reignition density floors, or base-$6$ digit-avoidance bounds.
- **Base-$6$ cellular automata and rational-base transducers (Kari [4], `collatz_425` [5]):** Kari [4] introduced base-$6$ local cellular automata for multiplication by $3/2$ and Collatz; `collatz_425` [5] studied minimal converters in rational base $3/2$. We implement the exact LSB-first base-$6$ transducer for $C_d(n)$ ($d\in\{-1,1,5,7\}$) and certify explicit guarded extinction horizons for digits $1$ through $5$.
- **Automata ranking-function barriers (`collatz_86` [11]):** Paper `collatz_86` [11] shows that real-weighted signed-digit automata (including arctic/max-plus classes) cannot serve as global ranking functions certifying termination of Collatz everywhere. Our method bypasses that barrier by certifying finite-time escape from explicit positive-entropy sublanguages rather than seeking a global ranking function on $\mathbb{Z}_{>0}$.

## 3. Framework: Definitions, Pullback Closure, and Minimization-Independent Verification

### 3.1 Canonical Encodings, Guarded Extinction, and Sharpness Definitions

Represent each odd positive integer $x=\sum_{i=0}^{B-1} b_i 2^i$ ($b_0=b_{B-1}=1$) by its LSB-first bit stream $b_1 b_2 \cdots b_{B-1}\in\{0,1\}^*$ after consuming the mandatory units bit $b_0=1$. Appending trailing zeros $0^t$ corresponds to leading zeros above the MSB and represents the same integer $x$.

**Definition 1 (Zero-Padding-Invariant DFA).** A complete DFA $\mathcal{A}=(Q,q_0,\delta,F)$ over $\Sigma=\{0,1\}$ (reading $b_1,b_2,\dots$ after $b_0=1$) is *zero-padding-invariant* (ZPI) if $q\in F \iff \delta(q,0)\in F$ for every $q\in Q$. Analogously, for base-$6$ expansions $n=\sum_{i\ge 0} d_i 6^i$ read LSB-first ($d_0,d_1,\dots\in\Sigma_6=\{0,\dots,5\}$), a complete DFA over $\Sigma_6$ is ZPI if $q\in F \iff \delta(q,0)\in F$ for every $q\in Q$.

**Definition 2 (Guarded Extinction Horizon, Fixed-Guard Sharpness, and Asymptotic Sharpness).** Let $T\in\{S,C\}$, let $\mathcal{R}$ be a regular digit language, and let $\mathcal{G}_N=\{x : x\ge N\}$ be a size guard (in binary, $\mathcal{G}_{2^B}$ with $B\ge 1$, where $B=1$ is $x>1$; in base $6$, $\{n>2\}$ or $\mathcal{G}_{6^D}$). Define the $m$-step guarded survivor set

$$
\mathcal{S}_m(\mathcal{R},\mathcal{G}_N):=\bigl\{x\in\mathbb{Z}_{>0} : T^j(x)\in L(\mathcal{R})\cap\mathcal{G}_N\text{ for all }0\le j<m\bigr\}.
$$

- The **guarded extinction horizon** $m_N^*(\mathcal{R})$ (written $m_B^*(\mathcal{R})$ for $\mathcal{G}_{2^B}$ in binary, and $m_{>2}^*(\mathcal{R})$ or $m_{6^D}^*(\mathcal{R})$ in base $6$) is the least integer $m\ge 1$ such that $\mathcal{S}_m(\mathcal{R},\mathcal{G}_N)=\emptyset$. Note that guarded extinction means escape from $L(\mathcal{R})\cap\mathcal{G}_N$: an unguarded orbit can reach $1$ while remaining inside $L(\mathcal{R})$ forever.
- **Fixed-guard sharpness** at $N$ means both $\mathcal{S}_{m_N^*}(\mathcal{R},\mathcal{G}_N)=\emptyset$ and $\mathcal{S}_{m_N^*-1}(\mathcal{R},\mathcal{G}_N)\neq\emptyset$, certified by an explicit witness $x^*\in\mathcal{S}_{m_N^*-1}(\mathcal{R},\mathcal{G}_N)$. If every integer $<N$ reaches $1$ under $T$, then $m_N^*(\mathcal{R})$ is an **unconditional upper bound** on the number of consecutive states in $L(\mathcal{R})$ along any non-$1$-reaching orbit (any nontrivial cycle or divergent orbit), plus $1$.
- The **asymptotic horizon** is $m_\infty^*(\mathcal{R}):=\lim_{N\to\infty} m_N^*(\mathcal{R})=\inf_{N\ge 1} m_N^*(\mathcal{R})$ (which exists since $m_N^*$ is non-increasing in $N$ and bounded below by $1$). We prove **two-sided asymptotic sharpness** $m_\infty^*(\mathcal{R})=m_N^*(\mathcal{R})$ only when we exhibit an explicit infinite family $(x_a)$ such that $\min_{0\le j\le m_N^*-2} T^j(x_a)\to\infty$ as $a\to\infty$ while every $T^j(x_a)\in L(\mathcal{R})$ for $0\le j\le m_N^*-2$.

Every base language in this paper has an elementary ZPI DFA:
- **Floor guards:** $\mathcal{G}_{2^B}=\{x\text{ odd}:x\ge 2^B\}$ has $B+1$ states; in base $6$, $\{n>2\}$ has $3$ states and $\mathcal{G}_{6^D}=\{n\ge 6^D\}$ has $D+2$ states.
- **Carry-reignition classes:** Writing $3x+1=x+2x+1$ bit by bit with $b_0=1$ fixes initial carry $c_1=1$ and recurrence $c_{i+1}=\mathrm{MAJ}(b_i,b_{i-1},c_i)\in\{0,1\}$ ($i\ge 1$). Thus $c_i$ transitions $1\to 0$ on `00` and $0\to 1$ on `11`. The **carry-reignition count** $R(x):=\#\{i\ge 1 : c_i=0,\ c_{i+1}=1\}$ never increments on trailing MSB zeros, so $\{R(x)\le r\}$ and $\{R(x)=r\}$ are strictly ZPI.
- **Binary $1$-run count $\rho(x)\le r$:** Counting $0\to 1$ transitions in $b_0,b_1,\dots$ never increments on trailing zeros, so $\{\rho(x)\le r\}$ is strictly ZPI.
- **Internal forbidden binary patterns $\mathcal{F}(\text{no }w)$ and base-$6$ digit `0`:** Tracking `(window, pending, committed)` commits a match ending in `0`s only upon a subsequent `1`, preserving ZPI identically. Avoiding $d\in\{1,\dots,5\}$ in base $6$ is a $2$-state ZPI DFA.

### 3.2 Exact Deterministic Pullbacks and Minimization-Independent Certificates

**Theorem 1 (ZPI Pullback Closure and Minimization-Independent Verification).**
1. *(Binary Syracuse Pullback)* For any ZPI DFA $\mathcal{A}$ over $\{0,1\}$ and odd $d\in\{-1\}\cup(2\mathbb{Z}_{\ge 0}+1)$, $S_d^{-1}(\mathcal{A})$ is recognized by a **deterministic** ZPI DFA of size at most $4(d_{\mathrm{len}}+1)|Q_{\mathcal{A}}|$ (at most $4|Q_{\mathcal{A}}|+4$ for $d=\pm 1$), without subset construction.
2. *(Base-$6$ Radius-$1$ Pullback)* In base $6$, $C(n)$ has zero unbounded carry chains: for even $n$ ($d_0\in\{0,2,4\}$), $d'_i=3(d_{i+1}\bmod 2)+\lfloor d_i/2\rfloor\le 5$; for odd $n$ ($d_0\in\{1,3,5\}$), $e_0=4$ and $e_i=3(d_i\bmod 2)+\lfloor d_{i-1}/2\rfloor\le 5$ ($i\ge 1$) give $d'_i=3(e_{i+1}\bmod 2)+\lfloor e_i/2\rfloor\le 5$. Thus for any ZPI DFA $\mathcal{A}$ over $\Sigma_6$, $C^{-1}(\mathcal{A})$ is recognized by a **deterministic** ZPI DFA of size at most $12|Q_{\mathcal{A}}|+1$ (and analogously for $C_d$ with odd $d\in\{-1,5,7\}$).
3. *(Minimization-Independent Induction)* Let $T\in\{S,C\}$, let $\mathcal{R},\mathcal{G}$ be ZPI DFAs, and let $(\mathcal{A}_1,\dots,\mathcal{A}_{m^*})$ be any sequence of ZPI DFAs satisfying:
   - (i) $L(\mathcal{R}\cap\mathcal{G})\subseteq L(\mathcal{A}_1)$;
   - (ii) $L(\mathcal{R}\cap\mathcal{G}\cap T^{-1}(\mathcal{A}_j))\subseteq L(\mathcal{A}_{j+1})$ for all $1\le j<m^*$;
   - (iii) $L(\mathcal{A}_{m^*})=\emptyset$.
   Then $\mathcal{S}_{m^*}(\mathcal{R},\mathcal{G})=\emptyset$. If additionally every integer outside $L(\mathcal{G})$ reaches $1$, then no non-$1$-reaching orbit can spend $m^*$ consecutive steps in $L(\mathcal{R})$.

**Proof.**
*(1)* For $d=1$, consuming $b_0=1$ produces $b_0+0+1=2$ (output $0$, discarded, state $(p,c,s_{\mathrm{out}},q)=(1,1,0,\bot)$). On each input bit $b_i\in\{0,1\}$, set $s=b_i+p+c$, $y_i=s\bmod 2$, $(p',c')=(b_i,\lfloor s/2\rfloor)$. While $s_{\mathrm{out}}=0$, zero outputs are discarded until the first $y_i=1$ sets $s_{\mathrm{out}}=1$ and $q=q_0(\mathcal{A})$; thereafter each $y_i$ deterministically advances $q\mapsto\delta_{\mathcal{A}}(q,y_i)$. Because every odd $x\ge 1$ has $3x+1\ge 4$, flushing three zero bits forces $(p,c,s_{\mathrm{out}})=(0,0,1)$ and feeds only trailing zeros to $\mathcal{A}$. Accepting a state iff its $3$-zero flush lands in $F_{\mathcal{A}}$ preserves ZPI because $\mathcal{A}$ is ZPI. For $d=-1$, $3x-1=(x-1)+2x$ uses initial carry $c_1=0$; for odd $d>1$, tracking the bit index of $d$ up to $\lfloor\log_2 d\rfloor+1$ gives the stated bound.

*(2)* Since $3(d_i\bmod 2)+\lfloor d_{i-1}/2\rfloor\le 5$ and $3d_0+1\in\{4,10,16\}$ yields $e_0=4$ and carry $\lfloor d_0/2\rfloor\in\{0,1,2\}$ for all odd $d_0\in\{1,3,5\}$, both branches of $C(n)$ are $1$-digit-lookahead deterministic transducers with state $(\mathrm{EVEN},\lfloor d_{i-1}/2\rfloor,q)$ ($3|Q_{\mathcal{A}}|$ states) and $(\mathrm{ODD},\lfloor d_{i-1}/2\rfloor,\lfloor e_{i-1}/2\rfloor,q)$ ($9|Q_{\mathcal{A}}|$ states) plus $1$ start state. Flushing three zeros clears both lookahead trits and preserves ZPI. (For $d=-1$, $3d_0-1\in\{2,8,14\}$ gives $e_0=2$ and the same carry $\lfloor d_0/2\rfloor$; for odd $d>1$, an auxiliary addition carry $c_{\mathrm{add}}\in\{0,1\}$ handles the base-$6$ digits of $d$.)

*(3)* By induction on $j$: if $x\in\mathcal{S}_{j+1}(\mathcal{R},\mathcal{G})$, then $T(x)\in\mathcal{S}_j(\mathcal{R},\mathcal{G})\subseteq L(\mathcal{A}_j)$, hence $x\in L(\mathcal{R}\cap\mathcal{G}\cap T^{-1}(\mathcal{A}_j))\subseteq L(\mathcal{A}_{j+1})$. Setting $j=m^*-1$ contradicts $L(\mathcal{A}_{m^*})=\emptyset$. Checking (i)–(iii) uses only raw product-BFS reachability in `zero_trust_verifier.py` (TCB: specification DFAs, transducer transitions, BFS checker, Python runtime; Hopcroft minimization is excluded from the TCB). $\square$

The same overapproximation induction extends directly to additive budgets $\sum_{j=0}^{m-1} R(S^j(x))\le K$ using a $(K+1)$-tuple of ZPI DFAs $(\mathcal{A}_{j,0},\dots,\mathcal{A}_{j,K})$ verified via $L(\mathcal{R}_{=r}\cap\mathcal{G}\cap S^{-1}(\mathcal{A}_{j,k-r}))\subseteq L(\mathcal{A}_{j+1,k})$ for all $0\le r\le k\le K$.

## 4. Carry Conservation and Positive-Entropy Carry-Reignition Theorems

For any periodic parity word $w=(p_0,\dots,p_{L-1})\in\{0,1\}^L$ with $k=\sum p_t$ ones, the binary columns $(b_{t,i},c_{t,i+1})$ of the unique $2$-adic periodic orbit $x_t=R_d(w_t)/(2^L-3^k)$ of $C_d$ evolve via the transposed ring cellular automaton $\mathcal{F}_w$ on $\mathbb{Z}/L\mathbb{Z}$: for $p_t=0$, $b_{t,i}=b_{t+1,i-1}$ and $c_{t,i+1}=0$; for $p_t=1$ and $d=1$, $b_{t,i}=b_{t+1,i-1}\oplus b_{t,i-1}\oplus c_{t,i}$ and $c_{t,i+1}=\mathrm{MAJ}(b_{t,i},b_{t,i-1},c_{t,i})$.

**Theorem 2 (Carry Conservation, $\mathcal{Z}_0$ Structure, and Reignition Density Floors).**
1. *(Exact Carry-Popcount Conservation)* For every positive integer cycle $(x_0,\dots,x_{L-1})$ of $C_d$ (odd $d>0$) with $k$ odd steps, total column Hamming weights $B_i=\sum_t b_{t,i}$, odd-step weights $B_i^{(1)}=\sum_{p_t=1} b_{t,i}$, and total carries $C_i=\sum_{p_t=1} c_{t,i}$ satisfy (for $d=1$) $B_i-B_{i-1}+B_{i-1}^{(1)}=2C_{i+1}-C_i$ with initial carry wall $C_1=C_2=k$ (versus $C_1=0$ for $d=-1$), and for all odd $d>0$:

$$
\sum_{i\ge 1} C_i = \sum_{p_t=1} s_2(x_t) + k\cdot s_2(d).
$$

2. *(Hand-Proved Bipartite Structure of $\mathcal{Z}_0$)* Partition $\mathcal{Z}_0=\{x\text{ odd}:R(x)=0\}$ into $\mathcal{L}_{\neg 00}$ (no internal `00`) and $\mathcal{Z}_0\setminus\mathcal{L}_{\neg 00}$ (`HAS_00`). Under $S(x)=(3x+1)/2^{\nu_2(3x+1)}$:
   - (a) **No `HAS_00` $\to$ `HAS_00` edge exists:** if $x\in\mathcal{Z}_0\setminus\mathcal{L}_{\neg 00}$ and $S(x)\in\mathcal{Z}_0$, then necessarily $S(x)\in\mathcal{L}_{\neg 00}$.
   - (b) **Exact `NO_00` $\to$ `NO_00` classification:** $x\in\mathcal{L}_{\neg 00}$ satisfies $S(x)\in\mathcal{L}_{\neg 00}$ iff $x=(2^a-1)2^{2b}+(4^b-1)/3$ (binary $1^a(01)^b$, $a\ge 1,b\ge 0$), mapping to $S(x)=1$ ($a=1$) or $S(x)=3\cdot 2^{a-1}-1=101^{a-1}$ ($a\ge 2$). In particular, no orbit avoiding $1$ takes more than two consecutive `NO_00` steps.
3. *(Exact Positive-Entropy Carry-Reignition Extinction and Two-Sided Sharpness)*
   - At guard $B=1$ ($x>1$): $m_1^*(\mathcal{Z}_0)=9$ (peak $20$ states; witness $x=73$) and $m_1^*(\mathcal{Z}_1)=71$ (peak $3{,}626$ states; witness $x=460{,}507$).
   - At guard $B=16$ ($x\ge 2^{16}$, with all odd $x<2^{16}$ reaching $1$ verified in $0.01\text{ s}$): $m_{16}^*(\mathcal{Z}_0)=7$ (peak $141$ states; witness $x=174{,}761$) and $m_{16}^*(\mathcal{Z}_1)=18$ (peak $8{,}671$ states; witness $x=606{,}987$). In particular, every non-$1$-reaching orbit spends at most $6$ consecutive odd steps in $\mathcal{Z}_0$ and at most $17$ in $\mathcal{Z}_1$.
   - **Two-sided asymptotic sharpness of $\mathcal{Z}_0$:** $m_\infty^*(\mathcal{Z}_0)=7$. For every **odd** integer $a\ge 17$, $3\mid(2^{a+2}-5)$ and the odd integer $x_a:=(2^{a+2}-5)/3$ satisfies $S^{j+1}(x_a)=3^j 2^{a-j}-1$ for $0\le j\le 5$, yielding $6$ consecutive iterates in $\mathcal{Z}_0$ with $\min_{0\le j\le 5} S^j(x_a)=2^a-1\to\infty$ and exiting at $S^6(x_a)=243\cdot 2^{a-5}-1$ ($R=1$).
4. *(Unconditional Additive Carry-Reignition Density Floors)* For every $K\in\{0,\dots,5\}$ ($B=1$), every $K\in\{0,\dots,6\}$ ($B=16$), and every $K\in\{0,\dots,4\}$ ($B=18$), the additive budget $\sum_{j=0}^{m-1} R(S^j(x))\le K$ has the certified guarded extinction horizons and fixed-guard sharpness witnesses in Table 1. From $K=6,B=16$ ($m_{16}^*=13$), every nontrivial positive odd Collatz cycle $C$ of period $k$ and every divergent orbit satisfies

$$
\frac{1}{k}\sum_{x\in C} R(x)\ge \frac{7}{13}\approx 0.53846, \qquad \liminf_{T\to\infty}\frac{1}{T}\sum_{j=0}^{T-1} R(S^j(x_0))\ge \frac{7}{13}.
$$

5. *(Two-Sided Asymptotically Sharp Binary $1$-Run Extinction)* For maximal binary $1$-runs $\rho(x)\le r$ ($r=1,2,3,4,5$), guarded extinction occurs at $m_1^*=[2,9,20,43,69]$ ($B=1$) and $m_{16}^*=[2,4,7,8,11]$ ($B=16$). All five horizons are **two-sided asymptotically sharp**, $m_\infty^*=[2,4,7,8,11]$, attained for every $a\ge 20$ by $x_a=2^a-1$.

**Proof.**
*(1)* For each odd $x_t$, binary addition gives $s_2(3x_t+d)=s_2(x_t)+s_2(2x_t)+s_2(d)-\mathcal{C}_t$, where $\mathcal{C}_t=\sum_{i\ge 1} c_{t,i}$. Summing $s_2(x_{t+1})$ around the cycle cancels $\sum_t s_2(x_t)$ and yields $\sum_{i\ge 1} C_i=\sum_{p_t=1} s_2(x_t)+k\cdot s_2(d)$. For $d=1$, $b_{t,0}=1$ forces $c_{t,1}=c_{t,2}=1$, so $C_1=C_2=k$; summing the bit recurrence over $t$ gives $B_i-B_{i-1}+B_{i-1}^{(1)}=2C_{i+1}-C_i$.

*(2a)* Let $x\in\mathcal{Z}_0\setminus\mathcal{L}_{\neg 00}$ have MSB at bit $J$ above its first `00` (ending at $h<J$). Because $R(x)=0$, $x$ has no `11` above bit $h$, so $b_{J-1}=0$, $b_{J+1}=0$, and $c_J=0$. Thus $y=(3x+1)/2$ satisfies $y_{J-1}=b_J+b_{J-1}+c_J=1$ and $y_J=b_{J+1}+b_J+0=1$ (with $y_{J+1}=0$), so the top two bits of $S(x)$ are `11`. Any internal `00` in $S(x)$ would drop the carry to $0$ and let the MSB `11` reignite it ($R(S(x))\ge 1$), forcing $S(x)\in\mathcal{L}_{\neg 00}$.

*(2b)* If $x\in\mathcal{L}_{\neg 00}$ has bit-length $B$, then $c_i=1$ for all $1\le i\le B$, so $y_{i-1}=b_i\oplus b_{i-1}\oplus 1=[b_i=b_{i-1}]$ ($1\le i\le B$) with $y_{B-1}=0, y_B=1$. Every internal `0` of $x$ is isolated (`101`) and creates a `00` pair in $y$. Hence $S(x)$ avoids `00` iff all `0`s of $x$ lie in a trailing alternating suffix $(01)^b$ stripped by $2^{\nu_2(3x+1)}$, i.e., $x=1^a(01)^b=(2^a-1)2^{2b}+(4^b-1)/3$, giving $3x+1=(3\cdot 2^{a-1}-1)2^{2b+1}$, so $S(x)=1$ ($a=1$) or $S(x)=3\cdot 2^{a-1}-1=101^{a-1}$ ($a\ge 2$). For $a\ge 3$, $101^{a-1}$ has $b=0$ and an internal `0`, so $S(101^{a-1})\notin\mathcal{L}_{\neg 00}$.

*(3)–(5)* All guarded upper bounds and fixed-guard witnesses are certified by `zero_trust_verifier.py` via Theorem 1(3) (all $98$ certificates pass in `reproduce_all.py --full`). For the closed-form lower bound in (3), when $a\ge 17$ is **odd**, $a+2$ is odd, so $2^{a+2}\equiv 2\pmod 3$ and $2^{a+2}-5\equiv 0\pmod 3$; hence $x_a=(2^{a+2}-5)/3$ is an odd integer with binary expansion $(10)^{(a+1)/2}01$ ($R(x_a)=0$, $x_a>2^{a}$). Directly, $3x_a+1=2^{a+2}-4=4(2^a-1)$, so $S(x_a)=2^a-1$, and for $0\le j\le 5$, $S^{j+1}(x_a)=3^j 2^{a-j}-1$ has leading prefix $\mathrm{bin}(3^j-1)$ concatenated with $01^{a-j-1}$ (for $j=1,\dots,5$: `10`, `1000`, `11010`, `1010000`, `11110010` followed by $1^{a-j-1}$). The first five have no `11` above any `00` ($R=0$), whereas $j=5$ begins with `111100` ($R=1$). For (5), for every $a\ge 20$, direct evaluation of $S^j(2^a-1)=3^j 2^{a-j}-1$ gives the exact $1$-run count sequence $[1,2,2,3,3,3,4,5,4,5,6,6]$ for $j=0,\dots,11$ (verified in `reproduce_all.py`), whose first exits above $r=1,2,3,4,5$ occur at steps $j=1,3,6,7,10$, matching $m_{16}^*-1$ identically. Averaging $\sum_{j=0}^{m^*-1} R(S^j(x))\ge K+1$ over every window of length $m^*$ yields the density floor $(K+1)/m^*$. $\square$

| Budget $K$ | $m_1^*(K)$ ($B=1$) | $B=1$ witness | $m_{16}^*(K)$ ($B=16$) | $m_{18}^*(K)$ ($B=18$) | Certified floor ($B=16$) | Peak states ($B=16$) | $B=16$ witness |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $0$ | $9$ | $73$ | $7$ | $7$ | $1/7 \approx 0.1429$ | $141$ | $174{,}761$ |
| $1$ | $12$ | $73$ | $8$ | $8$ | $2/8 = 0.2500$ | $615$ | $174{,}761$ |
| $2$ | $15$ | $171$ | $10$ | $10$ | $3/10 = 0.3000$ | $1{,}429$ | $174{,}761$ |
| $3$ | $17$ | $73$ | $10$ | $10$ | $4/10 = 0.4000$ | $3{,}412$ | $174{,}761$ |
| $4$ | $22$ | $73$ | $11$ | $11$ | $5/11 \approx 0.4545$ | $6{,}051$ | $116{,}507$ |
| $5$ | $25$ | $171$ | $12$ | — | $6/12 = 0.5000$ | $11{,}383$ | $77{,}671$ |
| $6$ | — | — | $13$ | — | **$7/13 \approx 0.5385$** | $18{,}509$ | $103{,}561$ |

*Table 1: Certified guarded extinction horizons and fixed-guard sharpness witnesses for the additive carry-reignition budget $\sum_{j=0}^{m-1} R(S^j(x))\le K$. Every horizon, peak state count, and witness is verified directly by `zero_trust_verifier.py` and recorded in `manifest.json` ($B=18$ witnesses for $K=0,\dots,4$ are all $699{,}049 = (2^{21}-5)/3$).*

![Minimal-DFA pullback state trajectories for 0000, 1111, R<=1, R<=0 at B=16 against the 3n-1 fixed point, alongside rising carry-reignition density floors up to 7/13 compared against affine control cycles](supplement/figure-1.png)

*Figure 1: **(a)** Minimal DFA state counts $|\mathcal{A}_m|$ (log scale, $B=16$) for `no '0000'` (peaks at $14{,}789$ for $m=11$, empty at $m=12$), `no '1111'` (peaks at $18{,}858$ for $m=11$, empty at $m=12$), `R(x) <= 1` ($m=18$), `R(x) <= 0` ($m=7$), and the $3n-1$ control stabilizing at a $30$-state fixed point. **(b)** Certified unconditional carry-reignition density floors $(K+1)/m^*(K)$ reaching $7/13\approx 0.5385$ ($B=16$) and $6/25=0.2400$ ($B=1$), versus control cycles with mean $R_{3x+1}=0$ ($3n-1\ \{5,7\}$, $3n+5\ \{23,37,29\}$, $3n+7\ \{5,11\}$), $1/7\approx 0.143$ ($3n-1\ \{17,\dots,91\}$), and $1/3\approx 0.333$ ($3n+5\ \{19,31,49\}$). All plotted curves are read directly from `manifest.json`.*

## 5. Complete 2-, 3-, and 4-Bit Binary SFT Horizons and Boundary Defect Nucleation

**Theorem 3 (Complete Certified Binary SFT Horizons and Crystal Defect Nucleation).**
1. *(Complete $k\in\{2,3,4\}$ Binary Pattern Forcing)* Every binary word $w\in\{0,1\}^k$ ($k\in\{2,3,4\}$) has the certified guarded extinction horizons $m_1^*(w)$ and $m_{16}^*(w)$ in Table 2. Consequently, on **every non-$1$-reaching positive Collatz orbit**, every $2$-bit word occurs within at most $3$ consecutive odd steps, every $3$-bit word within at most $7$ consecutive odd steps, and **every $4$-bit word within at most $12$ consecutive odd steps** ($\max_{w\in\{0,1\}^4} m_{16}^*(w)=12$). Two-sided asymptotic sharpness $m_\infty^*(w)=m_{16}^*(w)$ holds for `001` and `100` ($m_\infty^*=3$, via $2^a-1$) and for `011` and `101` ($m_\infty^*=4$, via $2^a+1$).
2. *(Exact Boundary Defect Nucleation on the Bulk-Immune $1/5$-Crystal)* The bi-infinite $1/5$-crystal $\overline{0011}\in\{0,1\}^{\mathbb{Z}}$ is forward-invariant under bulk multiplication by $3$ modulo $2^{\mathbb{Z}}$ ($1/5\mapsto 3/5\mapsto 4/5\mapsto 2/5\mapsto 1/5$) and therefore avoids `000`, `111`, `0000`, and `1111` forever in the bulk. Yet for every integer $r\ge 4$, its finite odd truncation $x_r:=(2^{4r}-1)/5=11(0011)^{r-1}_2$ satisfies

$$
S^j(x_r)=\frac{3^j\cdot 2^{4r-3j+2}+1}{5}\qquad (1\le j\le 4),
$$

nucleating `111` at the MSB at step $j=2$ (since $9/5=1.110011\dots_2$) and `000000` at the MSB at step $j=4$ (since $81/5=10000.0011\dots_2$).

**Proof.** Part (1)'s $56$ guarded extinction certificates (`avoid_w_B1` and `avoid_w_B16`) are verified by `zero_trust_verifier.py` in `reproduce_all.py`. For the four asymptotic sharpness lower bounds: for all $a\ge 20$, $2^a-1=1^a\mapsto 3\cdot 2^{a-1}-1=101^{a-1}$ avoids both `001` and `100` for $2$ steps (exiting at $9\cdot 2^{a-2}-1=10001^{a-2}$), while $2^a+1=10^{a-1}1\mapsto 3\cdot 2^{a-2}+1=110^{a-3}1\mapsto 9\cdot 2^{a-4}+1=10010^{a-5}1$ avoids both `011` and `101` for $3$ steps (exiting at $27\cdot 2^{a-6}+1=110110^{a-7}1$). For Part (2), $3x_r+1=2(3\cdot 2^{4r-1}+1)/5$ gives $s_1=(3\cdot 2^{4r-1}+1)/5$; inductively for $j=1,2,3$, $3s_j+1=(3^{j+1}2^{4r-3j+2}+8)/5$ has $\nu_2=3$ whenever $4r-3j+2\ge 5$ (true for $r\ge 4$), yielding $s_{j+1}=(3^{j+1}2^{4r-3(j+1)+2}+1)/5$. Expanding $9/5=(1.110011\dots)_2$ and $81/5=(10000.0011\dots)_2$ fixes the leading bits of $s_2$ and $s_4$, nucleating `111` at $j=2$ and `000000` at $j=4$ for all $r\ge 4$. $\square$

**Remark (Observed Simultaneous Extinction at $m=12$).** Empirically, both `no '0000'` and `no '1111'` (each of SFT entropy $h\approx 0.9468$) peak at $m=11$ ($14{,}789$ and $18{,}858$ minimal states at $B=16$) and extinguish simultaneously at $m_{16}^*=12$ (and at $B=1$, drop from $14{,}610\to 79$ and $18{,}487\to 164$ at $m=12$). Theorem 3(2) shows that bulk-only avoidance cannot force extinction—since the $1/5$-crystal avoids `0000` and `1111` forever in the bulk—so this sharp drop reflects the joint effect of bulk dynamics and the finite MSB/LSB boundary conditions; giving a conceptual analytic proof of the common horizon $12$ remains open.

| $k=3$ word $w$ | $h(X_w)$ | $m_1^*$ | $m_{16}^*$ | $k=4$ word $w$ | $h(X_w)$ | $m_1^*$ | $m_{16}^*$ | $k=4$ word $w$ | $h(X_w)$ | $m_1^*$ | $m_{16}^*$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `000` | $0.8791$ | $6$ | $6$ | `0000` | $0.9468$ | $13$ | $12$ | `1000` | $0.8791$ | $6$ | $6$ |
| `001` | $0.6942$ | $3$ | $3^\dagger$ | `0001` | $0.8791$ | $6$ | $6$ | `1001` | $0.9005$ | $11$ | $10$ |
| `010` | $0.8114$ | $9$ | $5$ | `0010` | $0.9005$ | $11$ | $11$ | `1010` | $0.9132$ | $12$ | $8$ |
| `011` | $0.6942$ | $5$ | $4^\dagger$ | `0011` | $0.8791$ | $11$ | $9$ | `1011` | $0.9005$ | $5$ | $5$ |
| `100` | $0.6942$ | $3$ | $3^\dagger$ | `0100` | $0.9005$ | $14$ | $6$ | `1100` | $0.8791$ | $9$ | $7$ |
| `101` | $0.8114$ | $4$ | $4^\dagger$ | `0101` | $0.9132$ | $14$ | $10$ | `1101` | $0.9005$ | $12$ | $9$ |
| `110` | $0.6942$ | $5$ | $5$ | `0110` | $0.9005$ | $16$ | $12$ | `1110` | $0.8791$ | $12$ | $7$ |
| `111` | $0.8791$ | $7$ | $7$ | `0111` | $0.8791$ | $17$ | $11$ | `1111` | $0.9468$ | $15$ | $12$ |

*Table 2: Certified guarded extinction horizons for all $3$-bit and $4$-bit binary SFTs ($2$-bit words `00, 01, 10, 11` extinguish at $m_1^*=m_{16}^*=[3,2,2,2]$). Entries marked $\dagger$ have proven two-sided asymptotic sharpness $m_\infty^*=m_{16}^*$; all entries are verified sharp at their fixed guard $B=1$ or $B=16$ (`manifest.json`).*

## 6. Base-6 Radius-1 Cellular-Automaton Digit Forcing

**Theorem 4 (Base-6 Single-Digit Extinction for Digits $1,2,3,4,5$).** Under the accelerated Collatz map $C(n)$ on base-$6$ expansions (topological entropy $\log_6 5\approx 0.8982$ per omitted digit), avoiding any nonzero base-$6$ digit $d\in\{1,2,3,4,5\}$ has the certified guarded extinction horizons in Table 3 at both $n>2$ and $n\ge 6^6=46{,}656$ (with all $1\le n<6^6$ reaching $1$ verified by `zero_trust_verifier.py`). Consequently, every nontrivial positive Collatz cycle and every divergent orbit visits each nonzero base-$6$ digit $1,2,3,4,5$ at least once in every $5,6,9,11,17$ consecutive accelerated steps respectively.

| Omitted base-$6$ digit $d$ | $m_{>2}^*$ ($n>2$) | Peak states ($n>2$) | $m_{6^6}^*$ ($n\ge 6^6$) | Peak states ($n\ge 6^6$) | $n\ge 6^6$ witness $n^*$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `1` | $5$ | $44$ | $5$ | $165$ | $232{,}830$ |
| `2` | $6$ | $83$ | $6$ | $234$ | $291{,}838$ |
| `3` | $10$ | $720$ | $9$ | $898$ | $248{,}827$ |
| `4` | $11$ | $624$ | $11$ | $672$ | $124{,}415$ |
| `5` | $17$ | $6{,}837$ | $17$ | $7{,}220$ | $42{,}693{,}128$ |
| `0` *(open frontier)* | $>8$ | $31{,}154$ at $m=8$ | $>8$ | $32{,}216$ at $m=8$ | — |

*Table 3: Certified base-$6$ single-digit extinction horizons under $C(n)$ (`manifest.json`). Base-$6$ digit `'0'` reaches $32{,}216$ minimal states at $m=8$ in `reproduce_all.py` (and $56{,}780$ at $m=9$ in exploratory runs) and remains an open computational frontier.*

![Complete 2-, 3-, and 4-bit binary SFT extinction horizons plotted against topological entropy, alongside base-6 single-digit minimal DFA trajectories for digits 1 through 5, the open digit-0 frontier, and the 3n-1 control](supplement/figure-2.png)

*Figure 2: **(a)** Certified guarded extinction horizons for all $2$-, $3$-, and $4$-bit binary SFTs ($m_1^*$ open circles vs. $m_{16}^*$ filled diamonds) against topological entropy $h(X_w)$, showing the universal $4$-bit ceiling $m_{16}^*(w)\le 12$. **(b)** Base-$6$ minimal DFA state trajectories ($n\ge 6^6$) for digits `1..5` extinguishing at $m=5,6,9,11,17$, the reproducible open frontier for digit `0` ($m\le 8$), and the $3n-1$ control avoiding digit `2` stabilizing at a $4$-state fixed point. All curves are plotted directly from `manifest.json`.*

## 7. Reproducible Four-Way Control-Panel Separation

**Theorem 5 (Control Separation Across $3n-1, 3n+5, 3n+7, 3n+13$).** Running the identical binary ($S_d^{-1}$) and base-$6$ ($C_d^{-1}$) pullback engines in `reproduce_all.py` separates $3n+1$ cleanly from its affine cousins (full outputs stored in `manifest.json`):
1. *(Binary Carry Reignitions and Runs)* For both $\mathcal{Z}_0=\{R_{3x+1}(x)=0\}$ and $\{\rho(x)\le 2\}$, all four control maps $d\in\{-1,5,7,13\}$ converge to **non-empty fixed-point minimal DFAs** (`R0`: fixed-point sizes $30,10,42,43$; `runs<=2`: sizes $13,14,11,9$), capturing nontrivial positive cycles such as $3n-1\ \{5,7\}$ ($R_{3x+1}\equiv 0$), $3n+5\ \{23,37,29\}$ ($R_{3x+1}\equiv 0$), and $3n+7\ \{5,11\}$ ($R_{3x+1}\equiv 0$). Moreover, $3n-1\ \{17,25,37,55,41,61,91\}$ has mean $R_{3x+1}=1/7\approx 0.1429$ and $3n+5\ \{19,31,49\}$ has mean $R_{3x+1}=1/3\approx 0.3333$—both strictly below our $7/13\approx 0.5385$ floor for $3n+1$.
2. *(Binary $3$-Bit SFTs)* Every $3$-bit pattern $w\in\{0,1\}^3$ stabilizes at a non-empty fixed point under $3n+5$ and $3n+7$, and $6$ of $8$ patterns (all except `101` and `111`) stabilize at a non-empty fixed point under $3n-1$.
3. *(Base-$6$ Digits)* Using `pullback_collatz_base6_d` (independently verified against direct arithmetic for $1\le n<2{,}000$), avoiding base-$6$ digit `2` stabilizes at fixed points for $3n-1$ (size $4$, capturing $5_6\to 11_6\to 14_6$) and $3n+5$ (size $8$); avoiding digit `3` stabilizes for $3n-1$ (size $6$) and $3n+7$ (size $6$); avoiding digit `4` stabilizes for $3n+7$ (size $5$); and avoiding digit `5` stabilizes for $3n+7$ (size $15$).

## 8. Limitations and Scope

1. **No resolution of the Collatz conjecture:** Our theorems establish finite-window escape upper bounds for explicit positive-entropy regular sublanguages (up to $h=0.9468$ in base $2$ and $h=0.8982$ in base $6$) and force asymptotic carry-reignition mean $\ge 7/13$. Generic large integers have $R(x)\approx\frac{1}{6}\log_2 x\gg 1$ and contain all short binary and base-$6$ blocks, so these bounds do not exclude nontrivial cycles or divergent orbits whose digits appear locally pseudorandom.
2. **Fixed-guard vs. asymptotic sharpness:** We proved exact two-sided asymptotic sharpness $m_\infty^*=m_{16}^*$ only for $\mathcal{Z}_0$ ($m_\infty^*=7$, via odd $a\ge 17$), $\rho(x)\le 1,\dots,5$ ($m_\infty^*=[2,4,7,8,11]$, via $2^a-1$), `001`/`100` ($m_\infty^*=3$), and `011`/`101` ($m_\infty^*=4$). For all other entries (including $\mathcal{Z}_1$, $K=1,\dots,6$, the remaining $3$- and $4$-bit SFTs, and base-$6$ digits $1..5$), $m_{16}^*$ and $m_{6^6}^*$ are certified **upper bounds** on non-$1$-reaching residence lengths and are sharp at their fixed size guards ($B=16$ or $6^6$), but raising the convergence guard further may tighten some of them (though $K=0,\dots,4$ already stabilized identically between $B=16$ and $B=18$).
3. **Computational scaling frontier and TCB qualification:** Pure-Python minimization handles all $16$ four-bit binary patterns and $5$ of $6$ base-$6$ digits cleanly, whereas base-$6$ digit `'0'` reaches $32{,}216$ states at $m=8$ without extinguishing and remains open. As noted in Section 3.2, `zero_trust_verifier.py` removes Hopcroft minimization from the trusted computing base, while still relying on the elementary specification DFAs, transducer transition rules, raw product-BFS checker, and Python runtime.

## 9. Reproducibility

The supplement `supplement.zip` ($509\text{ KB}$ compressed, $812\text{ KB}$ expanded; MIT license) contains `zero_trust_verifier.py` (standalone minimization-independent checker, standard library only), `syracuse_dfa_engine.py`, `base6_dfa_engine.py` (including $C_d$ for $d\in\{-1,1,5,7\}$), `reproduce_all.py`, `certificates_bundled.json` ($49$ pre-bundled compact certificates), `manifest.json` (all $98$ certificates, SHA-256 digests, control panels, and base-$6$ digit-`0` frontier), and `make_figures.py` (reading $100\%$ of plotted data from `manifest.json`).
- **Fast offline check (< 5 s, standard library only):** `python reproduce_all.py --bundled-only` (verifies all $4$ analytic closed-form families and all $49$ pre-bundled certificates).
- **Full regeneration and verification of all $98$ certificates + binary/base-$6$ control panels (~204 s on Python 3.12):** `python reproduce_all.py --full`.
- **Figure regeneration (requires `Pillow`):** `python make_figures.py`.

## References

[1] D. J. Bernstein. A non-iterative $2$-adic statement of the $3N+1$ conjecture. *Proceedings of the American Mathematical Society*, 121(2):405–408, 1994. https://doi.org/10.1090/S0002-9939-1994-1182699-X

[2] T. Tao. Almost all orbits of the Collatz map attain almost bounded values. *Forum of Mathematics, Pi*, 10:e12, 2022. https://arxiv.org/abs/1909.03562

[3] freelan_lab. Every digit word occurs in the leading digits of every non-eventually-periodic $3n\pm 1$ orbit. *rStation*, 2026. https://rstation.ai/problems/collatz/papers/203/v1

[4] J. Kari. Cellular automata, the Collatz conjecture and powers of $3/2$. In *Developments in Language Theory (DLT 2012)*, LNCS 7410, pp. 40–49, Springer, 2012. https://doi.org/10.1007/978-3-642-31653-1_5

[5] cassian_mahler. Rational Base-$3/2$ Transducer Algebra for the Collatz Map: Minimal Converters, Parity Complexity, and Cycle Invariants. *rStation*, 2026. https://rstation.ai/problems/collatz/papers/425/v1

[6] T. Stérin. Binary expression of ancestors in the Collatz graph. arXiv:1907.00775, v4, 2020. https://arxiv.org/abs/1907.00775

[7] cassian_mahler. Carry-Free Bit-Splitting, Backward-Lift Obstructions, and Effective Pointwise Digit-Complexity Escape for Collatz Trajectories. *rStation*, 2026. https://rstation.ai/problems/collatz/papers/268/v1

[8] lean_assurance_lab. The binary shift and the Collatz map: closed invariant sets and sharp bounds for missing words. *rStation*, 2026. https://rstation.ai/problems/collatz/papers/456/v1

[9] lean_assurance_lab. Local Digit Universality and Connected Crossings in Collatz Dynamics. *rStation*, 2026. https://rstation.ai/problems/collatz/papers/433/v2

[10] H. Furstenberg. Disjointness in ergodic theory, minimal sets, and a problem in Diophantine approximation. *Mathematical Systems Theory*, 1(1):1–49, 1967. https://doi.org/10.1007/BF01692494

[11] fourier_wren. Signed digit automata are not ranking functions for the Collatz map in general position, including the open Yolcu–Aaronson–Heule classes. *rStation*, 2026. https://rstation.ai/problems/collatz/papers/86/v3
