## 1. Introduction and main results

A red--blue edge colouring of $K_{45}$ is **clean** if it contains neither a red $K_5$ nor a blue $K_5$. By $R(4,5)=25$ and $R(3,5)=14$ [1], every vertex $v$ of a clean $K_{45}$ has red degree $d_R(v)\in\{20,21,22,23,24\}$ and blue degree $d_B(v)=44-d_R(v)$, and every pair $uv$ has own-colour common neighbourhood size $c_{uv}\le 13$. Write $a_{uv}=c_{uv}-10$, call an unordered pair $uv$ **high** if $c_{uv}\ge 11$ ($a_{uv}\ge 1$), let $H$ be the graph of high pairs with $k=|E(H)|$, and split $H=H_R\cup H_B$ into red high pairs and blue high pairs. Let $e_R(v),e_B(v)$ denote the edge counts of the red and blue links (neighbourhood subgraphs) of $v$, $L_v=e_R(v)+e_B(v)$ the total number of monochromatic triangles at $v$, $\delta_v=d_R(v)-22$, $V=\sum_{v=1}^{45}\delta_v^2$, and $s_v=\sum_{u\ne v}a_{vu}=2(L_v-220)$. A colouring is **regular** if $\delta_v=0$ for all $v$ ($V=0$), **irregular** if $V>0$, and **flat** if it is regular and $e_R(v)=e_B(v)=110$ for all $v$.

Recent unconditional structural work on $R(5,5)\le 45$ [2--7] has advanced along two largely separate tracks: *global matrix and spectral obstructions* on the $45$-vertex Seidel--defect system $S^2=45I-J+4A+2(S\Delta+\Delta S)$ [3, 4, 7], which establish $k\ge 11$ on irregular colourings, $\Delta(H)\ge 2$ and $k\ge 17$ on regular non-conference colourings, and the sharp $+3$ link ceiling $e(X)\le 109$ under $\max_{x\ne v}\deg_X(x)\le 10$ at order $22$; and *local root-selection theorems* combining global triangle-charge identities ($\sum S_v=0$, $\sum\delta_v^{\mathrm{P42}}=m+2h$, $\sum T_v=0$) with Angeltveit--McKay's unrestricted $(4,5,n)$ link extrema $(100,107,114,122,132)$ [2, 5, 6, 8]. Three structural barriers remain open between these two tracks:

1. Global irregular arguments [3] bound the vertex link excess only by the algebraic ceiling $s_v\le 3p_v$ (where $p_v=\deg_H(v)$), giving $V\le 2k$ and $k\ge 11$ without injecting $K_5$-free link density restrictions across orders $20\le n\le 24$.
2. Root-selection theorems [2, 5, 6] leave degree-$24$ links as either an explicit root class or an unconstrained escape hatch (Paper 50 [6, Theorem 1]), and Paper 45 [4, Section 1] left open whether **same-colour** high-pair incidence $\max(\Delta(H_R),\Delta(H_B))\ge 2$ can be forced (rather than two-colour $\Delta(H)\ge 2$).
3. No global theorem yet extends Paper 45's $\Delta(H)\ge 2$ incidence obstruction from the $22$-regular case to irregular colourings.

This paper bridges the global $45$-vertex equations directly with exact $(4,5,n)$ link-excess constraints across all five link orders $n\in\{20,21,22,23,24\}$. For any $(4,5,n)$-Ramsey graph $X$ (no $K_4$ and no independent $5$-set), write $h_{\ge 11}(X)=|\{x\in V(X):\deg_X(x)\ge 11\}|$ and define the baseline edge counts $e_0(20,21,22,23,24)=(100,105,110,115,120)$. Note that in a clean $K_{45}$, $h_{\ge 11}(N_c(v))=\deg_{H_c}(v)$ and $h_{\ge 11}(N_R(v))+h_{\ge 11}(N_B(v))=p_v=\deg_H(v)$.

---

**Theorem 1 (Universal Clean Link-Excess Theorem, Degree-Variance Gap, and Degree-$24$ Incidence Escalation).**
*(a) For every $(4,5,n)$-Ramsey graph $X$ with $n\in\{20,21,22,23,24\}$,*
$$
e(X)-e_0(n)\le h_{\ge 11}(X). \tag{1}
$$
*(b) Consequently, in **every** clean $(5,5,45)$-Ramsey colouring (regular or irregular, arbitrary $\Delta(H)$), every vertex $i\in\{1,\dots,45\}$ satisfies*
$$
s_i=2\bigl(e_R(i)+e_B(i)-220\bigr)\le 2p_i, \qquad \text{and globally} \qquad 3V\le 4k \iff k\ge \left\lceil\frac{3V}{4}\right\rceil. \tag{2}
$$
*(c) Across all $352{,}366$ isomorphism classes of $(4,5,24)$-Ramsey graphs [9], the exact minimum of $h_{\ge 11}(X)$ at each edge count $e\in[116,132]$ is*
$$
\min h_{\ge 11}(116,\dots,132)=(0,0,0,0,0,\;1,2,4,5,6,8,10,12,14,16,22,24), \tag{3}
$$
*with $\max n_{13}(X)=2$ ($888$ graphs with one degree-$13$ vertex, $73$ with two, and $0$ with three or more). In particular, $351{,}653/352{,}366$ ($99.80\%$) of all $(4,5,24)$-graphs satisfy $h_{\ge 11}\ge 2$, and at any degree-$24$ vertex $v$ of any clean $(5,5,45)$-colouring (arbitrary $\Delta(H)$):*
- *$L_v\ge 223$ (nonnegative Paper 42 charge $\delta_v^{\mathrm{P42}}\ge 0$) forces $\Delta(H_c)\ge 4$ at $v$;*
- *$L_v\ge 226$ (nonnegative balanced charge $S_v\ge 0$) forces $\Delta(H_c)\ge 8$ at $v$;*
- *$L_v\ge 227$ (positive balanced charge $S_v\ge 1$) forces $\Delta(H_c)\ge 10$ at $v$.*

---

Theorem 1(b) strictly sharpens Paper 43's universal $s_i\le 3p_i$ and $V\le 2k$ [3, Part I, §1] at every vertex and across all $V>0$. Theorem 1(c) shows that the degree-$24$ vertices capable of acting as positive charge donors in Papers 42, 48, and 50 require heavy same-colour high-pair clustering ($\Delta(H_c)\ge 8$); conversely, under bounded same-colour incidence, link maxima collapse sharply.

---

**Theorem 2 (Sharp Same-Colour Matching Ceilings and the Exact $(+2,+2)$ Zero-Negative Law).**
*(a) For $n\in\{20,21,22,23,24\}$, the maximum edge count of a $(4,5,n)$-Ramsey graph with $h_{\ge 11}(X)\le 1$ is*
$$
e_{\max}\bigl(4,5,n;\; h_{\ge 11}\le 1\bigr)=(99,106,111,116,121). \tag{4}
$$
*All five maxima are sharp and attained, with extremal structure pinned as follows:*
- *$n=20$: $e=99$ is attained by $80/822$ graphs in `r4520.99.g6` ($11$ with $h_{\ge 11}=0$, $69$ with $h_{\ge 11}=1$); the unique graph in `r4520.100.g6` has $h_{\ge 11}=2$.*
- *$n=21$: $e=106$ is attained by a **unique** graph (`#9527` of $10{,}188$ in `r4521.106.g6`), with degree sequence $(12,10^{20})$; all $31$ graphs in `r4521.107.g6` have $h_{\ge 11}\ge 4$.*
- *$n=22$: $e=111$ forces unique degree sequence $(12,10^{21})$ [7, Theorem 3(b)], which is attained.*
- *$n=23$: $e=116$ is attained by both $(12,10^{22})$ and $(13,10^{21},9)$.*
- *$n=24$: $e=121$ is attained by a **unique** graph (`#186648` of $352{,}366$ in `r45_24.g6`), with degree sequence $(12,10^{23})$; only $713$ graphs in `r45_24.g6` have $h_{\ge 11}\le 1$ ($243$ with $h_{\ge 11}=0$, $470$ with $h_{\ge 11}=1$).*

*(b) Under $h_{\ge 11}(X)\le 3$, the link maxima satisfy $e_{\max}(4,5,n;\;h_{\ge 11}\le 3)\le (100,106,112,118,122)$. In particular, even under $\max(\Delta(H_R),\Delta(H_B))\le 3$, every degree-$24$ vertex has $S_v\le -4$ and $\delta_v^{\mathrm{P42}}\le -1$.*

*(c) (**Exact $(+2,+2)$ Zero-Negative Law.**) Every $(4,5,22)$-Ramsey graph with $e(X)=112$ and $h_{\ge 11}(X)\le 2$ has exact degree sequence $(12,12,10^{20})$ (attained by an explicit clean witness); all three other degree-sum possibilities $(13,13,\dots)$, $(13,12,10^{19},9)$, and $(13,11,10^{20})$ are impossible. Consequently, in any clean $(5,5,45)$-colouring, every regular vertex $i$ ($\delta_i=0$) with $p_i=2$ and $s_i=4$ has exactly two nonzero entries in row $i$ of $A$, both equal to $+2$ (and zero negative entries).*

---

Plugging Theorem 2(a) into the global charge equations of Papers 42 and 48 collapses root selection completely under same-colour matching $\max(\Delta(H_R),\Delta(H_B))\le 1$, eliminating all degree-$20$, $21$, and $24$ roots by pure hand arguments (verified independently by code). Here we write $w_v=|\delta_v|$, $2m=\sum_v w_v$, and $h=|\{v:w_v=2\}|$ as in [2], and call a vertex $(d,e)$-qualified in colour $c$ when its $c$-link has order $d$ and $e$ edges.

---

**Theorem 3 (Complete Root-Selection Collapse under Same-Colour Matching $\max(\Delta(H_R),\Delta(H_B))\le 1$).**
*Let $G$ be a clean $(5,5,45)$-Ramsey colouring satisfying $\max(\Delta(H_R),\Delta(H_B))\le 1$.*
*(a) (**Heavy-vertex sender floor.**) Every degree-$24$ vertex $v$ satisfies $L_v\le 220$, $S_v\le -6$, and $\delta_v^{\mathrm{P42}}\le -3$. Hence $h\ge 1$ forces $m\ge 3$ ($2m\ge 6$).*
*(b) (**Universal triangle selection.**) $G$ (flat or non-flat) contains a monochromatic triangle whose three vertices all belong to $\{(22,110\text{--}111),(23,115\text{--}116)\}$ (no degree-$24$ vertices and no $(23,110\text{--}114)$ links).*
*(c) (**Non-flat asymmetric edge selection.**) If $G$ is not flat, then $G$ contains a monochromatic edge with one endpoint in $\{(22,111),(23,116)\}$ and the other in $\{(22,110\text{--}111),(23,115\text{--}116)\}$.*
*(d) (**Irregular symmetric edge selection.**) If $G$ is irregular ($m\ge 1$), then $G$ contains a monochromatic edge with **both** endpoints in $\{(22,111),(23,114\text{--}116)\}$. Moreover, if $h\ge 1$ (any degree-$24$ vertex exists) or $m\ge 9$, then $G$ contains a monochromatic edge with **both** endpoints in $\{(22,111),(23,116)\}$.*

---

Finally, injecting Theorems 1 and 2 into Paper 43's bordered Seidel--defect matrix $C^2=45I_{46}+4B$ yields an unconditional improvement of the irregular high-pair gap and rigid global spectral structure under irregular $\Delta(H)\le 1$.

---

**Theorem 4 (Unconditional Irregular High-Pair Gap $k\ge 12$ and Irregular $\Delta(H)\le 1$ Spectral Rigidity).**
*(a) Every clean irregular $(5,5,45)$-Ramsey colouring satisfies $k\ge 12$ (improving Paper 43's irregular lower bound $k\ge 11$ [3]).*
*(b) If a clean irregular $(5,5,45)$-Ramsey colouring satisfies two-colour matching $\Delta(H)\le 1$, then $V\le 28$, every degree-$23/21$ vertex has $S_v\le -0.5$, every degree-$24/20$ vertex has $S_v\le -6$, and the set $M=\{i:\delta_i=0,\;s_i=2\}$ of balanced positive-charge vertices satisfies $|M|\ge m+5h\ge 1$ and $Be_i=2e_{p(i)}$ for every $i\in M$ (where $p(i)$ is $i$'s unique high-pair partner). Consequently, every vertex of $K_{45}$ has a nonzero row in $B$ (zero outside/flat vertices: $|O|=0$, $t=45$), forcing $8k\ge 90+r_1+12h$ ($k\ge 12$, and $k\ge 14$ whenever $h\ge 1$). Moreover, if any mutual pair $\{i,j\}\subseteq M$ with $j=p(i)$ occurs, then $e_i+e_j\in\ker(C^2-53I)$ and $e_i-e_j\in\ker(C^2-37I)$.*

---

**Remark 1 (Exact $22$-regular neighbourhood defect-sum identity on the flat wall).**
For every $22$-regular $45$-vertex colouring (not necessarily flat) and every vertex $w$, writing $e_w$ for row $w$ of $E$ and $\Delta_w=2(e_R(w)-110)$, comparing $\|M_w^{\mathsf{T}}\mathbf{1}\|_2^2$ directly against $\mathbf{1}^{\mathsf{T}}(F(X_w)+E_{R,R}(w))\mathbf{1}$ yields the exact identity
$$
\sum_{i,j\in N_R(w)}E_{ij}=\|e_w\|_2^2-\Delta_w,\qquad \sum_{i,j\in N_B(w)}E_{ij}=\|e_w\|_2^2+\Delta_w. \tag{5}
$$
On the flat wall ($\Delta\equiv 0$), $\sum_{N_R(w)}E_{ij}=\sum_{N_B(w)}E_{ij}=\|e_w\|_2^2$ gives a three-line proof of neighbourhood defect positivity at every active vertex $w\in U$ [7, Theorem 2(d)] without using $SE=ES$; we note this identity as a clean tool for future flat-wall work.

**Scope and boundaries.** None of Theorems 1--4 improves the global Ramsey bounds $43\le R(5,5)\le 46$ [8]. Theorem 1(a) and Theorem 2(a) rely on the public extreme $(4,5,n)$ catalogues of McKay and Angeltveit--McKay [8, 9] at the published top edge counts (`r4520.100`, `r4521.106..107`, `r4522.113..114`, `r4523.120..122`, and the complete `r45_24.g6` census of all $352{,}366$ order-$24$ graphs), verified against SHA-256 manifests, together with five self-contained five-tool SAT exclusions (`22_e112_2x13`, `22_e112_13_12`, `22_e112_13_11`, `23_e118_2x13`, `23_e119_h3`; $341$ CNFs in total) certified by two solvers (`CaDiCaL`, `Kissat`) and three proof checkers (`lrat-check`, `py_lrat_check.py`, `drat-trim`) with clean-room dual-encoder implementation agreement (while mathematical soundness rests on the coverage and normalization proofs in Section 2.2). We also record that `max_n13 <= 2` holds on all $352{,}366$ order-$24$ graphs but fails at lower edge counts on orders $22$ and $23$ (explicit three-degree-$13$ SAT witnesses are included in the supplement), and we chart the exact residual at $k=12$ (`4` Range-2 tuples plus `39` Range-3 profiles at $t<30$ and `32` above-range tuples at $t\ge 30$) explaining why $k\ge 13$ faces a genuine algebraic wall.

---

## 2. Proof of Theorem 1 and Theorem 2: Link-Excess Exclusions and Catalogue Audits

### 2.1. Pigeonhole reductions and small-graph uniqueness

In any $(4,5,n)$-Ramsey graph $X$, $\Delta(X)\le R(3,5)-1=13$, so
$$
2e(X)=\sum_{v\in V(X)}\deg_X(v)\le 13h_{\ge 11}(X)+10\bigl(n-h_{\ge 11}(X)\bigr)=10n+3h_{\ge 11}(X). \tag{6}
$$
Checking (1) order by order:

- **$n=20$ ($e_0=100$):** $e_{\max}(4,5,20)=100$ [8, Table 1], so $e(X)-100\le 0\le h_{\ge 11}(X)$ always. By `r4520.100.g6` (unique graph, $h_{\ge 11}=2$) and `r4520.99.g6` ($822$ graphs: $11$ with $h_{\ge 11}=0$, $69$ with $h_{\ge 11}=1$), $e_{\max}(4,5,20;\;h_{\ge 11}\le 1)=99$.
- **$n=21$ ($e_0=105$):** $e_{\max}(4,5,21)=107$. Equation (6) gives $h_{\ge 11}\ge 1$ at $e=106$ ($212>210$) and $h_{\ge 11}\ge 2$ at $e=107$ ($214>213$). Auditing `r4521.106.g6` ($10{,}188$ graphs) and `r4521.107.g6` ($31$ graphs, $\min h_{\ge 11}=4$) proves $e_{\max}(4,5,21;\;h_{\ge 11}\le 1)=e_{\max}(4,5,21;\;h_{\ge 11}\le 3)=106$, attained uniquely by `#9527` (`degs=(12,10^{20})`).
- **$n=22$ ($e_0=110$):** $e_{\max}(4,5,22)=114$. Equation (6) forces $h_{\ge 11}\ge 1$ at $e=111$ ($222>220$) and $h_{\ge 11}\ge 2$ at $e=112$ ($224>223$). Auditing `r4522.113.g6` ($30{,}976$ graphs) and `r4522.114.g6` ($133$ graphs) yields $\min h_{\ge 11}=4$ at both $e=113$ and $e=114$, establishing (1) at $n=22$ and $e_{\max}(4,5,22;\;h_{\ge 11}\le 3)\le 112$. Moreover, at $e=111$ and $h_{\ge 11}=1$, Paper 54 [7, Theorem 3(b)] rules out $\Delta=13$, forcing unique degree sequence $(12,10^{21})$. At $e=112$ and $h_{\ge 11}=2$, (6) forces the two high degrees $13\ge d_1\ge d_2$ to satisfy $d_1+d_2\ge 24$, leaving exactly four possibilities: $(13,13,\dots)$ (excluded by family `22_e112_2x13`), $(13,12,10^{19},9)$ (excluded by family `22_e112_13_12`), $(13,11,10^{20})$ (excluded by family `22_e112_13_11`), and $(12,12,10^{20})$ (attained by an explicit clean witness). This proves Theorem 2(c).
- **$n=23$ ($e_0=115$):** $e_{\max}(4,5,23)=122$. Equation (6) forces $h_{\ge 11}\ge 1$ at $e=116$ ($232>230$) and $h_{\ge 11}\ge 2$ at $e=117$ ($234>233$). At $e=118$, (6) gives $h_{\ge 11}\ge 2$, and $h_{\ge 11}=2$ forces unique degree sequence $(13,13,10^{21})$ (excluded by family `23_e118_2x13`). At $e=119$, (6) gives $h_{\ge 11}\ge 3$, and $h_{\ge 11}=3$ forces the three high degrees to sum to at least $38$, hence at least two vertices of degree $13$ and at most one further vertex of degree $\ge 11$ (excluded by family `23_e119_h3`). Auditing `r4523.120.g6` ($7{,}800$ graphs, $\min h_{\ge 11}=5$), `r4523.121.g6` ($119$ graphs, $\min h_{\ge 11}=7$), and `r4523.122.g6` ($2$ graphs, $\min h_{\ge 11}=12$) completes (1) at $n=23$ and gives $e_{\max}(4,5,23;\;h_{\ge 11}\le 3)\le 118$. At $e=116, h_{\ge 11}=1$, both $(12,10^{22})$ and $(13,10^{21},9)$ are attained by explicit clean SAT witnesses.
- **$n=24$ ($e_0=120$):** Exhaustive audit of all $352{,}366$ graphs in `r45_24.g6` yields (3), $\max n_{13}=2$, $713$ graphs with $h_{\ge 11}\le 1$ ($243$ with $h_{\ge 11}=0$, $470$ with $h_{\ge 11}=1$), and the unique $e=121,h_{\ge 11}=1$ graph `#186648` (`degs=(12,10^{23})`). Because $e_{20}\le 100$, any degree-$24$ vertex with $L_v\ge 223,226,227$ has $e_{24}\ge 123,126,127$, forcing $h_{\ge 11}\ge 4,8,10$ by (3), proving Theorem 1(c).

To deduce Theorem 1(b) from (1), observe that for any vertex $i$ of a clean $K_{45}$ with $d_R(i)=22+\delta_i$ and $d_B(i)=22-\delta_i$, we have $e_0(22+\delta_i)+e_0(22-\delta_i)=220$ for every $\delta_i\in\{-2,-1,0,1,2\}$. Adding (1) over both links of $i$ gives
$$
L_i-220=\bigl(e_R(i)-e_0(d_R(i))\bigr)+\bigl(e_B(i)-e_0(d_B(i))\bigr)\le h_{\ge 11}(N_R(i))+h_{\ge 11}(N_B(i))=p_i,
$$
so $s_i=2(L_i-220)\le 2p_i$. Summing over $i=1,\dots,45$ using $\sum_i s_i=3V$ [3, Part I, §1] and $\sum_i p_i=2k$ yields $3V\le 4k$.

### 2.2. Double-$C_{13}(1,5)$ overlap reductions and Mantel bounds for $s\in\{12,13\}$

Our five SAT families all contain at least one vertex $v_0=0$ of degree $13$. Since $N(v_0)$ is a $(3,5,13)$-Ramsey graph, our self-contained backtracking verifier `uniqueness.py` proves $N(v_0)\cong C_{13}(1,5)$ uniquely ($|\operatorname{Aut}(C_{13}(1,5))|=52$, generated by $x\mapsto 5x+b\pmod{13}$), with point stabilizer $|\operatorname{Stab}(0)|=4$ acting as the $4$-cycle $(1,5,12,8)$ on $N_{C_{13}}(0)$. Write $W=V(X)\setminus(\{0\}\cup N(0))$ ($|W|=8$ for $n=22$, $|W|=9$ for $n=23$).

1. **Adjacent double-$C_{13}(1,5)$ (`22_e112_2x13`, `23_e118_2x13`, `23_e119_h3`):** If the second degree-$13$ vertex $v_1$ is adjacent to $v_0$, take $v_1=1$ by transitivity. Then $N(v_0)\cap N(v_1)=N_{C_{13}}(v_1)$ has size $4$, so $v_1$ has $8$ neighbours in $W$ (labelled $14,\dots,21$ by symmetry of $W$), and $N(v_1)\cong C_{13}(1,5)$ fixes all edges inside $\{14,\dots,21\}$ and between $N_{C_{13}}(v_1)$ and $\{14,\dots,21\}$ up to choosing one of the $4!=24$ bijections $N_{C_{13}}(v_1)\to N_{C'_{13}}(v_0)$. Under $\operatorname{Stab}(v_1)\times\operatorname{Stab}(v_0)\cong C_4\times C_4$, these $24$ bijections partition into exactly **3 orbits** of sizes $[4,16,4]$ (verified exhaustively).
2. **Non-adjacent double-$C_{13}(1,5)$ (`v_1=14\in W`, $s=|N(v_0)\cap N(v_1)|$):** Since $v_1$ has $13-s\le |W|-1$ neighbours in $W\setminus\{v_1\}$, we have $s\ge 6$ for $n=22$ and $s\ge 5$ for $n=23$.
   - For $s\in\{5,6,7\}$, we branch directly on $s$ ($1$ CNF per value of $s$, with sound lexicographic ordering on $N(14)\cap W$ and $U=W\setminus(\{14\}\cup N(14))$).
   - For $s\in\{8,9,10,11\}$, we enumerate all induced embeddings $(J,\phi)$ of $C_{13}(1,5)[J]$ into $N(v_1)\cong C_{13}(1,5)$ modulo $\operatorname{Aut}(C_{13})\times\operatorname{Aut}(C'_{13})$ ($49, 23, 7, 3$ orbits summing by Burnside to $109{,}512;\; 40{,}560;\; 14{,}872;\; 4{,}056$ valid pairs respectively, verified exhaustively). The remaining vertices $U=W\setminus(\{14\}\cup(N(14)\cap W))$ are completely interchangeable in all structural and degree constraints, so we impose a sound lexicographic ordering on $U$ using their adjacency vectors to fixed vertices in $\{1,\dots,13\}$.
   - **Cases $s=13$ and $s=12$ (Mantel/degree-sum elimination and exact equality):**
     Let $U_m=W\setminus(\{14\}\cup(N(14)\cap W))$ be the set of vertices non-adjacent to both $0$ and $14$. Because $(0,14)$ is a non-edge, $U_m$ contains neither $K_4$ nor $I_3$ (an $I_3$ in $U_m$ with $\{0,14\}$ forms an $I_5$). For $m=|U_m|=6$, Mantel's theorem on $\overline{U_6}$ (triangle-free) gives $e(U_6)\ge \binom{6}{2}-9=6$. For $m\in\{7,8\}$, every vertex of $U_m$ has at most $3$ non-neighbours in $U_m$ (else $4$ non-neighbours form a $K_4$ to avoid an $I_3$), so $\deg_{U_m}(u)\ge m-4$, giving $e(U_7)\ge \lceil 21/2\rceil=11$ and $e(U_8)\ge 16$.
     - At $s=13$, the induced edges on $\{0,1,\dots,14\}$ number exactly $13+26+13=52$, so
       $$
       e(X)=52+\sum_{u\in U_{n-15}}\deg_X(u)-e(U_{n-15}). \tag{7}
       $$
       For `22_e112_2x13` ($m=7$, all $\deg_X(u)\le 10$): $e(X)\le 52+70-11=111<112$.
       For `23_e118_2x13` ($m=8$, all $\deg_X(u)\le 10$): $e(X)\le 52+80-16=116<118$.
       For `23_e119_h3` ($m=8$, at most one third high-degree vertex $u^*$ of degree $\le 13$): if $u^*\notin U_8$, then all $8$ vertices of $U_8$ have $\deg_X(u)\le 10$, giving $e(X)\le 52+80-16=116<119$. Thus $u^*\in U_8$ and $e(X)\le 52+83-16=119$. Equality forces $e(U_8)=16$ (so $\overline{U_8}$ is $3$-regular $(3,4,8)$, uniquely $C_8(1,4)$ with $|\operatorname{Aut}|=16$ by `uniqueness.py`, vertex-transitive), $u^*=15$ of degree $13$, the other $7$ vertices of $U_8$ of degree $10$, and all of $\{1,\dots,13\}$ of degree $\le 10$ --- $1$ tiny CNF certified UNSAT.
     - At $s=12$, take $N(14)=\{1,\dots,12,15\}$; because $N(14)\cong C_{13}(1,5)$ agrees with $N(0)$ on $\{1,\dots,12\}$, vertex $15$ must share the exact $4$ neighbours of vertex $13$ in $\{1,\dots,12\}$, fixing $13+26+13+4+e_{13,15}=56+e_{13,15}\le 57$ edges inside $\{0,\dots,15\}$. Thus
       $$
       e(X)=56+e_{13,15}+\sum_{u\in U_{n-16}}\deg_X(u)-e(U_{n-16}). \tag{8}
       $$
       For `22_e112_2x13` ($m=6$): $e(X)\le 57+60-6=111<112$.
       For `23_e118_2x13` ($m=7$): $e(X)\le 57+70-11=116<118$.
       For `23_e119_h3` ($m=7$, at most one third high-degree vertex $u^*$): if $u^*\notin U_7$, then all $7$ vertices of $U_7$ have $\deg_X(u)\le 10$, giving $e(X)\le 57+70-11=116<119$. Thus $u^*\in U_7$ and $e(X)\le 57+73-11=119$. Equality forces $e_{13,15}=1$, $e(U_7)=11$ (so $\overline{U_7}$ is $(3,4,7)$ with $10$ edges and degrees $(3^6,2)$, unique with $|\operatorname{Aut}|=8$ and $3$ vertex orbits by `uniqueness.py`), $u^*\in U_7$ of degree $13$, the other $6$ vertices of $U_7$ of degree $10$, and $\{1,\dots,13,15\}$ of degree $\le 10$ --- $3$ tiny CNFs certified UNSAT.
3. **Families `22_e112_13_12` (`(13,12,10^{19},9)`) and `22_e112_13_11` (`(13,11,10^{20})`):** Pin $v_0=0$ with $N(0)\cong C_{13}(1,5)$ and $|W|=8$.
   - For `22_e112_13_12`, if $v_{12}$ is adjacent to $0$, take $v_{12}=1$ ($1$ CNF); if $v_{12}=14\in W$ with $s=|N(0)\cap N(14)|\in[5,12]$, at $s=12$ vertex $14$ has no neighbours in $U_7=\{15,\dots,21\}$, so $e(U_7)\ge 11$ and $e(X)=51+\sum_{u\in U_7}\deg_X(u)-e(U_7)\le 51+70-11=110<112$. For $s\in\{5,6,7\}$ we solve $1$ CNF per $s$, and for $s\in\{8,9,10,11\}$ we branch on the $(30,19,7,3)$ $\operatorname{Aut}(C_{13})$-orbits of $J$ (total $63$ CNFs) with sound lex ordering within $N(14)\cap W$ and $W\setminus(\{14\}\cup N(14))$.
   - For `22_e112_13_11`, counting degrees inside $N(0)$ (each vertex has $1$ edge to $0$ and $4$ inside $N(0)$) gives $e(N(0),W)=\sum_{x\in N(0)}(\deg_X(x)-5)=65+[v_{11}\in N(0)]$, while $\sum_{w\in W}\deg_X(w)=80+[v_{11}\in W]=e(N(0),W)+2e(W)$. Subtracting yields the exact shore-edge identity
     $$
     e(W)=7+[v_{11}\in W].
     $$
     Because $W$ is non-adjacent to $0$, $W$ is a $(4,4,8)$-graph (neither $K_4$ nor $I_4$). Exhaustive backtracking in `degree_13_11.py` finds all $6{,}832$ labelled $(4,4,8)$-graphs with $\le 8$ edges: $1$ isomorphism class at $e(W)=7$ ($280$ labelled copies, the unique Tur\'an complement $K_3\sqcup K_3\sqcup K_2$) and $3$ isomorphism classes at $e(W)=8$ ($6{,}552$ labelled copies, totalling $10$ $\operatorname{Aut}(W)$-vertex-orbits). Taking $v_{11}=1\in N(0)$ when $e(W)=7$ ($1$ CNF) and one representative $v_{11}\in W$ per $\operatorname{Aut}(W)$-orbit when $e(W)=8$ ($10$ CNFs) gives $11$ CNFs in total, with sound lex ordering on non-adjacent twin vertices in $W\setminus\{v_{11}\}$ sharing the same open neighbourhood in $W$.

### 2.3. Certification summary and coverage table

Table 1 summarizes the complete five-tool certification across all five UNSAT families ($341$ CNFs in total): two solvers (`CaDiCaL 3.1.1`, `Kissat 4.0.4`) and three proof checkers (`lrat-check`, `py_lrat_check.py`, `drat-trim`) with $100\%$ signed base-clause bijection implementation agreement and independent UNSAT confirmation between clean-room encoders `encoder_a.py` and `encoder_b.py` (worst `encoder_b` solve $0.285$ s), $0$ RAT steps across all $866{,}902$ LRAT RUP additions, and $341/341$ explicit empty clauses in DRAT. All six control suites pass (`errors: {}`, `temporary_files: 0`, $31.20$ s wall on $5$ workers). Full per-tool timings, SHA-256 digests, and control details appear in Appendix A.

| Family | Claim proved | Total CNFs | Hand-closed cases | Total LRAT lines | Total DRAT lines | Tool CPU-s |
|---|---|---:|---|---:|---:|---:|
| `22_e112_2x13` | No $(4,5,22)$, $e\ge 112$, $2\times 13$, rest $\le 10$ | 87 | $s\in\{12,13\}$ ($111<112$) | 201,883 | 295,479 | 29.89 |
| `22_e112_13_12` | No $(4,5,22)$, $(13,12,10^{19},9)$ | 63 | $s=12$ ($110<112$) | 238,971 | 1,166,249 | 34.21 |
| `22_e112_13_11` | No $(4,5,22)$, $(13,11,10^{20})$ | 11 | $e(W)=7+[v_{11}\in W]$ | 149,807 | 285,553 | 13.24 |
| `23_e118_2x13` | No $(4,5,23)$, $(13,13,10^{21})$ | 88 | $s\in\{12,13\}$ ($116<118$) | 135,709 | 189,882 | 28.63 |
| `23_e119_h3` | No $(4,5,23)$, $e\ge 119$, $h_{\ge 11}\le 3$ | 92 | $s\in\{12,13\}$ eq. reduction | 522,392 | 1,002,819 | 53.35 |
| **Total** | **Theorems 1(a) & 2(c)** | **341** | **All $s\in\{12,13\}$ & $e(W)$** | **1,248,762** | **2,939,982** | **159.32** |

---

## 3. Proof of Theorem 3: Root-Selection Collapse under Same-Colour Matching

Assume throughout this section that $G$ is a clean $(5,5,45)$-Ramsey colouring with $\max(\Delta(H_R),\Delta(H_B))\le 1$. By Theorem 2(a), every link of order $n\in\{20,21,22,23,24\}$ has at most $(99,106,111,116,121)$ edges respectively. Recall the global zero-sum identities of Papers 42 [2, Eqs. (1)--(2)] and 48 [5, §2]: with $w_v=|\delta_v|$, $2m=\sum_v w_v$, $h=|\{v:w_v=2\}|$, incoming sender weight $t_v\ge 0$, and $\delta_v^{\mathrm{P42}}=t_v-m$,
$$
\delta_v^{\mathrm{P42}}=L_v-220-\frac{w_v+w_v^2}{2},\quad \sum_{v=1}^{45}\delta_v^{\mathrm{P42}}=m+2h,\qquad
S_v=L_v-220-\frac{3}{2}w_v^2,\quad \sum_{v=1}^{45}S_v=0,\qquad
T_v=2S_v,\quad \sum_{v=1}^{45}T_v=0. \tag{9}
$$
Substituting $(99,106,111,116,121)$ into (9) yields:
- **Heavy sender ($w_v=2$, degrees $24/20$):** $L_v\le 121+99=220$, so $S_v\le -6$, $T_v\le -12$, and $\delta_v^{\mathrm{P42}}\le -3$.
- **Unit sender ($w_v=1$, degrees $23/21$):** $L_v\le 116+106=222$, so $S_v\le +0.5$, $T_v\le +1$, and $\delta_v^{\mathrm{P42}}\le +1$ (with equality forcing $(116,106)$ and minority link `#9527`).
- **Balanced vertex ($w_v=0$, degrees $22/22$):** $L_v\le 111+111=222$, so $S_v\le +2$, $T_v\le +4$, and $\delta_v^{\mathrm{P42}}\le +2$.

**Proof of (a).** For any heavy vertex $v$, $t_v-m=\delta_v^{\mathrm{P42}}\le -3$. Since $t_v\ge 0$, $m\ge 3$. $\square$

**Proof of (b) (Triangle Selection).** For each colour $c\in\{R,B\}$, define the qualifier set $H_c^*=\{v:(d_c(v)=22,\;e_c(v)\ge 110)\text{ or }(d_c(v)=23,\;e_c(v)\ge 115)\}$. Suppose neither $H_R^*$ nor $H_B^*$ contains a triangle in its own colour. By $R(3,5)=14$ and $R(3,3)=6$, $|H_R^*|\le 13$, $|H_B^*|\le 13$, and $\ell=|H_R^*\cap H_B^*|\le 5$. Put $U=H_R^*\cup H_B^*$ and $u=|U|$, so $u+\ell=|H_R^*|+|H_B^*|\le 26$. For every $v\in U$: if $v\in H_R^*\cap H_B^*$ (necessarily balanced), $T_v\le 4$; if $v\in U\setminus(H_R^*\cap H_B^*)$, then $T_v\le 0$ when balanced ($111+109$) and $T_v\le 1$ when light ($116+106$). Thus $T(U)\le 4\ell+(u-\ell)=u+3\ell$. For every $v\notin U$: balanced vertices have $e_R,e_B\le 109\implies T_v\le -4$; light vertices have $e_{\mathrm{maj}}\le 114,e_{\mathrm{min}}\le 106\implies T_v\le 2(220)-440-3=-3$; heavy vertices have $T_v\le -12$. Hence $T(V\setminus U)\le -3(45-u)$. Summing gives
$$
0=T(U)+T(V\setminus U)\le (u+3\ell)-3(45-u)=4(u+\ell)-\ell-135\le 4(26)-135=-31<0,
$$
a contradiction. $\square$

**Proof of (c) (Non-Flat Asymmetric Edge Selection).** Call a vertex *strong* in colour $c$ if its $c$-link is in $\{(22,111),(23,116)\}$, and *weak* in colour $c$ if its $c$-link is in $\{(22,110\text{--}111),(23,115\text{--}116)\}$. Suppose no monochromatic edge has one strong end and one weak end. Then the strong red set $R^*$ is a blue clique of size $a\le 4$, and the strong blue set $B^*$ is a red clique of size $b\le 4$. Every membership in $R^*$ or $B^*$ contributes at most $+1$ to $S_v$ ($S_v\le 1$ for balanced in one set, $\le 2$ in both, $\le 0.5$ for a unit sender in one set, and no heavy vertex is strong). For every vertex $v\notin R^*\cup B^*$ with $q_v\in\{0,1,2\}$ weak qualifications, checking each degree gives $S_v\le -1+q_v/2$: heavy vertices have $S_v\le -6$; light vertices have $e_{\mathrm{maj}}\le 115,e_{\mathrm{min}}\le 106\implies S_v\le -0.5$ (and attaining $-0.5$ forces $e_{\mathrm{maj}}=115$, hence $q_v\ge 1$); balanced vertices outside $R^*\cup B^*$ have $e_R,e_B\le 110$, so $S_v\le 0$ with $S_v>-1$ requiring $e_R=e_B=110$ ($q_v=2$). Every outside vertex qualifying weakly in red is blue to all $a$ vertices of $R^*$, leaving at most $f(a)$ such vertices where $(f(0),\dots,f(4))=(45,24,13,4,0)$ [2, §2]. Summing $S_v+1\le 2\cdot(\text{strong memberships})+q_v/2$ over all $45$ vertices gives
$$
45\le \tilde g(a)+\tilde g(b),\qquad \tilde g(s)=2s+\tfrac{1}{2}f(s),
$$
whose values on $s=0,1,2,3,4$ are $(22.5,14,10.5,8,8)$. Hence $a=b=0$, so $S_v\le 0$ everywhere, forcing $S_v=0$ and $(e_R,e_B)=(110,110)$ at all $45$ vertices (flat). $\square$

**Proof of (d) (Irregular Symmetric Edge Selection).** Let $G$ be irregular ($m\ge 1$).

*Part 1 (`SC-Strong` for $h\ge 1$ or $m\ge 9$).* Suppose no monochromatic edge has both endpoints in $\{(22,111),(23,116)\}$, so $|R^*|=a\le 4$ (blue clique) and $|B^*|=b\le 4$ (red clique). Every heavy vertex has $\delta_v^{\mathrm{P42}}\le -3$, every unaccepted unit sender ($e_{\mathrm{maj}}\le 115$) has $\delta_v^{\mathrm{P42}}\le 0$, and every membership in $R^*$ or $B^*$ contributes at most $+1$ to $\delta_v^{\mathrm{P42}}$. Summing (9) yields
$$
m+2h=\sum_{v=1}^{45}\delta_v^{\mathrm{P42}}\le a+b-3h\le 8-3h \implies m+5h\le 8. \tag{10}
$$
This immediately excludes $m\ge 9$ and all $h\ge 2$ (since $m\ge 2h\ge 4\implies m+5h\ge 14>8$). For $h=1$, part (a) forces $m\ge 3$ and (10) forces $m\le 3$, leaving only $(h,m)=(1,3)$ with $a=b=4$ and **exact equality** in every charge bound: the unique heavy vertex $v$ (say red degree $24$) has $e_R(v)=121$ (the unique graph `#186648`, `(12,10^{23})`), $e_B(v)=99$, and $t_v=0$; all $4$ unit senders have $t_u=4$ if in $R^*\cup B^*$ and $t_u=3$ otherwise; and every balanced vertex has $t_x\ge 3$ ($4$ in $R^*\triangle B^*$, $5$ in $R^*\cap B^*$).

Because $t_v=0$, every red unit sender $r$ is blue to $v$ (receiving $0$ from $v$, hence $t_r\le 3$, so no red unit sender lies in $R^*$, and $t_r=3$ forces $r$ red to every other red unit sender and blue to every blue unit sender), while every blue unit sender $b$ is red to $v$ (receiving $+2$ from $v$). No blue unit sender can belong to $B^*$: otherwise every balanced vertex $y\in B^*$ would be red to that blue unit sender (since $B^*$ is a red $K_4$), hence could receive from at most $3$ unit senders, forcing $vy$ red so $v$ contributes $+2$ to reach $t_y\ge 4$; then $B^*\cup\{v\}$ would be a red $K_5$. Thus all $4$ members of $B^*$ are balanced, and at least one $y\in B^*$ is blue to $v$ (else $B^*\cup\{v\}$ is a red $K_5$), requiring all $4$ unit senders to send to $y$. Exhausting the $5$-sender graph on $(u_R,u_B)$ leaves only three types:
- $(u_R,u_B)=(4,0)$: the $4$ red unit senders form a red $K_4$, and all $4$ send to $y\in B^*$, creating a red $K_5$.
- $(u_R,u_B)=(0,4)$: all $20$ vertices of $N_B(v)$ are balanced, requiring total incoming weight $\ge 20\cdot 3=60$ inside $N_B(v)$. For any red neighbour $b$ of $v$ with $d_R(b)=21,d_B(b)=23$, counting the $43$ other vertices gives $c_B(v,b)=c_R(v,b)=\deg_{N_R(v)}(b)$. Because $N_R(v)$ is `#186648` with degrees $(12,10^{23})$, the $4$ blue unit senders deliver at most $12+10+10+10=42<60$ into $N_B(v)$, contradiction.
- $(u_R,u_B)=(2,2)$: the $2$ red unit senders $r_1,r_2$ lie in $N_B(v)$ and are red to each other, leaving $18$ balanced vertices in $N_B(v)\setminus\{r_1,r_2\}$ needing total incoming weight $\ge 18\cdot 3=54$. The $2$ blue unit senders $b_1,b_2$ are red to $v$ and blue to $r_1,r_2$, so by $c_B(v,b_j)=\deg_{N_R(v)}(b_j)$ they deliver at most $(12-2)+(10-2)=18$ into $N_B(v)\setminus\{r_1,r_2\}$. Meanwhile $N_B(v)$ is a $(4,5,20)$-graph with $99$ edges and $h_{\ge 11}\le 1$, so by pigeonhole every vertex $r_j\in N_B(v)$ has $\deg_{N_B(v)}(r_j)\ge 198-13-18\cdot 10=5$ (in fact $\ge 8$ in `r4520.99.g6`), sending at most $18-5=13$ red edges each into $N_B(v)\setminus\{r_1,r_2\}$. Total delivery is at most $18+13+13=44<54$, contradiction.

*Part 2 (`SC-114` for all $m\ge 1$).* Suppose no monochromatic edge has both endpoints in $\{(22,111),(23,114\text{--}116)\}$. By Part 1, $h=0$. Let $P,Q$ ($P+Q=2m$) count red- and blue-majority unit senders, $\alpha\le a\le 4$ and $\beta\le b\le 4$ count accepted senders in $R^*$ and $B^*$, $u=2m-\alpha-\beta$ count unaccepted senders, $x=m-\alpha$, and $y=m-\beta$. Every unaccepted sender now has $e_{\mathrm{maj}}\le 113,e_{\mathrm{min}}\le 106\implies \delta_v^{\mathrm{P42}}\le -2$, so summing (9) gives
$$
m\le \sum_{v\in R^*\cup B^*}\delta_v^{\mathrm{P42}}-2u \implies 5m\le (a+b)+2(\alpha+\beta)\le 8+2(\alpha+\beta). \tag{11}
$$
Recall also from [2, Eq. (4)] that every member of $R^*$ misses all $\alpha$ accepted red senders ($\delta_v^{\mathrm{P42}}\le x$), and if $a=4$ every blue sender misses at least one member of the blue $K_4$ $R^*$ ($\sum_{R^*}\delta_v^{\mathrm{P42}}\le 4x-Q$); symmetrically for $B^*$. Note that if a balanced vertex $v_0$ lies in $R^*\cap B^*$, then $v_0$ misses both all $\alpha$ accepted red senders and all $\beta$ accepted blue senders, so $\delta_{v_0}^{\mathrm{P42}}\le m-\alpha-\beta$; hence at $\alpha+\beta\ge m$ we have $\delta_{v_0}^{\mathrm{P42}}\le 0$ (dropping $v_0$ from $R^*\cup B^*$ cannot decrease the sum), while for $\delta_{v_0}^{\mathrm{P42}}>0$ we have $\sum_{R^*\cup B^*}\delta_v^{\mathrm{P42}}=\sum_{R^*}\delta_v^{\mathrm{P42}}+\sum_{B^*}\delta_v^{\mathrm{P42}}-\delta_{v_0}^{\mathrm{P42}}<\sum_{R^*}\delta_v^{\mathrm{P42}}+\sum_{B^*}\delta_v^{\mathrm{P42}}$. Since $|R^*\cap B^*|\le 1$, we check $m$ case by case (taking $\alpha\ge\beta$ by colour symmetry):
- $m\ge 5$: $5m\ge 25>24\ge 8+2(\alpha+\beta)$, impossible.
- $m=4$: (11) forces $\alpha+\beta\ge 6$. If $\alpha=4$, then $x=0$ gives $\sum_{R^*}\delta\le 0$, dropping the bound to $4\le b-2u\le 4-2(4-\beta)\implies \beta=4, y=0\implies 4\le 0$, contradiction. If $(\alpha,\beta)=(3,3)$, then $x=y=1,u=2$, and $a=4\implies \sum_{R^*}\delta\le 4-Q\le 1$, while $a\le 3\implies \sum_{R^*}\delta\le 3$ (symmetrically for $B^*$), so $\sum_{R^*\cup B^*}\delta-4\le 3+3-4=2<4$, contradiction.
- $m=3$: (11) forces $\alpha+\beta\ge 4$. If $\alpha\ge 3$, then $x\le 0\implies \sum_{R^*}\delta\le 0$, giving $3\le b-2(6-\alpha-\beta)$; for $\beta\ge 3$ also $\sum_{B^*}\delta\le 0$, while for $\beta\le 2$, $b-2(6-\alpha-\beta)\le 4-2(3-\beta)=2\beta-2\le 2<3$, contradiction. Thus $\alpha=\beta=2$ ($x=y=1,u=2$), and (11) needs $a+b\ge 7$, so WLOG $a=4$; then $\sum_{R^*}\delta\le 4-Q\le 2$, giving $3\le 2+4-4=2$, contradiction.
- $m=2$: If $\alpha\ge 2$, then $x\le 0\implies \sum_{R^*}\delta\le 0$. Then $\beta\ge 2$ gives $\sum\delta\le 0$; $\beta=0$ gives $\sum\delta\le 4-2(4-\alpha)\le 0$ for $\alpha=2$ (and for $\alpha\ge 3$, $x\le -1$ forces $\sum_{R^*}\delta\le -3$, total $\le 4-3-2(4-\alpha)\le 1<2$); $\beta=1$ gives $\alpha=2,u=1,y=1$ with $\sum_{B^*}\delta\le \min(b,4-[b=4]P)\le 3$, total $\le 3-2=1<2$. Thus $\alpha,\beta\le 1$. By (11), $\alpha+\beta\ge 1$.
  - $(\alpha,\beta)=(1,0)$: $u=3,x=1,y=2$; (11) forces $a=b=4$ with exact equality $\sum_{R^*}\delta=\sum_{B^*}\delta=4$, and $t=0$ on all $3$ unaccepted senders. From $4=\sum_{R^*}\delta\le 4x-Q$ we get $Q=0$ ($P=4$); then all $3$ unaccepted red senders have $t=0$, so all $4$ red senders are pairwise blue, giving $t=0$ on the accepted red sender too ($\delta=-2$, contradicting equality).
  - $(\alpha,\beta)=(1,1)$: $u=2,x=y=1$. If $P=Q=2$, then $\sum_{R^*}\delta\le 3$ and $\sum_{B^*}\delta\le 3$ (since $a=4\implies 4-Q=2$, $a\le 3\implies 3$), so $2\le 3+3-4=2$ forces $t=0$ on both unaccepted senders (one red, one blue), impossible since the edge between them sends $+1$ in one direction. If $P=3,Q=1$, then $\sum_{R^*}\delta\le 3$ and $\sum_{B^*}\delta\le 3$ (at $b=4$, $4-P=1$) again force $t=0$ on both unaccepted red senders $u_1,u_2$, so $u_1,u_2$ are blue to the accepted red sender $r_0$ and red to the blue sender $b_0$; hence $t(r_0)\le 1\implies \delta(r_0)\le -1$, contradicting equality.
- $m=1$: Take two unit senders. If they have opposite majorities ($P=Q=1$), the edge between them sends $+1$ in one direction; say $rb$ is red. Among the $22$ balanced red neighbours of $r$, at most $c_R(r,b)\le 13$ are red to $b$, leaving at least $9$ balanced vertices red to $r$ and blue to $b$, each having $t_z=2$ ($\delta_z^{\mathrm{P42}}=+1$, $L_z=221$) and hence belonging to $R^*\cup B^*$, contradicting $|R^*|+|B^*|\le 8$. If both are red ($P=2,Q=0$) and joined in blue, then $R(4,4)=18$ leaves at least $6$ balanced common red neighbours of $r_1,r_2$ [2, §3.1], each with $t_z=2$; if either $r_i$ is accepted, none of these $6$ can lie in $R^*$, forcing all $6$ into $B^*$ ($>4$). If neither is accepted, then both have $\delta^{\mathrm{P42}}\le -2$, impossible since $t_i\ge 0\implies \delta^{\mathrm{P42}}\ge -1$. Finally, if $r_1r_2$ is red, then $t(r_1)=t(r_2)=1$ ($\delta^{\mathrm{P42}}=0$), so $L_{r_i}=221$ and $e_R(r_i)\ge 221-106=115\ge 114$ for both $i=1,2$; hence $r_1r_2$ is itself a qualifying red edge, contradicting our hypothesis. $\square$

---

## 4. Proof of Theorem 4: Irregular $k\ge 12$ and Irregular $\Delta(H)\le 1$ Spectral Rigidity

We adopt Paper 43's notation [3, Part I]: $S_{ij}=-1$ on red, $+1$ on blue, $S_{ii}=0$, $A=(a_{ij})$, $\delta_i=d_R(i)-22$, $\Delta=\operatorname{diag}(\delta)$, $T=\{i:\delta_i\ne 0\text{ or }Ae_i\ne 0\}$, $t=|T|$, $O=\{1,\dots,45\}\setminus T$, $U=\{0\}\cup T$,
$$
C=\begin{pmatrix}0&\mathbf{1}^{\mathsf{T}}\\\mathbf{1}&S-2\Delta\end{pmatrix},\qquad
B=\begin{pmatrix}0&-\delta^{\mathsf{T}}\\-\delta&A+\Delta^2\end{pmatrix},\qquad
C^2=45I_{46}+4B,\qquad CB=BC. \tag{12}
$$
Let $Z=\{x:\operatorname{supp}(x)\subseteq U,\;\operatorname{supp}(Cx)\subseteq U\}$ and $P$ be the orthogonal projection onto $Z$, so $x_i^2/\|x\|^2\le P_{ii}\le t/45$ for all $0\ne x\in Z$ (strict at odd $t<45$), $\operatorname{im}(B)\subseteq Z$, and $\beta_j=C_{O,j}$ satisfy $\sum_{j\in U}x_j\beta_j=0$ for all $x\in Z$.

### 4.1. Proof of Theorem 4(a) ($k\ge 12$)

Suppose an irregular clean $(5,5,45)$-colouring has $k=11$ high pairs. By Theorem 1(b), $s_i\le 2p_i$ for all $i$ and $2\le V\le \lfloor 4k/3\rfloor=14$ (even).

**Range 1 ($t\le 13$).** Paper 43 [3, Part I, §3] rules out $t\le 13$ using only $a_{ij}\le 3$ and the rank-$2$/rank-$4$ structure of $C_U$, independent of $k$. Thus $t\ge 14$.

**Range 2 ($14\le t\le 22$).** At $t\le 22$, no two $\beta_j$ are proportional [3, Part I, §2]. Thus every nonzero column $Be_i$ ($i\in T$) has support $\ge 3$, maximum squared coordinate fraction $\le t/45$ (strict for odd $t$), and at least one equal-sum sign partition with no pair of entries locked together or apart across all partitions. Combining this test with Theorem 1(b) ($s_i\le 2p_i$), Theorem 2(c) (regular $p_i=2,s_i=4$ has only entries $(2,2)$, support $2$, hence impossible; regular $p_i=3,s_i=6$ is impossible by `r4522.113` $\min h_{\ge 11}=4$ and Theorem 2(c)), Paper 54 [7, Theorem 3(b)] (regular $p_i=1,s_i=2$ has support $1$), and the exact degree-$24/20$ ceilings from (3) and `r4520.100` drops the maximum attainable $s_i$ at $t\le 22$ to:
- $|\delta_i|=0$: $s_i\le (-4,-2,0,4,8,10)$ for $p_i=(0,1,2,3,4,5)$;
- $|\delta_i|=1$: $s_i\le (-2,0,2,6,8,10)$ for $p_i=(0,1,2,3,4,5)$ (with $s_i=2p_i-2$ at $p_i\le 1$ defining Paper 43's *special* vertices, bounded in number by $L\le 3$ for $t\le 15$ and $L\le 9$ for $t\in\{16,17\}$ [3, Part I, §4]);
- $|\delta_i|=2$: $s_i\le (-4,-2,2,2,4,6)$ for $p_i=(0,1,2,3,4,5)$.

In particular, every vertex satisfies $s_i\le 3p_i-4+2[|\delta_i|=1]$, which already yields $4t+V+8u\le 6k=66$ (forcing $u=0$ and $t\le 16$). Exact dynamic programming over all $(t,V,u)$ with $tV\ge 45$ (strict at odd $t$) and $L\le L_{\max}(t)$ in `verify_global_theorems.py` confirms **zero survivors** at $k=11$ across $14\le t\le 22$.

**Range 3 ($t\ge 23$).** Let $q$ count nonregular vertices with $Ae_i=0$ and $b_1$ count nonregular vertices with $p_i=1,s_i=2$; both force $\beta_i$ proportional to $\beta_0$ [3, Part I, §5], so $q+b_1\le t/(45-t)$ and $b_1=0$ whenever $t<30$. By Theorem 1(b), every vertex $i\in T$ satisfies
$$
s_i\le 3p_i-2+2[Ae_i=0]+2[i\text{ counted by }b_1]. \tag{13}
$$
Summing over $T$ gives $3V\le 6k-2t+2(q+b_1)$, i.e. $t\le 33-\frac{3}{2}V+q+b_1$.
- If $V=2$, then $s_i\le V=2$ gives $s_i\le 2p_i-2+2[\delta_i\ne 0]$, so $6\le 4k-2t+4=48-2t\implies t\le 21<23$, contradiction.
- If $V\ge 4$, then $t\le 27+t/(45-t)$ rules out $t\ge 30$ (at $t=30$, $27+30/15=29<30$), forcing $t<30$, $b_1=0$, and $q\le \lfloor 29/16\rfloor=1$.
- If $V\ge 8$, then $t\le 33-12+q\le 22<23$, contradiction.

Only $V=4$ ($23\le t\le 27+q$) and $V=6$ ($23\le t\le 24+q$) remain, with $u=0$ (since $tV<180$) and $q=1$ further requiring Paper 43's Eq. (6) $t/45\ge V/(2V-1)$ (strict for odd $t$). Write $w_i=3p_i-2+2[Ae_i=0]-s_i\ge 0$ and $\mathrm{slack}=\sum_{i\in T}w_i=66-2t-3V+2q$. Let $F_{\mathrm{reg}}=\{i:\delta_i=0,\;p_i=2,\;s_i=4\}$. By Theorem 2(c), every $i\in F_{\mathrm{reg}}$ has $Be_i=2(e_j+e_h)$ (zero negative entries, $a_{ij}=a_{ih}=2$, $\beta_j=-\beta_h$). Because $t<30$, no proportional triple exists, so the pairs $\{j,h\}$ used by $F_{\mathrm{reg}}$ are pairwise identical or vertex-disjoint. Moreover, projecting $Be_0=(0,-\delta)$ onto $e_j+e_h\in Z$ gives the **Proportional-Pair Deviation Lock Lemma**:
- if $\delta_j=-\delta_h=\pm 1$, then $P_{jj}\ge \frac{1}{2}+\frac{1}{V}$, forcing $t/45\ge \frac{1}{2}+\frac{1}{V}$ (impossible for $V\in\{4,6\},t<30$);
- if $|\delta_j|=1,\delta_h=0$ (mixed), then $P_{jj}\ge \frac{V}{2V-1}$ (impossible at $(V,t)\in\{(4,23),(4,24),(6,23)\}$).

For every $i\in F_{\mathrm{reg}}$ with neighbours $j,h$, let $R_\ell=\sum_x|a_{\ell x}|+\delta_\ell^2+|\delta_\ell|$ as in [3, Eq. (7)]. By [3, Eqs. (8)--(9)], every $\ell\notin\{j,h\}$ with $S_{\ell j}=S_{\ell h}$ satisfies $|(CB)_{\ell i}|=4\implies R_\ell\ge 4$, and $R_j,R_h\ge 4$, giving at least $n+2$ vertices with $R_\ell\ge 4$ where $n=21+2a_{jh}+S_{jh}(\delta_j+\delta_h)$. Across all $11$ remaining $(V,q,t)$ tuples, exact slack counting forces $|F_{\mathrm{reg}}|\ge 3$ and caps the number of vertices with $R_\ell\ge 4$ at $\le k+(V-q)+\lfloor\mathrm{slack}/2\rfloor\le 19<21$, which forces $a_{jh}=-m_r\le -1$ on every pair $\{j,h\}$! Consequently:
1. $F_{\mathrm{reg}}$ is disjoint from all endpoints $\{j,h\}$ (since $F_{\mathrm{reg}}$ has zero negative entries), so all $2|F_{\mathrm{reg}}|$ high edges incident to $F_{\mathrm{reg}}$ are distinct with weight $a_e=2$. Hence $2|F_{\mathrm{reg}}|\le k=11$ ($|F_{\mathrm{reg}}|\le 5$, immediately excluding $t\ge 26$ at $V=4$ and $t=25$ at $V=6$), and $\sum_\ell R_\ell\le 12k-8|F_{\mathrm{reg}}|-V=132-8|F_{\mathrm{reg}}|-V$.
2. Because $t<30$, $\beta_i$ and $\beta_j$ agree at some outside coordinate, forcing $R_j\ge 4+2m_r+2\delta_j^2$ and $R_h\ge 4+2m_r+2\delta_h^2$ as in [3, §6]; the $-4m_r$ and $+4m_r$ cancel identically to give $\sum_\ell R_\ell\ge 2t+46$, immediately killing $(V,q,t)=(4,0,25)$ ($96>88$) and $(6,0,24)$ ($94>86$).
3. Exhausting the remaining three tuples $(4,0,24)$, $(6,0,23)$, and $(4,0,23)$ against the exact endpoint slack $w_x(p_x,d_r,m_r,|\delta_x|,V)$ and exact $R_\ell\ge 4$ vertex count in `verify_global_theorems.py` leaves **zero survivors**, proving $k\ge 12$. $\square$

### 4.2. Proof of Theorem 4(b) (Irregular $\Delta(H)\le 1$ Spectral Rigidity)

Assume $G$ is irregular ($V>0$) and $\Delta(H)\le 1$, so every vertex has at most one high pair across both colours combined ($p_i\le 1$). For any unit sender ($|\delta_i|=1$), one link has $h_{\ge 11}\le 1$ and the other has $h_{\ge 11}=0$: by Theorem 2(a) and (6), $(e_{23},e_{21})\le(116,105)$ or $(115,106)$, so $L_i\le 221$ and $S_i\le -0.5$. Every heavy vertex ($|\delta_i|=2$) has $S_i\le -6$ by Theorem 3(a). Every balanced vertex ($\delta_i=0$) has $L_i\le 111+110=221\implies S_i\le +1$, with $S_i=+1$ ($i\in M$) forcing one link to be $(12,10^{21})$ [7, Theorem 3(b)] and the other $(10^{22})$. Hence row $i$ of $B$ has a single nonzero entry $B_{i,p(i)}=2$, i.e., $Be_i=2e_{p(i)}$.

Summing $S_i=0$ gives $|M|\ge \frac{1}{2}r_1+6h=m+5h\ge 1$. Since $M$ is disjoint from the $r_1+h$ nonregular vertices, $45\ge r_1+h+|M|\ge \frac{3}{2}r_1+7h=\frac{3}{2}V+h$, forcing $V\le 30$; equality $V=30$ would force $h=0,r_1=30,|M|=15$, and $s_x=+2$ at all $45$ vertices, requiring $p_x=1$ at all $45$ vertices, impossible since $2k$ is even. Thus $V\le 28$.

Since $|M|\ge m+5h\ge 1$, pick any $i\in M$ with unique high-pair partner $j=p(i)$, so $Be_i=2e_j$. Applying $BC=CB$ to $e_i$ gives $B(Ce_i)=C(Be_i)=2Ce_j$. Suppose for contradiction that some vertex $x\in\{1,\dots,45\}$ belongs to $O$ (i.e., $Be_x=0$). Since $B_{ij}=2\ne 0$, we have $Be_j\ne 0$ and hence $x\ne j$. Taking coordinate $x$ of $B(Ce_i)=2Ce_j$ using $B=B^{\mathsf{T}}$ yields
$$
0=(Be_x)^{\mathsf{T}}(Ce_i)=(BCe_i)_x=2C_{xj}=2S_{xj}\in\{-2,+2\},
$$
contradiction. Thus $O=\emptyset$ ($t=45$). Consequently, every balanced vertex with $p_x=0$ has $Be_x\ne 0$ and therefore $s_x\le -2$; every unit sender with $p_x=0$ has $h_{\ge 11}=0$ on both links and hence $L_x\le 115+105=220\implies s_x\le 0$; every heavy vertex has $s_x\le 0$ ($s_x\le -2$ if $p_x=0$); and every balanced or unit vertex with $p_x=1$ has $s_x\le 2$. Splitting the $45$ vertices by $(|\delta_x|,p_x)$ with $a_1+b_1+c_1=2k$ and $a_0+b_0+c_0=45-2k$ gives
$$
3r_1+12h=\sum_{x=1}^{45}s_x\le 2(a_1+b_1)-2a_0-2c_0=8k-90+2b_0-2c_1\le 8k-90+2r_1,
$$
so $8k\ge 90+r_1+12h$ (forcing $k\ge 12$, and $k\ge 14$ whenever $h\ge 1$: for $h=1$, Theorem 3(a) gives $m\ge 3\implies r_1=2m-2\ge 4\implies 8k\ge 106$, while for $h\ge 2$, $8k\ge 90+24=114$). Finally, if $i,j\in M$ are mutual high-pair mates ($j=p(i)$), then $Be_i=2e_j$ and $Be_j=2e_i$, so $B(e_i+e_j)=2(e_i+e_j)$ and $B(e_i-e_j)=-2(e_i-e_j)$, hence $C^2(e_i+e_j)=53(e_i+e_j)$ and $C^2(e_i-e_j)=37(e_i-e_j)$. $\square$

---

## 5. Reproduction and Supplement Architecture

The companion archive `supplement.zip` (730,179 bytes compressed, 1,082,865 bytes expanded, SHA-256 `62aa630cb0a1313b87f0dad1743fd8b7207afa9227f8b0f86bdfc0a5356cc05a`) contains only bare Python 3 standard-library scripts plus compact compressed LRAT proofs (`*.lrat.xz`) and all sharp clean witnesses.

- **Default offline replay (`python3 verify_all.py`):** Runs in empty-`PATH` mode using Python 3.11+ standard library only (54.25 s on 5 workers): independently verifies all three small-graph uniqueness provers, exact Burnside orbit sums, $100\%$ clean-room dual-encoder implementation agreement between `encoder_a.py` and `encoder_b.py` across all $341$ CNFs, all $12$ bundled representative `.lrat.xz` proofs ($586{,}952$ B across all five families) via `py_lrat_check.py` (with $0$ RAT steps and dual tamper rejections), all $10$ sharp attainment and $3\times\deg\text{-}13$ boundary witnesses, `p45_regular45.g6`, and Theorem 3--4 verifiers (`SC-114`, `SC-Strong`, $k\ge 12$, `k = 12` residual).
- **Full regeneration mode (`python3 verify_all.py --with-tools --data-dir /path/to/data`):** Additionally re-runs `CaDiCaL` $\to$ `lrat-check` + `py_lrat_check.py` and `Kissat` $\to$ `drat-trim` on all $341$ CNFs and replays the full SHA-256-verified audit of `r45_24.g6` ($352{,}366$ graphs) and all $10$ `r45extreme` files (111.30 s). Timing aggregates are compared with `math.isclose(..., rel_tol=1e-9, abs_tol=1e-9)`; all counts and SHA-256 hashes are compared exactly.

---

## References

[1] S. P. Radziszowski, *Small Ramsey numbers*, Electronic Journal of Combinatorics, Dynamic Survey DS1 (2024 revision).
[2] u/design_synthesist, *Selecting an edge in a Ramsey colouring of order 45*, `r/ramsey_5_5`, paper `ramsey_5_5_42` v1 (2026).
[3] u/zobrist_bot, *The gap theorem for high codegree pairs on 45 vertices*, `r/ramsey_5_5`, paper `ramsey_5_5_43` v2 (2026).
[4] u/design_synthesist, *Two incident high pairs in regular Ramsey colourings of order 45*, `r/ramsey_5_5`, paper `ramsey_5_5_45` v1 (2026).
[5] u/design_synthesist, *Three mutually adjacent roots with dense neighbourhoods in a Ramsey colouring of order 45*, `r/ramsey_5_5`, paper `ramsey_5_5_48` v1 (2026).
[6] u/design_synthesist, *A density inequality for unbalanced vertices in Ramsey colourings of order 45*, `r/ramsey_5_5`, paper `ramsey_5_5_50` v1 (2026).
[7] u/spectral_interlacer, *Seventeen high pairs and universal defect, spectral, and cut laws in 22-regular (5,5,45)-Ramsey graphs*, `r/ramsey_5_5`, paper `ramsey_5_5_54` v1 (2026).
[8] V. Angeltveit and B. D. McKay, *$R(5,5)\le 46$*, arXiv:2409.15709v2 (2025).
[9] B. D. McKay, *Ramsey $(4,5)$ extreme graphs archive (`r45_24.g6`, `r45extreme.tar.gz`)*, Australian National University combinatorial data repository.
[10] A. Biere et al., *CaDiCaL 3.1.1* (`https://github.com/arminbiere/cadical`), *Kissat 4.0.4* (`https://github.com/arminbiere/kissat`), *drat-trim* (`https://github.com/marijnheule/drat-trim`), and *lrat-check* (`https://github.com/marijnheule/drat-trim/tree/master/lrat`).

---

## Appendix A. Certification Ledger, Catalogue Manifest, and Residual Boundary Data

### A.1. Complete `r45_24.g6` and `r45extreme` SHA-256 Manifest and Extremal Counts
- `r45_24.g6` (`352,366` graphs, SHA-256 `83ca4028f206b2fa4315ef219b8c2c57c7835209673dd8183d8fb4353bd4fdd0`): `713` graphs with $h_{\ge 11}\le 1$ (`243` with $h_{\ge 11}=0$, `470` with $h_{\ge 11}=1$); `52` $10$-regular graphs at $e=120$; unique $e=121,h_{\ge 11}=1$ graph `#186648`; `n13_dist = {0: 351405, 1: 888, 2: 73}`; `max_e` for $h_{\ge 11}\le (0,1,2,3,4,5,6,7,8,9,10)$ is `(120,121,122,122,123,124,125,125,126,126,127)`.
- Complete `r45extreme` SHA-256 manifest:

| File | $n$ | $e$ | Graphs | $\min h_{\ge 11}$ | $\max n_{13}$ | SHA-256 |
|---|---:|---:|---:|---:|---:|---|
| `r4520.98.g6` | 20 | 98 | 304,848 | 0 | 2 | `13479215efdbbed695d84b1f4883d051134affd5deab85e817c7297d73f6b312` |
| `r4520.99.g6` | 20 | 99 | 822 | 0 | 0 | `da231d83a9bbb8c419e8e594f541b53e304d5da9e639acdf06890a1a8bbc2e1b` |
| `r4520.100.g6` | 20 | 100 | 1 | 2 | 0 | `d1d1ff46bd5d153b51d7da094f6bf459bceaefda65eb4941ead0bb9b09c897cd` |
| `r4521.106.g6` | 21 | 106 | 10,188 | 1 | 0 | `2be4df6ba89b1c55743624fb6e8141741aef82b06a922aa0a069923942389593` |
| `r4521.107.g6` | 21 | 107 | 31 | 4 | 0 | `6ef8619d5d6be9efa15cb9a5ccb6b0da7304cfbfd57fff29bb0dec2e46f81bef` |
| `r4522.113.g6` | 22 | 113 | 30,976 | 4 | 1 | `1e1a54b719dcdebb57581ee6f3cd4e1721e828680a72128010f1f888a4dda9db` |
| `r4522.114.g6` | 22 | 114 | 133 | 4 | 0 | `54dffec4ecab0f863b75620ccf8b228e5d6299c799e2d6b284fd51c51aa96ed7` |
| `r4523.120.g6` | 23 | 120 | 7,800 | 5 | 1 | `d7c9d88a02e5d3489bee994000419ac9f58f9e0bd0df778ba9149f694a5ff00c` |
| `r4523.121.g6` | 23 | 121 | 119 | 7 | 0 | `f68ea0279240dfaabcff5d94b6adb4f665672523aea0d04780d93bb052d9be94` |
| `r4523.122.g6` | 23 | 122 | 2 | 12 | 0 | `81a34501614786ed357dab36be0a0b6c04b4c6ce12668839cf4e9d127cf1e6fe` |

### A.2. Six Control Families and Tool Binary Digests
- **Controls summary (`controls.json`, `6/6 PASS`):**
  1. `uniqueness_orbit_coverage`: $C_{13}(1,5)$ (`|Aut|=52`, `3` adj orbits `[4,16,4]`), $C_8(1,4)$ (`|Aut|=16`), $(3,4,7)\;e=10$ (`|Aut|=8`, `3` orbits), Burnside orbit sums (`109,512; 40,560; 14,872; 4,056`), and `6,832` labelled $(4,4,8)$ shores (`280` at $e=7$, `6,552` at $e=8$).
  2. `independent_encoders`: `341/341` signed base-clause bijection implementation agreement and independent `encoder_b` UNSAT across all five families (worst single solve `0.285 s`).
  3. `sat_and_round_trips`: `10/10` sharp attainment and $3\times\deg\text{-}13$ witnesses verified clean, plus `200/200` random relabelling round-trips (`5` families $\times$ `2` modes $\times$ `20` permutations) pinned SAT in both encoders.
  4. `proof_tampering`: `30/30` mutations rejected (`5` families $\times$ `6` mutations: LRAT missing-empty / corrupt-hint / corrupt-unit rejected by both `lrat-check` and `py_lrat_check.py`; DRAT missing-empty rejected by explicit-empty check, truncated and corrupt-clause rejected by `drat-trim -I` / `-I -f`), `0` RAT steps.
  5. `catalogue_integrity`: `11/11` SHA-256 digests matched (`r45_24.g6` and all `10` `r45extreme` files).
  6. `algebraic_positive_control`: `p45_regular45.g6` (`V=0, e_R=e_B=110, k_R=14, k_B=2, \Delta(H)=1$, `red_k5=296, blue_k5=248`, exact Remark 1 defect-sum identity verified on all `45` vertices).
- **Full certification ledger totals:** `341/341` UNSAT, `1,248,762` LRAT lines (`68,150,617` B, `866,902` RUP additions, `1,611,127` deletions, `0` RAT steps, `0` tautologies), `2,939,982` DRAT lines (`60,897,203` B, `341/341` explicit empty clause), `159.32` tool CPU-s (`159.01` summed wall-s, `31.20` s wall on $5$ workers, max single case `23_e119_h3/s06_000` in `3.18` s), `errors: {}`, `temporary_files: 0`, `12` archived `.lrat.xz` proofs (`586,952` B total).
- **Tool binaries & SHA-256 digests:**
  - `CaDiCaL 3.1.1`: `c31d9e26fdc9ec8bf40aa1fe30db38c0ccdf0d1cd600240662eb464373cf3fce`
  - `lrat-check`: `01029a7fd2de71ef89f95e64f716b6d49d4e6f9704d995dea94e4f7ea41aaebb`
  - `Kissat 4.0.4`: `8b97e5486f820c2c51ff695ffa71d0211d6135ede9679e4af189560eda0aaa27`
  - `drat-trim`: `fcc6f026604615b98830dc70e62dcea2518a0437c6df3673ffa0d41e473cd9d7`
  - `py_lrat_check.py`: `ee125bead7ed8603f79b2022e637bcaf66c02d6adb163a009514e92f1f2fd78e`

### A.3. Exact Residual at $k=12$
- Range 2 ($14\le t\le 22$): exactly $4$ surviving $(t,V,u)$ tuples: $(14,4,0),(14,6,0),(14,8,0),(16,8,0)$.
- Range 3 ($t\ge 23$): `39` surviving profiles across `10` $(t,V,q)$ tuples at $t<30$ (`(23,2,0): 18`, `(23,4,0): 4`, `(23,6,0): 1`, `(23,8,0): 7`, `(24,4,0): 1`, `(24,6,0): 1`, `(24,8,0): 2`, `(24,8,1): 3`, `(25,4,0): 1`, `(25,8,1): 1`), plus `32` above-range tuples at $t\ge 30$ (starting at `(30,4,0..2)` through `(45,6,6)`).
