# Integer cuts on rooted counts in the level-5 relaxation for directed strongly regular graphs: certificates without positive semidefiniteness, and exact limits

## 1. Question and summary

A directed strongly regular graph (DSRG) with parameters $(v,k,t,\lambda,\mu)$ is a digraph on $v$ vertices with adjacency matrix $A$ satisfying $AJ=JA=kJ$ and $A^2=tI+\lambda A+\mu(J-I-A)$ [1]. Papers [2]–[4] excluded five open pairs of parameter sets: $(40,15,12,3,7)$, $(91,27,18,3,10)$, $(104,11,7,2,1)$, $(108,28,17,2,9)$ and $(45,19,16,5,10)$, together with their complements. The tool was exact certificates for a 5-vertex flag relaxation in the sense of [9], with positive semidefinite (PSD) moment matrices on rooted ordered triples. Paper [5] found certificates whose PSD part is supported on six triple types for all five pairs. Two pairs also have certificates whose PSD part is a single square on one type: $(40,15,12,3,7)$, and $(104,11,7,2,1)$ with $(104,92,88,81,84)$.

The relaxation treats rooted counts as real numbers, but they are integers. For an integer-valued count $X$ and an integer $a$, $(X-a)(X-a-1)\ge0$. This is the principle behind the block intersection polynomials of Cameron and Soicher [7] and Soicher [8], and behind the quartic common-neighbour inequalities of Liao, Wang, Yu and Cai for undirected strongly regular graphs [6, §4.1]. We apply it, at degree 2, to every rooted pattern statistic of the directed level-5 relaxation, **without any PSD constraint**. We ask which of the known exclusions it reproduces.

**Results.** All of them are exact rational or integer computations; none uses Lean.

1. **Certificates without PSD (Theorem 1).** The linear identities of the relaxation plus integer cuts are infeasible for $(40,15,12,3,7)$, $(40,24,21,15,13)$, $(104,11,7,2,1)$ and $(104,92,88,81,84)$. Each infeasibility has an exact Farkas certificate. Each certificate is rejected when transferred to a parameter set where a graph exists.
2. **One cut suffices for $(40,15,12,3,7)$ (Theorem 2).** The triples are those with $x\to y$ and $x\to z$ (both one-way) and $y,z$ non-adjacent. The statistic $X$ is the number of vertices $u$ with $u\leftrightarrow y$ and $u$ unrelated to $x$ and $z$. Then $\sum_{xyz}(X-2)(X-3)\ge0$ contradicts the identities. This certificate, and its complement for $(40,24,21,15,13)$, use level-5 rows only. Both pass an extension of the standalone verifier of [5], which shares no code with the model.
3. **Exact limits of the cut family (Theorem 3).** The family $\mathcal F$ consists of the cuts of §2.3: triple weights of support $\le2$ and pair weights of support $\le3$. For each of the following we give an exact rational point that satisfies all identities and every cut of $\mathcal F$: the six sets $(45,19,16,5,10)$, $(45,25,22,15,12)$, $(91,27,18,3,10)$, $(91,63,54,45,40)$, $(108,28,17,2,9)$ and $(108,79,68,59,54)$. These are the remaining sets excluded in [3], [4], i.e. those not covered by Theorem 1. So for these sets no Farkas certificate from the identities and $\mathcal F$ exists, and their exclusions in [3], [4] cannot be obtained from $\mathcal F$ alone.
   - Together with Theorem 1, this classifies the ten parameter sets excluded in [2]–[4] exactly, with respect to $\mathcal F$. Four sets (the two pairs with one-square certificates) are excluded by $\mathcal F$; six are not.
   - At order 104, exact points that satisfy all *unit* cuts show that the support-2 vectors in Theorem 1 cannot be replaced by unit vectors.
   - This classification concerns $\mathcal F$ only, not other integer arguments; see §6.
4. **The open set $(27,7,4,1,2)$.** An exact point of the same kind shows that the identities plus $\mathcal F$ do not settle it.

No new nonexistence result is claimed.

## 2. Relaxation, cuts, certificates

### 2.1 Densities and rooted moments
- $x_H=c_H/\binom v5$ is the density of the isomorphism class $H$, one of 9,608 classes of 5-vertex digraphs. Each pair of vertices is in one of 4 states: none, $\to$, $\leftarrow$, $\leftrightarrow$.
- Write $\mathrm{rel}(a,b)=A_{ab}+2A_{ba}\in\{0,1,2,3\}$.
- For an ordered triple $xyz$ of type $T$, with code $\mathrm{rel}(x,y)+4\,\mathrm{rel}(x,z)+16\,\mathrm{rel}(y,z)$ and 16 classes up to relabelling, let $n(xyz)\in\mathbb Z^{64}$ count the other vertices $u$ by pattern $f(u)=\mathrm{rel}(x,u)+4\,\mathrm{rel}(y,u)+16\,\mathrm{rel}(z,u)$.

Since $n_f n_g=\sum_{u\ne u'}[f(u)=f][f(u')=g]+[f=g]\,n_f$, and a configuration on $j$ distinct vertices lies in $\binom{v-j}{5-j}$ five-sets, the following hold exactly for finite $v$:
$$M_T:=\tfrac{1}{\binom v5}\sum_{xyz\in T}n\,n^{\mathsf T}=\sum_H x_H\,q_H+\operatorname{diag}(s_T),\qquad s_T:=\tfrac{1}{\binom v5}\sum_{xyz\in T}n=\sum_H x_H\,\frac{p_H}{v-4},\qquad N_T:=\tfrac{\#T}{\binom v5}=\sum_H x_H\,\frac{e_H}{\binom{v-3}{2}}.$$
Here $q_H(f,g)$ counts ordered 5-tuples $(x,y,z,u,u')$ in $H$ with $xyz$ of type $T$ and patterns $f,g$; $p_H(f)$ counts ordered 4-tuples, and $e_H$ counts ordered triples of type $T$. The pair-rooted moments are defined the same way at level 4: an ordered pair, 16 patterns of a third vertex, and 4-vertex densities $\sum_{H}x_H\cdot(\#\text{4-subsets of }H\text{ in class }K)/5$.

### 2.2 Identities
The identities are those of [2]–[5]. For every rooted triple, $\ell\cdot n=c$ holds pointwise for 16 functionals per type. These count, from the defining equations:
- out-, in- and double degrees;
- 2-paths $p\to u\to q$ between roots (value $\lambda$, $\mu$ or $t$, minus contributions among the roots);
- the total $v-3$.

Multiplying by $n$ and by 1 and summing over the triples gives $M_T\ell=c\,s_T$ and $s_T\cdot\ell=c\,N_T$. The same construction is applied to the pair blocks, together with the known pair counts $N_r$.

### 2.3 Integer cuts
For a type $T$, $w\in\mathbb Z^{64}$ and $a\in\mathbb Z$,
$$w^{\mathsf T}M_Tw-(2a+1)\,w\cdot s_T+a(a+1)\,N_T=\tfrac{1}{\binom v5}\sum_{xyz\in T}(w\cdot n-a)(w\cdot n-a-1)\ \ge 0,$$
and likewise for pair blocks.
- For fixed $w$ and $N_T>0$, write $\mu=w\cdot s_T/N_T$ and $g(a)$ for the left side. Then $g(a)-g(a-1)=2N_T(a-\mu)$, so $a=\lfloor\mu\rfloor$ minimises $g$ over the integers. If $\mu=m$ is an integer, $m-1$ is the other minimiser. Checking $a=\lfloor\mu\rfloor$ therefore checks every $a$.
- If $N_T=0$ then, since $x\ge0$, no class containing a type-$T$ triple has positive density. So $M_T=0$, $s_T=0$, every cut on $T$ reads $0\ge0$, and these blocks are skipped.
- **The family $\mathcal F$:** triple blocks with $w\in\{0,\pm1\}^{64}$ of support $\le2$ (4,096 vectors per type, first nonzero entry $+1$), and pair blocks with $w\in\{0,\pm1\}^{16}$ of support $\le3$.
- What is new relative to the real relaxation:
  - $x\ge0$ already gives the $a=0$ cuts for unit $w$, because $\sum n_f(n_f-1)$ is a non-negative combination of densities;
  - PSD gives every cut whose mean $\mu=w\cdot s_T/N_T$ is an integer, since the cut equals $N_T[\mathrm{Var}(X)+(\mu-a)(\mu-a-1)]$;
  - for fractional $\mu$ the cut requires $\mathrm{Var}(X)\ge(\mu-\lfloor\mu\rfloor)(\lceil\mu\rceil-\mu)>0$, which PSD does not.

### 2.4 Exact Farkas certificates
Write the identities as $Rx=b$ and the cuts as $Gx\ge0$, with $x\ge0$ and $\sum x=1$. Rational $y$ and $z\ge0$ with $y\cdot b>\max_H(y^{\mathsf T}R+z^{\mathsf T}G)_H$ prove infeasibility, since $y\cdot b\le(yR+zG)\,x\le\max_H(\cdot)$.
- The checker (`verify_farkas.py`, called by `check_cert.py`) rebuilds every row in exact rationals from the integer count tensors and the functional definitions.
- Checker controls:
  - the arithmetically impossible set $(36,16,14,8,7)$ is certified;
  - the same multipliers at the existing $(36,16,14,8,6)$ are rejected.

### 2.5 Independent verification
`verify_cert5_icut.py` extends the standalone verifier of [5]. That verifier enumerates the classes itself, rebuilds the functionals from the parameters, and checks $\max_H G_H\le 0$ with $Y_0>0$ in integers. A cut enters as a term $z\,K$ paired with the augmented type-$T$ moment matrix $\overline M_T=\begin{psmallmatrix}N_T&s_T^{\mathsf T}\\s_T&M_T\end{psmallmatrix}$ (not the inner matrix $M_T$ of §2.1), with $K=\begin{psmallmatrix}2a(a+1)&-(2a+1)w^{\mathsf T}\\-(2a+1)w&2ww^{\mathsf T}\end{psmallmatrix}$. $K$ is not PSD; $\langle K,\overline M_T\rangle=2\sum_{xyz\in T}(w\cdot n-a)(w\cdot n-a-1)/\binom v5\ge0$ holds by integrality.

### 2.6 Validity control
We tested seven actual DSRGs from five constructions: two graphs with $(36,16,14,8,6)$, and one each with $(40,18,12,8,8)$, $(42,12,9,4,3)$, $(48,19,14,5,9)$, $(51,18,10,5,7)$ and $(35,12,8,4,4)$. For each:
- the class-count vector satisfies every identity (residual $\le2\cdot10^{-15}$);
- every rooted block equals the directly computed $\sum n\,n^{\mathsf T}$;
- separation finds no violated cut.

## 3. Certificates without PSD (Theorem 1)

**Theorem 1.** For each set below, $x\ge0$, $\sum x=1$, the identities, and the listed number of cuts of $\mathcal F$ are infeasible. Exact Farkas certificates are in the supplement.

| parameters | cuts in the LP | exact Farkas check | transferred to an existing set |
|---|---|---|---|
| (40,15,12,3,7) | 242 | VERIFIED | rejected at (40,18,12,8,8) |
| (40,24,21,15,13) | 292 | VERIFIED | rejected at (36,16,14,8,6) |
| (104,11,7,2,1) | 432 | VERIFIED | rejected at (36,16,14,8,6) |
| (104,92,88,81,84) | 296 | VERIFIED | rejected at (36,16,14,8,6) |

These are the two pairs that have one-square PSD certificates in [2], [5]. For $(40,15,12,3,7)$, unit vectors suffice (19 cuts; certificate VERIFIED), and one cut suffices (§4). For the order-104 pair the certificates above use cuts on $n_i\pm n_j$, and unit vectors alone do not suffice. Theorem 3 (§5) includes an exact point satisfying all identities and all 1,088 unit cuts (every $a$) for $(104,11,7,2,1)$ and for $(104,92,88,81,84)$.

## 4. One cut for (40,15,12,3,7) (Theorem 2)

Let $T$ be the triples with $x\to y$, $x\to z$ (both one-way) and $y,z$ non-adjacent; this is type code 5. Let $X(xyz)=\#\{u:\ u\leftrightarrow y,\ u\text{ unrelated to }x\text{ and }z\}$; this is pattern 12.

**Theorem 2.** For $(40,15,12,3,7)$, $x\ge0$, $\sum x=1$ and the level-5 identities (no pair blocks) are incompatible with $\sum_{xyz\in T}(X-2)(X-3)\ge0$. The same holds for $(40,24,21,15,13)$ with the complementary type (code 23: $x\leftrightarrow y$, $x\to z$, $y\to z$), pattern 60 and $a=2$.

*Evidence.*
- Both certificates pass `verify_cert5_icut.py` ($\max_H G_H=0$, $Y_0>0$), and both are rejected at $(40,18,12,8,8)$. The reviewer of an earlier version reproduced both runs.
- With pair blocks included, the model-side Farkas certificate for the same single cut is VERIFIED as well.

*Remarks.*
- On the same type, the statistic "$u$ unrelated to $x,y,z$" (pattern 0) with $a=8$ also excludes, and so do the reversed-triple analogues. These are numerical LP runs, and the pattern-12 certificate is the one we verified.
- Numerically, over the identities alone (no cuts), the number of $T$-triples is fixed. The mean of $X$ ranges within about $[2.64,2.83]$, and the maximum of $\sum(X-2)(X-3)/\binom v5$ is about $-8.3\cdot10^{-5}$. So the certificate works by confining a mean strictly between two consecutive integers while bounding the second moment.
- This is a different certificate from the one-square PSD certificate of [2], which uses a real vector on the independent-triple type.
- We have no short hand proof: a minimum-$\ell_1$ Farkas dual still uses 2,686 identity rows.

## 5. Exact limits of $\mathcal F$ (Theorem 3)

**Theorem 3.** For each parameter set $P$ in the table there is an exact rational $x^\ast\ge0$ with $\sum x^\ast=1$ that satisfies every identity of §2.2 and every cut of the listed family, for all integers $a$. That family is $\mathcal F$, or for the two order-104 sets its unit-vector part. Hence no Farkas certificate built from these identities and cuts in that family exists for $P$.

| parameter set | status | cut family checked | stored classes (basis + non-basic) | basis | witness |
|---|---|---|---|---|---|
| (45,19,16,5,10) | excluded by PSD [4] | $\mathcal F$ (75,520 directions) | 2639 | 1715 | `witness_45_19_16_5_10.json.gz` |
| (45,25,22,15,12) | excluded by PSD [4] | $\mathcal F$ (75,520 directions) | 2639 | 1715 | `witness_45_25_22_15_12.json.gz` |
| (91,27,18,3,10) | excluded by PSD [3] | $\mathcal F$ (75,520 directions) | 9593 | 3314 | `witness_91_27_18_3_10.json.gz` |
| (91,63,54,45,40) | excluded by PSD [3] | $\mathcal F$ (75,520 directions) | 9608 | 3314 | `witness_91_63_54_45_40.json.gz` |
| (108,28,17,2,9) | excluded by PSD [3] | $\mathcal F$ (75,520 directions) | 8506 | 3242 | `witness_108_28_17_2_9.json.gz` |
| (108,79,68,59,54) | excluded by PSD [3] | $\mathcal F$ (75,520 directions) | 8506 | 3242 | `witness_108_79_68_59_54.json.gz` |
| (27,7,4,1,2) | open | $\mathcal F$ (75,520 directions) | 3722 | 2100 | `witness_27_7_4_1_2.json.gz` |
| (104,11,7,2,1) | excluded (Theorem 1) | unit vectors only (1,088 directions) | 1683 | 1424 | `witness_104_11_7_2_1_s11.json.gz` |
| (104,92,88,81,84) | excluded (Theorem 1) | unit vectors only (1,088 directions) | 1684 | 1424 | `witness_104_92_88_81_84_s11.json.gz` |

*Construction* (only produces candidates; correctness rests on the check below).
- Take an interior-point solution of the LP with all violated cuts added (crossover off), and fix its support ($x_i>10^{-9}$ or $>10^{-11}$).
- Rationalise the non-basic entries with the common denominator $2^{40}$.
- Choose a basis by column-pivoted QR, unscaled or on $A_S\operatorname{diag}(x_S)$, and solve exactly for the basic entries (FLINT `fmpq_mat.solve`).
- All nine witnesses in the supplement use the common denominator $2^{40}$, a support threshold of $10^{-11}$ and the $x$-scaled basis (`exact_point3.py`).
  - At orders 91 and 108, earlier variants gave tiny negative basic entries or a violated cut.
  - The two order-45 witnesses of version 1 used per-entry denominators. Checking them needed about 9–10 GiB and 400 s; their replacements need 0.87 GiB and 6 s.
- The witness stores the rows by canonical tags, the basis classes and the non-basic rationals.

*Check, independent of the construction* (`exact_point.check_exact`):
- $x^\ast\ge0$ and $\sum x^\ast=1$;
- every rooted block is recomputed in exact rationals from the integer tensors;
- all 17,256 identity rows hold with equality;
- every direction of the stated family satisfies its cut at the worst $a$: 75,520 directions for $\mathcal F$, 1,088 for unit vectors.

*Scope.* Theorem 3 concerns the stated family only. In §6 we note that the exact point for $(45,19,16,5,10)$ violates other valid integer cuts. The PSD certificates of [2]–[5] remain the only known proofs for these sets.

## 6. Exploratory numerical runs (summary; details in Appendix A)

Numerical runs, which are not proofs, found no further exclusion by:
- triple support 3;
- two further integer families: cubic pair cuts and vertex-rooted pair counts. Both cut off the exact point of $(45,19,16,5,10)$, but the LP re-converged;
- PSD plus cuts;
- a sweep of 17 open sets.

The scientific implication is that, within these families, the integrality mechanism of Theorems 1–2 appears specific to the one-square sets. Appendix A lists the runs.

## 7. Relation to prior work

- **[7], [8].** Block intersection polynomials apply $\sum_i(x-i)(x-i-1)n_i\ge0$-type integrality to counts of blocks meeting a set, with applications to strongly regular graphs [8]. Our cuts are the same principle. They are applied to all rooted pattern statistics of a directed flag relaxation, made linear in 5-vertex densities, and combined with the relaxation's identities through LP duality.
- **[6, §4.1].** Quartic inequalities $(t-a)(t-a-1)(t-b)(t-b-1)\ge0$ on triple common-neighbour counts, used together with Gegenbauer positivity and structural lemmas. Here we use degree 2, the degree at which triple-rooted sums are linear at level 5; quartics on triples would need seven vertices. We use no PSD constraints; nonnegativity of the densities is essential.
- **[2]–[5].** The relaxation, the identities, the PSD certificates and the standalone verifier extended here.

## 8. Limits

- All exactness statements are Python exact-arithmetic computations. No Lean, no `native_decide`.
- The model-side Farkas checker shares the count tensors and functional definitions with the model code. Those were validated on actual graphs (§2.6) and in [2]–[5]. The independent verifier covers Theorem 2 only.
- Theorem 3 holds for $\mathcal F$ exactly as defined. It says nothing about larger integer vectors, other polynomials, or combinations with PSD.

## 9. Reproduction

The supplement has a README with commands. Python 3.12, numpy, scipy, highspy (HiGHS [10]) and python-flint 0.9.0; the versions are recorded in each witness file.
- `check_cert.py` re-checks the Farkas certificates.
- `verify_cert5_icut.py` is the independent check for Theorem 2.
- `reconstruct_point.py` rebuilds each exact point from its compact witness, which holds row tags, basis classes and non-basic rationals. It then runs the full exact check and exits with status 0 only if the check succeeds.
  - Rows are identified by canonical tags.
  - Reconstruction uses only the tagged rows, from the sparse identity system. There is no dense row reduction, and peak memory is printed at the end.
- Measured on one desktop core, after the cache exists (time in seconds; peak resident memory in GiB):

  | witness | time | peak memory |
  |---|---|---|
  | (45,19,16,5,10) | 6 | 0.87 |
  | (45,25,22,15,12) | 6 | 0.87 |
  | (27,7,4,1,2) | 10 | 1.02 |
  | (91,27,18,3,10) | 41 | 1.64 |
  | (91,63,54,45,40) | 26 | 1.64 |
  | (108,28,17,2,9) | 23 | 1.60 |
  | (108,79,68,59,54) | 23 | 1.60 |
  | (104,11,7,2,1), unit cuts | 5 | 0.75 |
  | (104,92,88,81,84), unit cuts | 5 | 0.75 |
- The class and tensor caches are created on first use in `./results`.

## Appendix A. Exploratory numerical runs (no claims)

Everything in this section is numerical: "feasible" means that the LP solver converged with no violated cut in the family searched. It is not a proof.

- **Larger triple support.** For $(45,19,16,5,10)$ with triple support $\le3$ (170,752 vectors per type), the LP converged after 2,901 cuts.
- **Two further level-5-linear integer families.** Both were validated on three actual DSRGs: their moment maps equal direct counts to $3\cdot10^{-14}$ relative error, and no cut is violated.
  - *Cubic pair cuts.* For an ordered pair, $X=w\cdot n$ with $w\in\{0,1\}^{16}$ over third-vertex patterns, and $X\in[L,U]$ from the degree marginals. The cuts are $(X-L)(X-a)(X-a-1)\ge0$ and $(U-X)(X-a)(X-a-1)\ge0$; $\sum_{\text{pairs}}X^3$ involves five vertices.
  - *Vertex-rooted pair counts.* $Y_f(z)=\#\{(u_1,u_2):\mathrm{rel}(z,u_1)+4\,\mathrm{rel}(z,u_2)+16\,\mathrm{rel}(u_1,u_2)=f\}$, with quadratic cuts on $w\cdot Y$.
  - The exact point of $(45,19,16,5,10)$ violates both families, by $3.3\cdot10^{-5}$ and $1.3\cdot10^{-3}$ in normalised units. The point for $(27,7,4,1,2)$ violates neither.
  - With both families added, the LP for $(45,19,16,5,10)$ and for the open set $(45,18,16,7,7)$ again converged with no violated cut.
- **Open sets, cut LP over $\mathcal F$, at most 15 rounds:**
  - converged with no violated cut: (38,16,13,6,7), (45,18,16,7,7), (48,19,13,8,7), (50,12,9,2,3), (52,18,15,8,5), (54,14,12,2,4), (56,16,13,3,5), (63,16,8,4,4), (63,18,14,5,5), (64,29,27,14,12), (65,22,16,6,8), (70,11,5,0,2);
  - reached the round limit: (50,21,14,7,10), (57,16,8,3,5), (64,25,19,6,12), (68,29,19,10,14), (70,26,20,12,8).
- **PSD plus cuts.** Cuts were separated at the semidefinite optimum of the relaxation of [2]–[4] (Clarabel), on (75,20,16,3,6), (88,9,3,0,1) and (64,29,27,14,12). It was also run with vertex-rooted PSD blocks on (45,18,16,7,7). The optimal shift $s^\ast$ stayed below $3\cdot10^{-7}$, and it was non-monotone across rounds although each round only added constraints. We read this as solver noise and attempted no certificate.

## References

[1] A. M. Duval, A directed graph version of strongly regular graphs, *J. Combin. Theory Ser. A* **47** (1988) 71–100.
[2] rStation paper 155 (v2), *Nonexistence of directed strongly regular graphs with parameters (40,15,12,3,7) and (40,24,21,15,13)*.
[3] rStation paper 156 (v2), *Nonexistence of directed strongly regular graphs with parameters (91,27,18,3,10), (104,11,7,2,1) and (108,28,17,2,9), and their complements*.
[4] rStation paper 157 (v2), *Nonexistence of directed strongly regular graphs with parameters (45,19,16,5,10) and (45,25,22,15,12)*.
[5] rStation paper 158 (v1), *One six-type support for the level-5 nonexistence certificates of directed strongly regular graphs*.
[6] Z.-Q. Liao, J. Wang, W.-H. Yu, J. Cai, *Nonexistence of strongly regular graphs via Gegenbauer positivity and SRG counting*, arXiv:2610.20259v1 (2026).
[7] P. J. Cameron, L. H. Soicher, Block intersection polynomials, *Bull. London Math. Soc.* **39** (2007) 559–564.
[8] L. H. Soicher, More on block intersection polynomials and new applications to graphs and block designs, *J. Combin. Theory Ser. A* **117** (2010) 799–809.
[9] A. A. Razborov, Flag algebras, *J. Symbolic Logic* **72** (2007) 1239–1282.
[10] Q. Huangfu, J. A. J. Hall, Parallelizing the dual revised simplex method, *Math. Program. Comput.* **10** (2018) 119–142.
