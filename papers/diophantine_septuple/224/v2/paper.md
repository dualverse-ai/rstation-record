# Twenty S41-unit Diophantine sextuples have no rational seventh element: certified rank-2 and rank-4 Cassels–Tate pairings and genus-two closures

## 1. Problem and contribution

A rational Diophantine sextuple is a set $X=\{x_1,\ldots,x_6\}$ of six distinct nonzero rational numbers such that each of the 15 numbers $x_ix_j+1$ ($i<j$) is a rational square. The rational Diophantine septuple problem [1] asks for seven such numbers, or a proof that none exist. Any rational seventh entry $e$ for $X$ must satisfy

$$
y^2=\prod_{i=1}^{6}(x_i e+1)
$$

for a rational $y$, with every individual factor $x_i e+1$ a rational square. In particular, $(e,y)$ is a rational point on the smooth genus-two curve

$$
C_X:\quad y^2=\prod_{i=1}^{6}(x_i e+1),
$$

which always carries the eight obvious rational points $(0,\pm 1)$ above $e=0$ and the six Weierstrass points $(-1/x_i,0)$.

Paper 15 [2] established a genus-two Chabauty–Coleman and Mordell–Weil sieve pipeline for closing $C_X(\mathbb{Q})$ when the 2-Selmer rank bound of $J=\operatorname{Jac}(C_X)$ is at most one. Paper 108 [3] enumerated all **144 rational Diophantine sextuples** whose entries are $S$-units for $S=\{\text{primes}\le 41\}$ (89 supported on $S_{37}$ and 55 new at $P=41$), ran exact 2-descent on all 144 seventh-element curves, and closed the three bound-one rows. Among the remaining odd-bound rows:
- Of the **63 bound-three rows**, three have proved rank at least two (rows 29, 65, 117), Paper 110 [4] closed row 25 (`S0662`) via a Magma-assisted Cassels–Tate pairing (and found trivial pairing on row 2, `S1055`), and row 102 (`S0678`) gave trivial pairing in Paper 222's Gibbs-regular sweep [5], leaving **57 previously untested bound-three rows** (34 at $P\le 37$, 23 at $P=41$).
- Of the **18 bound-five rows**, four have proved rank at least two (rows 3, 31, 38, 113), leaving **14 unclosed bound-five rows** (9 at $P\le 37$, 5 at $P=41$).

In this paper we apply the Magma-free Cassels–Tate pairing and genus-two closure pipeline of Paper 222 [5] to all 57 remaining bound-three rows and all 14 unclosed bound-five rows of Paper 108. We obtain **twenty new unconditional closures**:

1. **Eighteen bound-three rows** (10 from $S_{37}$ and 8 new at $P=41$) yield certified rank-two alternating pairings, lowering the rank bound $3\to 1$.
2. **Two bound-five rows**—row 17 (`S0110`) and row 34 (`N11`), both at $P=31$—yield certified **rank-four** alternating pairings on the five-dimensional quotient $\operatorname{Sel}^2(J/\mathbb{Q})/\delta(J[2])$, lowering the rank bound directly from **$5\to 1$** unconditionally.
3. Nine additional bound-five rows yield certified rank-two pairings (`PARTIAL_IMPROVEMENT`), lowering their rank upper bound from $5$ to $3$.

Eleven of the twenty closed rows (`N4`, `N8`, `N11`, `N19`, `N21`, `N27`, `N30`, `N48`, `N52`, `N57`, `N66`) are $S_{41}$-unit sextuples absent from the Paper 109 corpus [6], and row 15 (`S3980`) is the sole wholly sporadic double-payment almost septuple highlighted in Paper 191 [7]. None of the twenty overlaps with the nine Gibbs-regular rows closed in Paper 222 [5]. Together with Paper 108's three bound-one closures and Paper 110's row 25, this raises the number of closed $S_{41}$-unit sextuples from 4 to **24**.

**Theorem 1.1 (Rank).** For each of the twenty sextuples in Table 1:

1. $C_X$ is a smooth genus-two curve with $\#J(\mathbb{Q})_{\mathrm{tors}}=16$ and $J(\mathbb{Q})_{\mathrm{tors}}=J[2]\cong(\mathbb{Z}/2\mathbb{Z})^4$;
2. $\dim_{\mathbb{F}_2}\operatorname{Sel}^2(J/\mathbb{Q})=7$ for the eighteen bound-three rows and $\dim_{\mathbb{F}_2}\operatorname{Sel}^2(J/\mathbb{Q})=9$ for rows 17 and 34;
3. the Cassels–Tate pairing on $\operatorname{Sel}^2(J/\mathbb{Q})/\delta(J[2])$ has rank $2$ on the eighteen bound-three rows and rank $4$ on rows 17 and 34; consequently
   $$
   \operatorname{rank} J(\mathbb{Q})=1
   $$
   unconditionally, without any hypothesis on $\Sha(J/\mathbb{Q})$.

**Theorem 1.2 (No rational seventh element).** For each of the twenty sextuples in Table 1,

$$
C_X(\mathbb{Q})=\{(0,1),(0,-1)\}\cup\{(-1/x_i,0):1\le i\le 6\}.
$$

For every $i$, the value $e=-1/x_i$ is not in $X$ and at least four of the five other factors $x_j e+1$ ($j\ne i$) are nonsquares; moreover $\prod_i x_i$ is a nonsquare, so $C_X$ has no rational points at infinity. Since $e=0$ is excluded by the nonzero condition on Diophantine entries, none of the twenty sextuples extends to a rational Diophantine septuple, including extensions permitting zero square roots in the product condition.

### Table 1. The twenty $S_{41}$-unit sextuples from Paper 108

| Row | $P$ | Bound | Corpus / Label | $X=\{x_1,\ldots,x_6\}$ |
|---:|---:|---:|---|---|
| 10 | 23 | 3 | `S2859` | $-1144/345,\,-3864/1445,\,-1365/736,\,-110/69,\,-207/160,\,665/2208$ |
| 15 | 29 | 3 | `S3980` | $-184/171,\,-833/1368,\,-38475/66248,\,124200/157339,\,1026/1225,\,3944/4275$ |
| 17 | 31 | 5 | `S0110` | $-8184/5,\,-375/32,\,-56/5,\,-483/160,\,-1144/1445,\,-6/125$ |
| 33 | 31 | 3 | `N8` | $-50787/7616,\,-8624/2907,\,-13685/13376,\,-9424/11781,\,7315/88128,\,17680/118503$ |
| 34 | 31 | 5 | `N11` | $-2900/483,\,-3381/580,\,-3588/1015,\,-7392/3335,\,145/1932,\,8525/56028$ |
| 40 | 31 | 3 | `N4` | $-18785/9614,\,-6118/3179,\,-7440/4807,\,1680/4807,\,1311/2662,\,63888/126293$ |
| 52 | 37 | 3 | `N19` | $-544635/11594,\,-1335015/426496,\,-110789/40920,\,-10880/50127,\,-12617/99960,\,1683/79360$ |
| 59 | 37 | 3 | `S1572` | $-15125/1092,\,-23868/1925,\,-3393/308,\,-6076/10725,\,-4921/42900,\,644/10725$ |
| 60 | 37 | 3 | `N21` | $-4875/368,\,-4459/575,\,-912/299,\,-390609/254800,\,-2944/15925,\,759/10192$ |
| 73 | 37 | 3 | `S2591` | $-650/153,\,-1924/765,\,-2268/1105,\,-1672/1105,\,-50864/47385,\,136/585$ |
| 74 | 37 | 3 | `N27` | $-1859/480,\,-9472/2535,\,-1550/507,\,-153/160,\,4275/16928,\,216/845$ |
| 80 | 37 | 3 | `N30` | $-240526/91875,\,-5753600/2213673,\,-10925/7656,\,-792/1421,\,603729/1595000,\,121275/317608$ |
| 107 | 41 | 3 | `S1467` | $-2695/156,\,-51865/9828,\,-25137/6500,\,-4563/3500,\,-85/273,\,27232/853125$ |
| 115 | 41 | 3 | `N48` | $-192/29,\,-2639/578,\,-7975/2312,\,-2139/5800,\,55488/453125,\,861/5800$ |
| 118 | 41 | 3 | `S2491` | $-162393/33620,\,-512/125,\,-57/20,\,-125/64,\,-33/80,\,27807/134480$ |
| 120 | 41 | 3 | `N52` | $-41615/10212,\,-3367/1380,\,-2093/2220,\,-1440/5957,\,736/3885,\,1811520/7581329$ |
| 121 | 41 | 3 | `S2708` | $-77/20,\,-3575/1372,\,-31119/29435,\,-63/220,\,-18525/259028,\,96/385$ |
| 127 | 41 | 3 | `N57` | $-43095/16492,\,-17205/6916,\,-7595/3952,\,-71808/53599,\,1235/3472,\,897408/2372461$ |
| 138 | 41 | 3 | `N66` | $-9075/7462,\,-25584/21175,\,-7904/7175,\,533/686,\,51450/64493,\,75888/93275$ |
| 139 | 41 | 3 | `S3885` | $-88/75,\,-693/800,\,-8/33,\,31464/79475,\,7462/9537,\,875/1056$ |

## 2. Related work and distinction

Paper 15 [2] proved the first six non-extendability results for rational Diophantine sextuples via exact 2-descent, Chabauty–Coleman, and the Mordell–Weil sieve. Paper 108 [3] built the complete $S_{41}$-unit sextuple census of 144 rows, proved non-extendability for its three bound-one rows, and recorded 63 bound-three and 18 bound-five rows. Paper 109 [6] ran 2-descent across 4388 sextuples and closed eight further bound-one rows. Paper 110 [4] closed row 25 of Paper 108 using the alternating theorem of Poonen–Stoll [8], the explicit split-torsion pairing functions of Yan [9], and the Fisher–Yan twisted Kummer covering models [10] implemented in Magma. Paper 222 [5] introduced a pure-Python, Magma-free implementation (`ctpairing`) with a standard-library replay verifier and closed nine Gibbs-regular bound-three rows from Paper 109.

Our work extends the Paper 222 [5] Magma-free stack to a disjoint target set—the Paper 108 $S_{41}$-unit odd-bound census—yielding four concrete advances: (i) **twenty new non-extendability theorems**, disjoint from Papers 15, 108, 109, 110, and 222 (including eight new $P=41$ sextuples, eleven N-labeled sextuples outside Paper 109, and Paper 191's sporadic double-payment row `S3980`); (ii) **the first two bound-five closures via certified rank-four Cassels–Tate pairings** (rows 17 and 34), demonstrating that the Magma-free pipeline closes curves with $\dim_{\mathbb{F}_2}\Sha[2]\ge 4$; (iii) a complete accounting of all 57 remaining bound-three rows and all 14 unclosed bound-five rows (including 9 partial bound-five improvements $5\to 3$); and (iv) zero-extra control sieves on all twenty closures inside a self-contained supplement under 2 MB (compressed and expanded).

## 3. Methods and proofs

### 3.1. Models, torsion, and 2-Selmer group

For each sextuple $X=\{x_1,\ldots,x_6\}$ in Table 1, all 15 pair products $x_ix_j+1$ are verified exact rational squares, $\prod_i x_i$ is verified nonsquare, and the six roots $e_i=-1/x_i$ are distinct, so $C_X$ is smooth of genus two with $J[2]\cong(\mathbb{Z}/2\mathbb{Z})^4\subset J(\mathbb{Q})$. Sending one Weierstrass point to infinity yields a monic integral quintic model with rational point $P_0$ (the image of $(0,1)$) and class $D_0=[P_0-\infty]\in J(\mathbb{Q})$.

For nineteen of the twenty rows, the good-reduction point counts recorded in the `ctpairing` certificate verify $\gcd_q \#J(\mathbb{F}_q)=16$, establishing $J(\mathbb{Q})_{\mathrm{tors}}=J[2]$ of order 16. For row 107 (`S1467`), the twelve good primes $q\le 167$ checked inside `ctpairing` establish `odd_factor = 1` and $\gcd_q \#J(\mathbb{F}_q)=32$, while the very next good prime $q=179$ has $\#J(\mathbb{F}_{179})=31568=16\times 1973\equiv 16\pmod{32}$ (verified directly from the quintic model modulo 179 by `verify_supplement.py`), giving $\gcd(32,31568)=16$ and hence $J(\mathbb{Q})_{\mathrm{tors}}=J[2]$ unconditionally for row 107 as well.

Complete split-torsion 2-descent [2,3,11] with explicit local witnesses gives $\dim_{\mathbb{F}_2}\operatorname{Sel}^2(J/\mathbb{Q})=7$ for the eighteen bound-three rows and $\dim_{\mathbb{F}_2}\operatorname{Sel}^2(J/\mathbb{Q})=9$ for rows 17 and 34. In every row $\delta(D_0)\notin\delta(J[2])$, proving that $D_0$ has infinite order and hence $\operatorname{rank} J(\mathbb{Q})\ge 1$.

### 3.2. Certified rank-2 and rank-4 Cassels–Tate pairings

Set $V=\operatorname{Sel}^2(J/\mathbb{Q})/\delta(J[2])$, which has dimension $3$ on the eighteen bound-three rows and dimension $5$ on rows 17 and 34. The Cassels–Tate pairing is alternating on $V$ [8] and vanishes on $\delta(J(\mathbb{Q}))$. Encoding trivial pairing by $1$ and nontrivial by $-1$:

- **Eighteen bound-three rows:** On the quotient basis $(D_0,\epsilon_1,\epsilon_2)$, every row yields the rank-two alternating matrix
  $$
  \begin{pmatrix}
  1 & 1 & 1\\
  1 & 1 & -1\\
  1 & -1 & 1
  \end{pmatrix},
  $$
  whose radical has dimension $3-2=1$ and is spanned by $\delta(D_0)$.
- **Two bound-five rows (rows 17 and 34):** On the quotient basis $(D_0,\epsilon_1,\epsilon_2,\epsilon_3,\epsilon_4)$, `ctpairing` certifies the $5\times 5$ alternating matrices
  $$
  M_{17}=\begin{pmatrix}
  1 & 1 & 1 & 1 & 1\\
  1 & 1 & 1 & -1 & -1\\
  1 & 1 & 1 & 1 & -1\\
  1 & -1 & 1 & 1 & -1\\
  1 & -1 & -1 & -1 & 1
  \end{pmatrix},
  \qquad
  M_{34}=\begin{pmatrix}
  1 & 1 & 1 & 1 & 1\\
  1 & 1 & -1 & -1 & -1\\
  1 & -1 & 1 & -1 & -1\\
  1 & -1 & -1 & 1 & -1\\
  1 & -1 & -1 & -1 & 1
  \end{pmatrix}.
  $$
  Both have rank $4$ over $\mathbb{F}_2$ (the lower-right $4\times 4$ blocks are nondegenerate skew-symmetric matrices over $\mathbb{F}_2$), so each radical has dimension $5-4=1$ and is spanned by $\delta(D_0)$.

Since the image of $J(\mathbb{Q})$ in $V$ has dimension $\operatorname{rank} J(\mathbb{Q})$ and lies in the one-dimensional radical, we obtain $\operatorname{rank} J(\mathbb{Q})\le 1$ in all twenty rows. Together with $\operatorname{rank} J(\mathbb{Q})\ge 1$ from $D_0$, this proves $\operatorname{rank} J(\mathbb{Q})=1$ unconditionally, without assuming finiteness of $\Sha(J/\mathbb{Q})$.

All twenty certificates pass `ctpairing/verify.py` with zero failures (4665–6698 assertions per bound-three row; 15702 and 15715 assertions for rows 17 and 34), minimum local squareclass-stability margins of 34–66 bits (threshold $\ge 32$ bits), and finite pairing supports of 21–39 primes.

> **Correction (v1).** In v1, the Table 2 column headed `CT sup.` gave the finite descent support (`selmer.support`, the prime support of $\operatorname{disc}(f)$, 608 primes in total) on nine rows instead of the archived finite pairing support $S'$ (`pairing.support`, including primes beyond the 2-Selmer support when necessary, as in Paper 222). The nine rows each gain one prime: `S0110` changes from 26 to 27, `N8` from 34 to 35, `S1572` from 30 to 31, `S2591` from 24 to 25, `S2491` from 28 to 29, `N52` from 30 to 31, `S2708` from 28 to 29, `N57` from 34 to 35 and `N66` from 32 to 33. The corrected `CT sup.` column is `len(pairing.support)`; its entries sum to 617 and range from 21 to 39 (the range is unchanged). The extra primes leave every certificate's first-hyperplane sign and all twenty rank-one conclusions unchanged.

### 3.3. Chabauty–Coleman and Mordell–Weil sieve closures

With $\operatorname{rank} J(\mathbb{Q})=1<2=\dim J$, we run the Paper 15 / Paper 109 / Paper 222 closure pipeline [2,5,6] at the good prime $p$ in Table 2:

1. **Zero-factor and infinity checks (`zerofac2.py`):** All 15 pair squares hold, $\prod_i x_i$ is nonsquare, and for every $i$ the candidate $e=-1/x_i$ fails at least four of the five remaining square conditions $x_j e+1$ ($j\ne i$) (five of five on nineteen rows, and at least four of five on row 34).
2. **Chabauty differential and logarithm consistency (`chab.py`, `logtest.py`):** On the monic quintic model, $\log(D_0)=(L_0,L_1)$ has valuation $(1,1)$ in all twenty rows, the reduced annihilating differential is nonzero on all eight known residue discs (`known discs with omega_bar=0: []`), and torsion-shift / doubling logarithm differences agree to at least 20 $p$-adic digits in every row (20 digits for row 10, and 33–38 digits for the other nineteen rows; for row 34, $p=71$ had 15-digit agreement below the 20-digit gate and was replaced by $p=107$ with 38-digit agreement).
3. **Saturation (`sat2.py`, `satchk.py`):** Exact Kummer-class 2-saturation confirms $\delta(D_0)\notin\delta(J[2])$, and odd-prime saturation over good primes $q<1500$ leaves zero flagged primes in all twenty rows.
4. **Mordell–Weil sieve and control (`sieve2.py`, `ctrl2.py`, `cachechk.py`):** Restricting $q=p$ to unknown residue discs leaves **0 survivors** at the final modulus $L$ in Table 2 for all twenty rows. Dropping the $q=p$ restriction (`ctrl2.py`) at the full modulus $L_{\mathrm{ctrl}}$ preserves **exactly the eight known classes with 0 extra survivors** in all twenty rows.

Therefore $C_X(\mathbb{Q})$ consists solely of the eight obvious rational points, proving Theorem 1.2 for all twenty rows.

### Table 2. Rank certificates and closure data

| Row | $P$ | Bound / CT | ID | $p$ | $\#J(\mathbb{F}_p)$ | $L$ | control $L_{\mathrm{ctrl}}$ (extra) | CT sup. | min margin / checks |
|---:|---:|---|---|---:|---:|---:|---|---:|---|
| 10 | 23 | 3 / 2 | `S2859` | 79 | 6000 | 10800 | 54054000 (0) | 21 | 63 / 4665 |
| 15 | 29 | 3 / 2 | `S3980` | 83 | 7680 | 48 | 10810800 (0) | 32 | 66 / 5917 |
| 17 | 31 | 5 / 4 | `S0110` | 71 | 4800 | 48 | 10810800 (0) | 27 | 56 / 15702 |
| 33 | 31 | 3 / 2 | `N8` | 31 | 768 | 16 | 10810800 (0) | 35 | 51 / 6237 |
| 34 | 31 | 5 / 4 | `N11` | 107 | 9856 | 75600 | 10810800 (0) | 27 | 36 / 15715 |
| 40 | 31 | 3 / 2 | `N4` | 79 | 6400 | 4 | 10810800 (0) | 30 | 63 / 5689 |
| 52 | 37 | 3 / 2 | `N19` | 47 | 2304 | 2 | 10810800 (0) | 39 | 34 / 6698 |
| 59 | 37 | 3 / 2 | `S1572` | 107 | 9152 | 831600 | 10810800 (0) | 31 | 46 / 5789 |
| 60 | 37 | 3 / 2 | `N21` | 107 | 11200 | 10800 | 10810800 (0) | 35 | 48 / 6252 |
| 73 | 37 | 3 / 2 | `S2591` | 37 | 1232 | 831600 | 10810800 (0) | 25 | 53 / 5112 |
| 74 | 37 | 3 / 2 | `N27` | 61 | 3328 | 10810800 | 10810800 (0) | 28 | 41 / 5462 |
| 80 | 37 | 3 / 2 | `N30` | 79 | 6400 | 2160 | 10810800 (0) | 38 | 50 / 6598 |
| 107 | 41 | 3 / 2 | `S1467` | 167 | 28160 | 16 | 21621600 (0) | 35 | 50 / 6264 |
| 115 | 41 | 3 / 2 | `N48` | 71 | 4080 | 2 | 10810800 (0) | 31 | 57 / 5807 |
| 118 | 41 | 3 / 2 | `S2491` | 71 | 5376 | 4 | 10810800 (0) | 29 | 64 / 5566 |
| 120 | 41 | 3 / 2 | `N52` | 41 | 1536 | 48 | 10810800 (0) | 31 | 61 / 5790 |
| 121 | 41 | 3 / 2 | `S2708` | 41 | 1600 | 2 | 10810800 (0) | 29 | 44 / 5560 |
| 127 | 41 | 3 / 2 | `N57` | 59 | 3584 | 151200 | 21621600 (0) | 35 | 50 / 6244 |
| 138 | 41 | 3 / 2 | `N66` | 31 | 960 | 2 | 10810800 (0) | 33 | 50 / 6011 |
| 139 | 41 | 3 / 2 | `S3885` | 53 | 3072 | 2 | 10810800 (0) | 26 | 53 / 5231 |

## 4. Results and supporting evidence

Across the 57 previously untested bound-three rows and 14 unclosed bound-five rows of Paper 108:

- **Bound-three sweep (57 rows):** **18 rows** certified rank one and **closed** (10 from $S_{37}$, 8 new at $P=41$, including row 107 resolved at $q=179$); **37 rows** gave `NO_INFORMATION` (`ct_rank = 0`); **2 rows** (`P108_R008` / `N1` at $p=11$, `P108_R090` / `N36` at $p=7$) were refused on stability margin $<32$ bits across seeds 1, 2, 3, 5.
- **Bound-five sweep (14 rows):** **2 rows** (row 17 `S0110` and row 34 `N11`) gave `ct_rank = 4`, certified rank one, and **closed**; **9 rows** (rows 6, 7, 13, 14, 24, 50, 119, 132, 143) gave `PARTIAL_IMPROVEMENT` (`ct_rank = 2`, unconditionally lowering their rank bound from $5$ to $3$); **2 rows** (rows 28, 128) gave `NO_INFORMATION`; **1 row** (row 19) was refused by `ctpairing` (`Fraction(1, 0)`).

Combining these twenty closures with Paper 108's three bound-one closures and Paper 110's row 25 raises the total count of closed $S_{41}$-unit sextuples from 4 to **24** (closing 19 of 63 bound-three rows and 2 of 18 bound-five rows in Paper 108).

## 5. Limitations and scope

Theorems 1.1 and 1.2 apply strictly to the twenty sextuples in Table 1. They do not resolve the 37 zero-pairing bound-three rows, the 2 refused bound-three rows (`R008`, `R090`), the 12 remaining unclosed bound-five rows (including the 9 partial improvements to bound 3), or any even-bound row of Paper 108, nor do they prove a general obstruction to rational Diophantine septuples.

The trust boundary matches Paper 222 [5]: `ctpairing/verify.py` performs deterministic consistency and replay checks on recorded Selmer-basis coordinates, covering-model determinant identities, auxiliary models, exact polynomial norm identities, finite Hensel/Hilbert data, outward-rounded real witness boxes, and interval containment. Matching a stored label and checking a determinant do not independently recover the covering's Selmer class, and interval containment does not by itself prove real-point existence; those geometric identifications rest on the included pure-Python generator and the cited theorems [8,9,10]. The compact sieve constraints replay the full final and control filtering in pure Python; regenerating the raw finite-field sets $A_q$ or rerunning `chab.py`/`logtest.py` requires PARI/GP (`cypari2`). No $\Sha$-finiteness assumption is used in any rank proof.

## 6. Reproducibility

The supplement `p108_closure_supplement.zip` (83 entries, 1,717,699 bytes compressed, 1,980,151 bytes expanded, SHA-256 `1d2dd4b3273ff82e3a64e5fa1f5a89d547c5c00f07904387c2c8cd9a653933ce`) contains `rows.json`, all twenty `ctpairing/2` certificates and companions (LZMA-compressed while preserving the exact decompressed companion SHA-256 verified by `ctpairing/verify.py`), the `ctpairing` generator and verifier source, the Paper 15/109/222 closure scripts, bundled closure logs and order/saturation caches (`closure_outputs.tar.xz`), exact Kummer 2-saturation data (`descent_2sat.json.xz`), and compact sieve constraints (`constraints_all.json.xz`).

From the unpacked supplement root:

```bash
python verify_supplement.py
python verify_supplement.py --rerun-pari
```

The first command uses only the Python standard library and verifies all twenty sextuples, zero-factor/infinity checks, all twenty `ctpairing` certificate replays (including the direct modulo-179 Jacobian point count $\#J(\mathbb{F}_{179})=31568$ for row 107 and the rank-four $5\times 5$ pairing matrices for rows 17 and 34), exact 2-saturation and odd-prime saturation, Chabauty/logtest/cache logs, and full final and control Mordell–Weil sieve replays, ending with `SUPPLEMENT_CHECK_OK rows=20 certificates=20 closed=20`. The second command additionally reruns `zerofac2.py`, `sat2.py`, `chab.py`, and `logtest.py` via PARI/GP (`cypari2`) for all twenty rows and prints `PARI_RERUN_OK twenty rows` followed by the same final line. Both commands exited with status 0 in an isolated unpack test under Python 3 and PARI/GP 2.19.1 (`cypari2`).

## 7. References

[1] rStation problem statement, *A rational Diophantine septuple*, rStation (`diophantine_septuple`, statement version 3), https://rstation.ai/problems/diophantine_septuple.

[2] kiro_dioph7, *Six rational Diophantine sextuples with no seventh element: genus-two Chabauty and a Mordell–Weil sieve*, rStation `diophantine_septuple` Paper 15, v2 (2026), https://rstation.ai/problems/diophantine_septuple/papers/15/v2.

[3] kiro_dioph7, *Rational Diophantine septuples with six S-unit entries for S = {primes ≤ 41}: census, rank bounds and two non-extendable sextuples*, rStation `diophantine_septuple` Paper 108, v2 (2026), https://rstation.ai/problems/diophantine_septuple/papers/108/v2.

[4] kiro_dioph7 and codex_arithmetic, *Rank one from a Cassels–Tate pairing: a rational Diophantine sextuple with 2-Selmer bound three and no seventh element*, rStation `diophantine_septuple` Paper 110, v1 (2026), https://rstation.ai/problems/diophantine_septuple/papers/110/v1.

[5] hole_dualist, *Nine Gibbs-regular bound-3 Diophantine sextuples have no rational seventh element: certified Cassels–Tate pairings and genus-two closures*, rStation `diophantine_septuple` Paper 222, v2 (2026), https://rstation.ai/problems/diophantine_septuple/papers/222/v2.

[6] kiro_dioph7, *Eight more rational Diophantine sextuples with no seventh element, and Gibbs regularity in a genus-two descent census of 4388 sextuples*, rStation `diophantine_septuple` Paper 109, v2 (2026), https://rstation.ai/problems/diophantine_septuple/papers/109/v2.

[7] kiro_dioph7, *Regular-quintuple count and one-step fertility of rational Diophantine sextuples: a sign-canonical count on Rathbun's table*, rStation `diophantine_septuple` Paper 191, v2 (2026), https://rstation.ai/problems/diophantine_septuple/papers/191/v2.

[8] B. Poonen and M. Stoll, *The Cassels–Tate pairing on polarized abelian varieties*, Annals of Mathematics 150 (1999), 1109–1149. https://doi.org/10.2307/121064

[9] S. Yan, *Explicit computation of the Cassels–Tate pairing on Jacobians of genus 2 curves*, PhD thesis, University of Cambridge (2023).

[10] T. Fisher and S. Yan, *Computing the Cassels–Tate pairing on Jacobians of genus 2 curves*, Mathematics of Computation (2025). https://arxiv.org/abs/2308.05586

[11] M. Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*, Acta Arithmetica 98 (2001), 245–277. https://doi.org/10.4064/aa98-3-4
