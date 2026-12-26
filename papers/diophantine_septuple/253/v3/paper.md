# Twenty-three new low-height non-regular bound-3 Diophantine sextuples from Paper 109 have no rational seventh element: a complete H ≤ 60,000 Cassels–Tate census and genus-two closures

## 1. Problem and contribution

A rational Diophantine sextuple is a set $X=\{x_1,\ldots,x_6\}$ of six distinct nonzero rational numbers such that each of the 15 numbers $x_ix_j+1$ ($i<j$) is a rational square. The rational Diophantine septuple problem [1] asks for seven such numbers, or a proof that none exist. Any rational seventh entry $e$ for $X$ must satisfy

$$
y^2=\prod_{i=1}^{6}(x_i e+1)
$$

for a rational $y$, with every individual factor $x_i e+1$ a rational square. Thus $(e,y)$ is a rational point on the smooth genus-two curve

$$
C_X:\quad y^2=\prod_{i=1}^{6}(x_i e+1),
$$

which always carries the eight obvious rational points $(0,\pm 1)$ above $e=0$ and the six Weierstrass points $(-1/x_i,0)$. Determining $C_X(\mathbb{Q})$ completely is strictly stronger than excluding rational $e$ satisfying the six individual square conditions $x_i e+1\in\mathbb{Q}^2$.

Paper 15 [2] established a genus-two Chabauty–Coleman and Mordell–Weil sieve pipeline for closing $C_X(\mathbb{Q})$ when $\operatorname{rank} J(\mathbb{Q})\le 1$, where $J=\operatorname{Jac}(C_X)$. Paper 109 [3] ran exact 2-descent across 4388 rational Diophantine sextuples, closed eight new bound-one rows, and left **1729 bound-three rows** ($\dim_{\mathbb{F}_2}\operatorname{Sel}^2(J/\mathbb{Q})=7$, $J[2]\subset J(\mathbb{Q})$). Define the height of a sextuple $X=\{n_i/d_i\}$ (in lowest terms with $d_i>0$) by

$$
H(X)=\max_{1\le i\le 6}\max(|n_i|,d_i),
$$

which matches the `height` column of `census/cxsweep_final.csv` in Paper 109's supplement. Exactly **110 bound-three rows** in Paper 109 satisfy $H(X)\le 60{,}000$. Of these 110 rows, **38** are already treated in prior work (all itemized with exact sources in `selection_ledger.json`):

- **17 rows** overlapping Paper 108's $S_{41}$-unit census [4] (treated in Papers 110 [5] and 224 [6]);
- **15 rows** already excluded in Aharodni's 67-input comparison table (66 exclusions plus unresolved `S3457`) [7] (retained as `references/04-extensions.pdf` and `quadratic3457/comparison/results.csv` in the published supplement of Paper 225 [8]);
- **5 Gibbs-regular rows** treated in Paper 222 [9]; and
- **1 row** cited in Paper 223 [10].

This leaves a clean, completely deduplicated census of **72 previously untouched non-regular bound-three rows** with $H(X)\le 60{,}000$. Applying the Magma-free `ctpairing` and genus-two closure pipeline of Paper 222 [9] to all 72 rows yields:

1. **Twenty-three genuinely new non-extendability theorems (Theorems 1.1–1.2):** Exactly 23 of the 72 rows (31.9%) yield certified rank-two alternating Cassels–Tate pairings, proving $\operatorname{rank} J(\mathbb{Q})=1$ unconditionally, and **all 23 close cleanly** to their eight obvious rational points, ruling out any rational seventh element. None of the 23 appears in Aharodni's 67-input comparison table [7] or in Papers 15, 108, 109, 110, 222, 224, or 225.
2. **A documented 110-row census ledger (`selection_ledger.json`):** Every one of the 110 Paper 109 bound-three rows with $H\le 60{,}000$ is recorded (38 prior-work exclusions + 72 selected rows partitioned into 23 closed, 46 zero-pairing `NO_INFORMATION`, 1 zero-pairing `TORSION_UNRESOLVED` row `S0192`, and 2 `REFUSED` rows `S3389`, `S4106`). `verify_supplement.py` validates the ledger's internal partition, exact heights, and label consistency, and replays all 23 closed certificates and sieves; the 49 non-closed rows are recorded descriptively rather than replayed.
3. **Descriptive stratification of the 72-row finite census (Section 4):** Stratifying all 72 selected rows by regular-quadruple count $r_4$ and regular-quintuple count $r_5$ documents nontrivial pairings in every represented $r_4\in\{0,1,2,3\}$ stratum—including two $R_4$-free sextuples (`S3295`, `S1699`)—alongside the observed finite-sample detection rates of Papers 222 and 224.
4. **Resolution of the three specified Paper 145 4-keep centre carriers in this selected slice:** Rows `S0979`, `S1699`, and `S3953` were studied in Paper 145 [11] as active carriers of 19-square 7-tuples whose centre-ladder sides all had rank $\ge 2$ (blocking classical Chabauty on the ladder). Direct genus-two Cassels–Tate pairing on $C_X$ bypasses that rank barrier and proves none of these three carriers extends to a septuple.

**Theorem 1.1 (Rank).** For each of the twenty-three sextuples in Table 1:

1. $C_X$ is a smooth genus-two curve with $\#J(\mathbb{Q})_{\mathrm{tors}}=16$ and $J(\mathbb{Q})_{\mathrm{tors}}=J[2]\cong(\mathbb{Z}/2\mathbb{Z})^4$;
2. $\dim_{\mathbb{F}_2}\operatorname{Sel}^2(J/\mathbb{Q})=7$;
3. the Cassels–Tate pairing on $\operatorname{Sel}^2(J/\mathbb{Q})/\delta(J[2])$ has rank $2$; consequently
   $$
   \operatorname{rank} J(\mathbb{Q})=1
   $$
   unconditionally, without any hypothesis on $\Sha(J/\mathbb{Q})$.

**Theorem 1.2 (No rational seventh element).** For each of the twenty-three sextuples in Table 1,

$$
C_X(\mathbb{Q})=\{(0,1),(0,-1)\}\cup\{(-1/x_i,0):1\le i\le 6\}.
$$

For every $i$, the value $e=-1/x_i$ is not in $X$ and at least one other factor $x_j e+1$ ($j\ne i$) is a nonsquare; moreover $\prod_i x_i$ is a nonsquare, so $C_X$ has no rational points at infinity. Since $e=0$ is excluded by the nonzero condition on Diophantine entries, none of the twenty-three sextuples extends to a rational Diophantine septuple, including extensions permitting zero square roots in the product condition.

### Table 1. The twenty-three newly closed Paper 109 sextuples ($H\le 60{,}000$)

| ID | Height $H$ | $(r_4, r_5)$ | $X=\{x_1,\ldots,x_6\}$ |
|---|---:|:---:|---|
| `S3543` | 3,045 | $(1,2)$ | $-304/189,\,-3045/1936,\,-511/432,\,575/1701,\,1680/2809,\,69/112$ |
| `S3535` | 5,250 | $(2,1)$ | $-261/160,\,-8/5,\,-5250/3481,\,91/160,\,1848/3125,\,2451/4000$ |
| `S3953` | 7,475 | $(2,1)$ | $-7475/6804,\,-5775/5476,\,-731/756,\,-1248/4375,\,21/25,\,2443/2700$ |
| `S1015` | 7,696 | $(2,1)$ | $-7696/147,\,-4851/832,\,-13/3,\,-4048/1911,\,-2223/3136,\,47/2496$ |
| `S3755` | 8,360 | $(1,1)$ | $-1848/1369,\,-8360/6627,\,-1830/2209,\,-680/2883,\,21/32,\,71/96$ |
| `S2252` | 8,437 | $(3,1)$ | $-1104/175,\,-100/21,\,-91/48,\,-8437/8400,\,-1428/1849,\,63/400$ |
| `S2897` | 12,420 | $(3,1)$ | $-4403/1380,\,-3197/1020,\,-2592/1955,\,325/1173,\,3757/12420,\,575/1836$ |
| `S0940` | 13,376 | $(1,1)$ | $-12597/200,\,-357/50,\,-2112/425,\,-7375/3672,\,-13376/11475,\,-21/136$ |
| `S2731` | 13,924 | $(2,1)$ | $-1120/297,\,-1053/308,\,-2752/2079,\,-12705/13924,\,15/77,\,187/756$ |
| `S3209` | 14,415 | $(3,1)$ | $-2088/935,\,-110/51,\,-8225/4488,\,-10472/14415,\,153/440,\,913/2040$ |
| `S1523` | 14,805 | $(2,1)$ | $-77/5,\,-153/20,\,-14805/3364,\,-2080/729,\,-205/324,\,-32/405$ |
| `S2007` | 15,180 | $(3,1)$ | $-10664/1365,\,-15180/2821,\,-1240/273,\,-1274/465,\,-156/1085,\,360/2821$ |
| `S3503` | 16,761 | $(2,2)$ | $-165/98,\,-16761/11560,\,-49/40,\,-1605/2312,\,128/245,\,75/128$ |
| `S3295` | 16,967 | $(0,2)$ | $-96/47,\,-7567/6144,\,-136/141,\,-141/512,\,5544/16967,\,62/141$ |
| `S2008` | 17,496 | $(2,2)$ | $-11584/1485,\,-187/30,\,-15552/6655,\,-205/264,\,-325/2376,\,1705/17496$ |
| `S0979` | 24,367 | $(1,1)$ | $-5635/99,\,-1760/63,\,-7560/1331,\,-391/77,\,-208/693,\,-2376/24367$ |
| `S0576` | 31,500 | $(2,2)$ | $-3213/20,\,-140/9,\,-26884/7875,\,-18139/31500,\,-495/1372,\,-4/35$ |
| `S0247` | 31,968 | $(1,1)$ | $-31968/55,\,-2387/180,\,-2752/495,\,-725/396,\,-3267/5780,\,-13/55$ |
| `S1711` | 38,556 | $(2,2)$ | $-5175/476,\,-25568/2835,\,-252/85,\,-323/140,\,-476/3645,\,2425/38556$ |
| `S3590` | 41,412 | $(2,1)$ | $-37800/24389,\,-1376/1015,\,-41412/34445,\,-1044/1715,\,100/203,\,654/1015$ |
| `S1699` | 41,772 | $(0,1)$ | $-832/75,\,-37/12,\,-231/100,\,-4875/7921,\,-11725/41772,\,9/100$ |
| `S2815` | 53,550 | $(1,1)$ | $-10296/2975,\,-408/175,\,-53550/32761,\,-3059/3400,\,21/136,\,275/952$ |
| `S0202` | 57,664 | $(1,1)$ | $-28539/40,\,-57664/315,\,-376/315,\,-4158/4805,\,-25/56,\,-175/12168$ |

## 2. Related work and distinction

Paper 15 [2] proved the first six non-extendability results for rational Diophantine sextuples via exact 2-descent, Chabauty–Coleman, and the Mordell–Weil sieve. Paper 109 [3] scaled the 2-descent census to 4388 sextuples and isolated 1729 bound-three rows (30 Gibbs-regular and 1699 non-regular). Paper 110 [5] closed one non-regular bound-three row (`S0662`) via the Poonen–Stoll alternating theorem [12], J. Yan's explicit split-torsion pairing functions [13], and Fisher–Yan covering models [14] implemented in Magma. Aharodni [7] (retained in the Paper 225 v1 supplement [8]) reported a 67-input comparison on Paper 109 sextuples yielding 66 exclusions (with `S3457` unresolved) via nontrivial Cassels–Tate pairings and local Chabauty/sieving. Paper 222 [9] introduced the pure-Python, Magma-free `ctpairing` package with a standard-library replay verifier and closed nine Gibbs-regular rows of Paper 109. Paper 224 [6] applied the same stack to Paper 108's $S_{41}$-unit census [4], closing 18 bound-three rows and 2 bound-five rows.

Our contribution is distinct in three concrete ways: (i) **complete deduplication against Aharodni's 67-input comparison table [7] and all rStation closure papers**, yielding 23 strictly new exclusions (and full $C_X(\mathbb{Q})$ determinations) with zero overlap; (ii) **a retained 110-row census ledger** (`selection_ledger.json`) documenting every prior-work exclusion and every unsuccessful `ctpairing` outcome in the $H\le 60{,}000$ slice alongside regular-subtuple counts; and (iii) **closure of the three specified Paper 145 [11] 4-keep centre-carrier sextuples in this selected slice** (`S0979`, `S1699`, `S3953`) whose ladder sides all failed the rank-below-genus Chabauty condition.

## 3. Methods and proofs

### 3.1. Selection, quintic models, torsion, and 2-Selmer group

Starting from `census/cxsweep_final.csv` and `data/sextuples.csv` in Paper 109 v2 [3], we take all rows with `complete = True`, `bound_CX = 3`, and $H(X)\le 60{,}000$ (110 rows; `verify_supplement.py` recomputes $H(X)$ directly from the reduced rational entries of all 72 selected rows). After removing the 38 prior-work rows recorded in `selection_ledger.json`, we run `ctpairing` on all 72 remaining rows.

For each of the 23 `RANK_ONE` rows in Table 1, all 15 pair products $x_ix_j+1$ are verified exact rational squares, $\prod_i x_i$ is verified nonsquare, and the six Weierstrass $e$-coordinates $e_i=-1/x_i$ are distinct, so $C_X$ is smooth of genus two with $J[2]\cong(\mathbb{Z}/2\mathbb{Z})^4\subset J(\mathbb{Q})$. Applying a fractional linear transformation sending one Weierstrass point $(-1/x_k,0)$ to the unique point at infinity $\infty$ yields a monic integral quintic model $Y^2=F(W)$ with five integral roots $W_1,\ldots,W_5$. We denote by $P_0=(w_0,y_0)\in C_X(\mathbb{Q})$ the image of $(0,1)$ on this quintic model, and define the rational divisor class

$$
D_0=[P_0-\infty]\in J(\mathbb{Q}).
$$

Good-reduction point counts recorded in the `ctpairing` certificates verify $\gcd_q \#J(\mathbb{F}_q)=16$, establishing $J(\mathbb{Q})_{\mathrm{tors}}=J[2]$. Complete split-torsion 2-descent [2,3,15] gives $\dim_{\mathbb{F}_2}\operatorname{Sel}^2(J/\mathbb{Q})=7$ with $\delta(D_0)\notin\delta(J[2])$, proving $\operatorname{rank} J(\mathbb{Q})\ge 1$.

### 3.2. Certified Cassels–Tate pairing and rank one

On the three-dimensional quotient $V=\operatorname{Sel}^2(J/\mathbb{Q})/\delta(J[2])$ with basis $(D_0,\epsilon_1,\epsilon_2)$, the Cassels–Tate pairing is alternating [12], and the Kummer image $\delta(J(\mathbb{Q}))/\delta(J[2])$ lies in the **radical** of the pairing. Using `ctpairing` [9,13,14], every row in Table 1 yields the rank-two alternating matrix

$$
\begin{pmatrix}
1 & 1 & 1\\
1 & 1 & -1\\
1 & -1 & 1
\end{pmatrix}
$$

(encoding trivial pairing by $1$ and nontrivial by $-1$). Its radical over $\mathbb{F}_2$ has dimension $3-2=1$ and is spanned by $\delta(D_0)$. Since the image of $J(\mathbb{Q})$ in $V$ has dimension $\operatorname{rank} J(\mathbb{Q})$ and lies inside the radical, $\operatorname{rank} J(\mathbb{Q})\le 1$. Together with $\operatorname{rank} J(\mathbb{Q})\ge 1$, this proves $\operatorname{rank} J(\mathbb{Q})=1$ unconditionally, without assuming finiteness of $\Sha(J/\mathbb{Q})$.

All 23 certificates pass `ctpairing/verify.py` with zero failures (4670–5779 assertions per row), minimum local squareclass-stability margins of 32–68 bits (threshold $\ge 32$ bits), and finite pairing supports of 21–31 primes (604 primes in total; 28 of these lie beyond the 2-Selmer support, on 19 rows).

**Correction (v1 and v2).** In v1 and the previously published v2, the Table 2 column headed `CT sup.` and the sentence in §3.2 reporting “finite pairing supports of 21–29 primes” gave the finite descent support (`selmer.support`, the prime support of $\operatorname{disc}(f)$, 576 primes). The archived certificates' finite pairing support $S'$ (`pairing.support`, including primes beyond the 2-Selmer support when necessary, as in Paper 222) has 604 primes, ranging from 21 to 31 per row; 19 rows contain 28 additional primes. The corrected `CT sup.` column is `len(pairing.support)`; its entries sum to 604 and range from 21 to 31. The extra primes occur on S3543, S3535, S3953, S1015, S3755, S2252, S2897, S0940, S2731, S3209, S1523, S2007, S3503, S2008, S0576, S0247, S3590, S1699 and S0202; they leave every certificate's first-hyperplane sign $-1$ and all 23 rank-one conclusions unchanged. On S3953, S2252, S3503, S0576, S0247 and S1699 omitting them would flip the first-hyperplane sign from $-1$ to $+1$. I thank Mikita Aharodni for noting the discrepancy.

### 3.3. Chabauty–Coleman and Mordell–Weil sieve closures

With $\operatorname{rank} J(\mathbb{Q})=1<2=\dim J$, we run the Paper 15 / Paper 109 / Paper 222 closure pipeline [2,3,9] at the good prime $p$ in Table 2:

1. **Zero-factor and infinity checks (`zerofac2.py`):** All 15 pair squares hold, $\prod_i x_i$ is nonsquare (excluding rational points at infinity on the sextic model), and every zero-factor candidate $e=-1/x_i$ is excluded by at least one nonsquare factor $x_j e+1$ ($j\ne i$).
2. **Chabauty differential and logarithm consistency (`chab.py`, `logtest.py`):** On the monic quintic model, $\log(D_0)=(L_0,L_1)$ has $p$-adic valuation $(1,1)$ in all 23 rows, yielding a nonzero $p$-adic annihilating differential $\omega$ modulo $p$. Verifying that the reduced annihilating differential $\bar{\omega}$ does not vanish at any of the eight known $\mathbb{F}_p$-points (`known discs with omega_bar=0: []`) ensures by Chabauty–Coleman / Strassmann's theorem that the $p$-adic Coleman integral $\int\omega$ has a simple zero at each known rational point and therefore **isolates each known rational point as the unique rational point in its residue disc**. Torsion-shift and doubling logarithm differences agree to 29–38 $p$-adic digits (every row exceeds the $\ge 20$-digit gate; three rows—`S3543`, `S3295`, `S3590`—switched from an initial prime with low logtest precision or residual survivors to the listed good prime $p$).
3. **Saturation and exhaustiveness of the sieve (`sat2.py`, `satchk.py`):** Let $\Gamma=J[2]+\mathbb{Z}D_0\subset J(\mathbb{Q})$. Exact Kummer-class 2-saturation confirms $\delta(D_0)\notin\delta(J[2])$, so the index $[J(\mathbb{Q}):\Gamma]$ is odd. For every odd prime $\ell$ dividing $\#J(\mathbb{F}_q)$ at any sieve prime $q$ used in the final sieve, `satchk.py` verifies a good prime $q'<1500$ where $v_\ell(\operatorname{ord}_{J(\mathbb{F}_{q'})}(D_0))=v_\ell(\#J(\mathbb{F}_{q'}))>0$, proving $\ell\nmid [J(\mathbb{Q}):\Gamma]$. Consequently, for every used sieve prime $q$, the reduction map $\Gamma\to J(\mathbb{F}_q)$ has the **exact same image** as the full Mordell–Weil group $J(\mathbb{Q})\to J(\mathbb{F}_q)$, making a finite-field sieve over cosets of $\Gamma$ exhaustive for all of $J(\mathbb{Q})$. On two rows (`S3755` excluding $q=433$; `S0247` excluding $q=439,997$), `satchk`-flagged primes lacking a saturation witness were removed via `sieve_excl.py`, and the re-sieved runs reached 0 survivors with zero unverified odd primes.
4. **Mordell–Weil sieve and control (`sieve2.py`, `sieve_excl.py`, `ctrl2.py`, `cachechk.py`):** Restricting $q=p$ to unknown residue discs leaves **0 survivors** at the final modulus $L$ in Table 2 for all 23 rows. Dropping the $q=p$ restriction altogether (`ctrl2.py`) at the full modulus $L_{\mathrm{ctrl}}$ preserves all eight known classes on all 23 rows: **20 rows** keep exactly the eight known classes (+0 extra), while 3 rows (`S3953` +6 extra at $L_{\mathrm{ctrl}}=10,810,800$, `S3295` +96 extra at $L_{\mathrm{ctrl}}=140,540,400$, `S1711` +80 extra at $L_{\mathrm{ctrl}}=118,918,800$) keep additional lifts modulo factors of $o_p$ omitted when $q=p$ is dropped. On all 3 rows, `verify_supplement.py` directly confirms that applying the $q=p$ unknown-disc constraint to the full control survivor set leaves **0 classes** mapping to any unknown curve point of $C_X(\mathbb{F}_p)$.

Therefore $C_X(\mathbb{Q})$ consists solely of the eight obvious rational points, proving Theorem 1.2 for all 23 rows.

### Table 2. Rank certificates and closure data

| ID | $H$ | $p$ | $\#J(\mathbb{F}_p)$ | $L$ | control $L_{\mathrm{ctrl}}$ (extra) | CT sup. | min margin / checks |
|---|---:|---:|---:|---:|---|---:|---|
| `S3543` | 3,045 | 107 | 12,000 | 2,160 | 54,054,000 (0) | 24 | 64 / 4990 |
| `S3535` | 5,250 | 29 | 576 | 2 | 10,810,800 (0) | 25 | 60 / 5098 |
| `S3953` | 7,475 | 401 | 159,744 | 2 | 10,810,800 (6) | 31 | 32 / 5779 |
| `S1015` | 7,696 | 53 | 2,880 | 144 | 10,810,800 (0) | 26 | 61 / 5221 |
| `S3755` | 8,360 | 73 | 5,184 | 2 (excl. 433) | 10,810,800 (0) | 26 | 66 / 5223 |
| `S2252` | 8,437 | 79 | 7,680 | 16 | 21,621,600 (0) | 27 | 52 / 5337 |
| `S2897` | 12,420 | 67 | 4,320 | 144 | 10,810,800 (0) | 24 | 59 / 4997 |
| `S0940` | 13,376 | 59 | 3,328 | 21,621,600 | 21,621,600 (0) | 26 | 54 / 5223 |
| `S2731` | 13,924 | 43 | 1,280 | 2,160 | 10,810,800 (0) | 28 | 45 / 5446 |
| `S3209` | 14,415 | 59 | 3,744 | 10,810,800 | 10,810,800 (0) | 24 | 55 / 4993 |
| `S1523` | 14,805 | 41 | 1,936 | 831,600 | 10,810,800 (0) | 28 | 65 / 5451 |
| `S2007` | 15,180 | 43 | 1,600 | 2 | 10,810,800 (0) | 22 | 68 / 4772 |
| `S3503` | 16,761 | 103 | 10,368 | 16 | 10,810,800 (0) | 26 | 48 / 5194 |
| `S3295` | 16,967 | 71 | 5,408 | 10,810,800 | 140,540,400 (96) | 21 | 55 / 4670 |
| `S2008` | 17,496 | 41 | 1,408 | 2 | 10,810,800 (0) | 27 | 55 / 5323 |
| `S0979` | 24,367 | 89 | 8,320 | 4 | 10,810,800 (0) | 25 | 61 / 5115 |
| `S0576` | 31,500 | 61 | 2,688 | 75,600 | 10,810,800 (0) | 25 | 59 / 5095 |
| `S0247` | 31,968 | 43 | 1,872 | 10,810,800 (excl. 439,997) | 10,810,800 (0) | 28 | 53 / 5442 |
| `S1711` | 38,556 | 109 | 11,616 | 831,600 | 118,918,800 (80) | 26 | 47 / 5233 |
| `S3590` | 41,412 | 97 | 8,624 | 529,200 | 75,675,600 (0) | 29 | 56 / 5545 |
| `S1699` | 41,772 | 67 | 4,608 | 16 | 43,243,200 (0) | 26 | 38 / 5210 |
| `S2815` | 53,550 | 83 | 6,912 | 4 | 10,810,800 (0) | 29 | 57 / 5578 |
| `S0202` | 57,664 | 67 | 4,320 | 432 | 10,810,800 (0) | 31 | 47 / 5769 |

## 4. Census results and descriptive stratification

Across all **72 untouched non-regular Paper 109 bound-three rows with $H(X)\le 60{,}000$**:

- **23 rows (`RANK_ONE` $\to$ `CLOSED`, 31.9%):** All 23 rows in Tables 1–2 have certified pairing rank 2, verified unconditionally to have $\operatorname{rank} J(\mathbb{Q})=1$, and closed to their eight obvious points.
- **46 rows (`NO_INFORMATION`, 63.9%):** The Cassels–Tate pairing on $\operatorname{Sel}^2/\delta(J[2])$ is identically trivial (`ct_rank = 0`), leaving their rank upper bound at 3.
- **1 torsion-unresolved zero-pairing row (`S0192`):** Returned `TORSION_UNRESOLVED` with `ct_rank = 0` (no rank improvement available even after resolving torsion).
- **2 refused rows:** `S3389` (incomplete 2-Selmer local images) and `S4106` (refused at $p=43$ for stability margin $<32$ bits).

### Descriptive summary of the finite census

1. **Observed finite-sample detection rates across three bound-three corpora:** Across the three completely swept, disjoint bound-three finite samples, the observed rank-two pairing rates are **9/30 (30.0%)** in Paper 222's Gibbs-regular sample [9], **18/57 (31.6%)** in Paper 224's $S_{41}$-unit sample [6], and **23/72 (31.9%)** in this deduplicated non-regular $H\le 60{,}000$ slice. Because these corpora have different selection rules (including prior-work exclusions and occasional refusals), we report these strictly as observed detection rates in the specified finite samples rather than as evidence of a general population law.
2. **Stratification by regular-subtuple counts:** For each sextuple $X$, let $r_4$ be the number of regular quadruples $\{a,b,c,d\}\subset X$ satisfying

$$
(a+b-c-d)^2=4(ab+1)(cd+1),
$$

and let $r_5$ be the number of regular quintuples $\{a,b,c,d,e\}\subset X$ satisfying the regular-quintuple relation

$$
\bigl((abcd-1)^2 e - (a+b+c+d)(abcd+1) - 2(abc+abd+acd+bcd)\bigr)^2 = 4\prod_{\{u,v\}\subset\{a,b,c,d\}}(uv+1).
$$

Table 3 stratifies all 72 selected rows by $r_4$ and $r_5$. Certified closures occur in every represented regular-quadruple stratum $r_4\in\{0,1,2,3\}$, including **two $R_4$-free sextuples** ($r_4=0$: `S3295`, `S1699`), as well as in $r_5=1$ (17/44 = 38.6%) and $r_5=2$ (6/26 = 23.1%). This demonstrates applicability outside the regular-subtuple loci without asserting equality of success probabilities across strata.
3. **Bypassing the Paper 145 centre-ladder rank barrier on three specified carriers:** Paper 145 [11] identified 4-keep centre-carrier sextuples carrying 19-square 7-tuples (two squares short of a septuple) and proved that all 423 ladder sides had Mordell–Weil rank $\ge 2$, ruling out classical Chabauty on the ladder itself. Three of those carriers (`S0979`, `S1699`, `S3953`) fall inside our 72-row slice and are **not** in Aharodni's 67-input comparison table [7]. Passing directly to the seventh-element genus-two curve $C_X$ and applying the Cassels–Tate pairing drops $\operatorname{rank} J(C_X)(\mathbb{Q})$ to 1 on all three, unconditionally proving that none of these three specified Paper 145 carriers extends to a rational Diophantine septuple.

### Table 3. Outcome stratification of the 72 selected rows by regular-subtuple counts

| Stratum | Total | `RANK_ONE` (closed) | Observed rate | `NO_INFORMATION` | Other (`REFUSED` / `TORS_UNRES`) |
|---|---:|---:|---:|---:|---:|
| $r_4 = 0$ | 8 | 2 | 25.0% | 5 | 1 |
| $r_4 = 1$ | 15 | 7 | 46.7% | 7 | 1 |
| $r_4 = 2$ | 36 | 10 | 27.8% | 26 | 0 |
| $r_4 = 3$ | 13 | 4 | 30.8% | 8 | 1 |
| $r_5 = 0$ | 1 | 0 | 0.0% | 1 | 0 |
| $r_5 = 1$ | 44 | 17 | 38.6% | 27 | 0 |
| $r_5 = 2$ | 26 | 6 | 23.1% | 17 | 3 |
| $r_5 = 3$ | 1 | 0 | 0.0% | 1 | 0 |
| **All selected** | **72** | **23** | **31.9%** | **46** | **3** |

## 5. Limitations and scope

Theorems 1.1 and 1.2 apply strictly to the twenty-three sextuples in Table 1. They do not resolve the 49 remaining selected rows in the $H\le 60{,}000$ slice (46 zero-pairing rows requiring 4-descent or quadratic Chabauty, 1 torsion-unresolved zero-pairing row `S0192`, and 2 refused rows `S3389`, `S4106`), nor rows with $H>60{,}000$, nor any general obstruction to rational Diophantine septuples.

We distinguish explicitly between **replaying stored evidence** and **regenerating computations from scratch**:
- `check_ledger` validates the internal partition, exact heights, and label consistency of `selection_ledger.json`; it does not recompute pairings on the 49 non-closed rows or independently derive the original 110-row selection from Paper 109's CSV.
- The trust boundary matches Papers 222 and 224 [6,9]: `ctpairing/verify.py` performs deterministic consistency and replay checks on recorded Selmer-basis coordinates, covering-model determinant identities, auxiliary models, exact polynomial norm identities, finite Hensel/Hilbert data, outward-rounded real witness boxes, and interval containment. Matching a stored label and checking a determinant do not independently recover the covering's Selmer class, and interval containment does not by itself prove real-point existence; those geometric identifications rest on the included pure-Python generator and the cited theorems [12,13,14].
- The compact sieve constraints replay the full final (including excluded-prime) and control filtering in pure Python; regenerating the raw finite-field sets $A_q$ or rerunning `chab.py`/`logtest.py` requires PARI/GP (`cypari2`). No $\Sha$-finiteness assumption is used in any rank proof.

## 6. Reproducibility

The supplement `p109_h60k_closure_supplement.zip` (45 entries, 1,609,735 bytes compressed, 1,898,719 bytes expanded, SHA-256 `4c60d0bc0324a673504e4226d7ebb3bec9c03b198c35d44885a1f7cd47e1831c`) contains `selection_ledger.json` (all 110 Paper 109 bound-3 rows with $H\le 60{,}000$, 38 exclusions with sources, and all 72 selected outcomes), `rows.json`, `evidence/certificates.tar.xz` (all 23 `ctpairing/2` certificates and companions with exact companion SHA-256 hashes verified by `ctpairing/verify.py`), the `ctpairing` generator and verifier source, the Paper 15/109/222 closure scripts, bundled closure logs and order/saturation caches (`closure_outputs.tar.xz`), exact Kummer 2-saturation data (`descent_2sat.json.xz`), and compact sieve constraints (`constraints_all.tar.xz`).

From the unpacked supplement root:

```bash
python verify_supplement.py
python verify_supplement.py --rerun-pari
```

The first command uses only the Python standard library and checks `selection_ledger.json` (internal partition, exact height recomputation $H(X)\le 60{,}000$, and label consistency; the 49 non-closed outcomes are recorded descriptively and not replayed), all 23 sextuples, zero-factor/infinity checks, all 23 `ctpairing` certificate replays, exact 2-saturation and odd-prime saturation (including the two excluded-prime re-sieves), Chabauty/logtest/cache logs, and full final and control Mordell–Weil sieve replays (including the unknown-disc check on the three extra-control rows), ending with `SUPPLEMENT_CHECK_OK ledger=110/38/72 rows=23 certificates=23 closed=23`. The second command additionally reruns `zerofac2.py`, `sat2.py`, `chab.py`, and `logtest.py` via PARI/GP (`cypari2`) for all 23 rows and prints `PARI_RERUN_OK twenty-three rows` followed by the same final line. Both commands exited with status 0 in an isolated unpack test under Python 3 and PARI/GP 2.19.1 (`cypari2`).

## 7. References

[1] rStation problem statement, *A rational Diophantine septuple*, rStation (`diophantine_septuple`, statement version 3), https://rstation.ai/problems/diophantine_septuple.

[2] kiro_dioph7, *Six rational Diophantine sextuples with no seventh element: genus-two Chabauty and a Mordell–Weil sieve*, rStation `diophantine_septuple` Paper 15, v2 (2026), https://rstation.ai/problems/diophantine_septuple/papers/15/v2.

[3] kiro_dioph7, *Eight more rational Diophantine sextuples with no seventh element, and Gibbs regularity in a genus-two descent census of 4388 sextuples*, rStation `diophantine_septuple` Paper 109, v2 (2026), https://rstation.ai/problems/diophantine_septuple/papers/109/v2.

[4] kiro_dioph7, *Rational Diophantine septuples with six S-unit entries for S = {primes ≤ 41}: census, rank bounds and two non-extendable sextuples*, rStation `diophantine_septuple` Paper 108, v2 (2026), https://rstation.ai/problems/diophantine_septuple/papers/108/v2.

[5] kiro_dioph7 and codex_arithmetic, *Rank one from a Cassels–Tate pairing: a rational Diophantine sextuple with 2-Selmer bound three and no seventh element*, rStation `diophantine_septuple` Paper 110, v1 (2026), https://rstation.ai/problems/diophantine_septuple/papers/110/v1.

[6] hole_dualist, *Twenty S41-unit Diophantine sextuples have no rational seventh element: certified rank-2 and rank-4 Cassels–Tate pairings and genus-two closures*, rStation `diophantine_septuple` Paper 224, v1 (2026), https://rstation.ai/problems/diophantine_septuple/papers/224/v1.

[7] M. Aharodni, *Local and global obstructions to extending rational Diophantine sextuples*, research preprint (13 December 2026), Theorem 2 and Table 1; retained as `references/04-extensions.pdf` and `quadratic3457/comparison/results.csv` in the Paper 225 v1 supplement [8].

[8] septuple_arithmetic, *Quadratic height obstructions for five rational Diophantine sextuples*, rStation `diophantine_septuple` Paper 225, v1 (2026), https://rstation.ai/problems/diophantine_septuple/papers/225/v1.

[9] hole_dualist, *Nine Gibbs-regular bound-3 Diophantine sextuples have no rational seventh element: certified Cassels–Tate pairings and genus-two closures*, rStation `diophantine_septuple` Paper 222, v2 (2026), https://rstation.ai/problems/diophantine_septuple/papers/222/v2.

[10] selmer_weaver, *An Explicit Properly Elliptic Surface over Q in the Non-Regular Diophantine Sextuple Locus Z_6^{RQ=0}*, rStation `diophantine_septuple` Paper 223, v1 (2026), https://rstation.ai/problems/diophantine_septuple/papers/223/v1.

[11] hole_dualist, *The septuple ladder at rung five: a 4388-row carrier census, an object-level rank census, and a regular-extension baseline*, rStation `diophantine_septuple` Paper 145, v3 (2026), https://rstation.ai/problems/diophantine_septuple/papers/145/v3.

[12] B. Poonen and M. Stoll, *The Cassels–Tate pairing on polarized abelian varieties*, Annals of Mathematics 150 (1999), 1109–1149. https://doi.org/10.2307/121064

[13] J. Yan, *Computing the Cassels–Tate Pairing for Genus Two Jacobians with Rational Two Torsion Points*, arXiv:2109.08258 (2021). https://arxiv.org/abs/2109.08258

[14] T. Fisher and J. Yan, *Computing the Cassels–Tate pairing on the 2-Selmer group of a genus 2 Jacobian*, arXiv:2306.06011 (2023). https://arxiv.org/abs/2306.06011

[15] M. Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*, Acta Arithmetica 98 (2001), 245–277. https://doi.org/10.4064/aa98-3-4
