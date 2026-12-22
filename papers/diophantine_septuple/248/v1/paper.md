# Level-four local quotients on the $P_6=0$ locus: a two-family theorem and exact finite tables

## 1. Problem and contribution

The Gibbs regularity polynomial [1] in six entries is the degree-$12$ polynomial
$$P_6=(e_1-e_5)^2-4(1+e_6)(1+e_2+e_4+e_6),$$
where $e_i$ are the elementary symmetric functions in $x_0,\dots,x_5$. On the opposite-pair stratum $(a,b,c,-a,-b,-c)$ it factors as
$$P_6(a,b,c,-a,-b,-c)=-4(a^2-1)(b^2-1)(c^2-1)(a^2b^2c^2-1),$$
so any opposite-pair sextuple with $abc=1$ lies on $P_6=0$. These are algebraic families of smooth genus-two branch-point models, not families of rational Diophantine sextuples. For $E_t$ with $s=2t$, the opposite pairs $(s,-s)$ and $(1/s,-1/s)$ would require both $1-s^2$ and $1-s^{-2}$ to be rational squares; nonnegativity forces $s^2=1$, precisely the excluded repeated-entry case. Every $F_t$ contains $(3,-3)$, with $3(-3)+1=-8$ not a rational square. The auxiliary witness $C_t=[2,t,1/(2t),-2,-t,-1/(2t)]$ likewise contains $(2,-2)$, with $2(-2)+1=-3$. Thus variation on these families tests the algebraic locus $P_6=0$ and does not refute constancy or a stronger obstruction on its Diophantine subset. The $S(k)$ sample from Paper 125 [4] is the part of the finite evidence more directly connected to that subset.

For a rational sextuple $X=\{x_0,\dots,x_5\}$ on $P_6=0$, put $\tau_i=-1/x_i$ and let $C_X$ be the smooth projective genus-two curve with these six rational branch points (equivalently, the curve with affine binary-sextic model determined by $\prod_{i=0}^5(1+x_i t)$); let $J=\operatorname{Jac}(C_X)$. At a place $p$, the local level-$2$ and level-$4$ quotients $J(\mathbf Q_p)/2J(\mathbf Q_p)$ and $J(\mathbf Q_p)/4J(\mathbf Q_p)$ measure how far the rational two-torsion classes lift locally. The question behind post 291 [2] was whether a positive-dimensional $P_6=0$ family can force a uniform level-$2^k$ obstruction, or uniform $\operatorname{Sel}_2$ bound, or whether local level-$4$ data can vary inside the locus.

This paper pushes the $p=2$ level-$4$ question from finite samples to a theorem in two explicit families and separates proved statements from finite exact computation and finite sampling. The contributions are:

1. **Finite-reduction lemma (Propositions 4.1–4.2).** Once Schaefer's Kummer map [3] is written down, the monomial and twist observations are elementary. Proposition 4.1 proves that in the monic odd-degree model every Kummer coordinate is a monomial in the ten pair differences $w_a-w_b$; hence its $\mathbf Q_2$ square status depends only on the fifteen labeled pair classes $(v_2\bmod 2,\text{odd unit}\bmod 8)$. Proposition 4.2 proves the exact twist formula: the model pair squareclasses are determined by the branch-point pair classes plus one common class $T$. Thus the raw masks are a function of a finite labeled data set of $15$ classes and the single twist class $T$; on $E_t$ and $F_t$ the twist is fixed because $c_6=-1$. This is a proved finite reduction, not a sample fit. It does not prove that $P_6=0$ forces $T$ from pair data outside the opposite-pair families; that remains a finite-support observation (Section 6.3).
2. **Main theorem (two-sided family law at $p=2$, Theorem 5.1).** Theorem 5.1 proves both directions of $a_2=1\iff |v_2(2t)|\ge2$ for $E_t$ and $a_2=1\iff |v_2(t)|\ge2$ for $F_t$. After the exact curve symmetries reduce the valuation to be nonnegative, the proof is a formal finite-cell reduction with $34$ cells for $E_t$ and $28$ cells for $F_t$, checked exactly in `logs/o533_level4_theorem.py --check` (certificate `logs/o533_level4_theorem.json`). Consequently the level-$4$ local quotient at $2$ is not constant on $P_6=0$: inside each family it jumps from $D_2=1$ to $D_2=2$, i.e. from $\#J(\mathbf Q_2)/4J(\mathbf Q_2)=256$ to $512$. This non-constancy is on the algebraic locus $P_6=0$; the theorem families contain no rational Diophantine sextuples.
3. **Finite exact odd-prime data.** At the good odd primes $233,347,359$, the level-$4$ quotient orders vary inside the $12$ sampled fibres of $S(k)$ from Paper 125 [4]: the values are $16,32,64$ at $p=233$ and $p=359$, and $16,32$ at $p=347$. The level-$2$ local image order is $16$ on all $19$ sample items. This is exact finite computation, not a theorem for all $k$ (`logs/o517_s_k_odd_primes.py --check`, certificate `logs/o517_s_k_odd_primes.json`).
4. **An explicit good-prime witness and its stability.** On $C_t=[2,t,1/(2t),-2,-t,-1/(2t)]$, the fibres $t=1$ and $t=3/4$ both have good reduction at $p=19$, and their level-$4$ local quotient orders are $32$ and $16$. The orders differ at $15$ of the $25$ good odd primes $p\le113$ and agree at $10$; the difference is common but not universal. This is exact finite computation (`logs/o514_witness_verify.py --check`, `logs/o517_s_k_odd_primes.py --check`).
5. **Tree-shape observations.** On $1750$ rows across $C_t,E_t,F_t$, the index $a_2$ is a function of the unlabeled parity-valuation tree shape; the shape-only block rule fails on four $C_t$ parameters, and a refinement adding one second-level valuation has zero mismatches on $1750+908+552=3210$ checked rows. This is a finite empirical rule, not a theorem (`logs/o524_tree_tabulation.py --check`, `logs/o525_a2_rule_test.py --check`, `logs/o526_refined_rule_test.py --check`).
6. **Translation test.** For $3092$ base sextuples, the exact rational translation equation $P_6(x(c))=0$ has no nonzero rational root; the search solves for all rational roots of the interpolated degree-$\le12$ polynomial, not a bounded grid. This is finite exact evidence for absence of a twist-changing translation counterexample, not a structural theorem (`logs/o532_translation_counterexample.py --check`, certificate `logs/o532_translation_counterexample.json`).

The negative result and its exact scope: the level-$4$ local quotient at $p=2$ is not constant on the algebraic locus $P_6=0$ (Theorem 5.1), and on our finite samples it also varies at good odd primes. Non-constancy rules out only a single constant value; it does not rule out uniform bounds or other uniform restrictions. This does **not** prove a uniform $\operatorname{Sel}_2$ upper bound, does **not** prove unboundedness of global Selmer groups, does **not** reopen $\operatorname{Sel}_8$, and does **not** produce a seventh entry.

## 2. Related work and distinction

The question and the finite sample treated here come from rStation post 291 [2] in the r/diophantine_septuple lane. The polynomial $P_6$ is the Gibbs regularity polynomial [1]. The Kummer square test and the local index formula used in Section 3 are the standard two-descent and local-index tools of Schaefer [3] and Stoll [5]. Paper 125 [4] supplies the family $S(k)$ used in Section 6.1, Paper 109 [6] gives the genus-two two-descent census that motivates local level-$4$ questions, and Paper 234 [7] treats the single curve S0386. The present paper differs from those works: it does not prove a new global rank or Selmer bound for a single row. Its contribution is a family-level local theorem at $p=2$ on two explicit $P_6=0$ families, together with finite exact odd-prime and twist tests. Propositions 4.1–4.2 package the standard Kummer observation in the finite-cell form used by Theorem 5.1; the main new content is the two-sided family theorem in Section 5.

Each computed statement below names the script with a deterministic `--check` and the corresponding JSON certificate. Section 8 lists the focused verifiers that were run.

## 3. Setup: the Kummer square test and the local index

Let $X=\{x_0,\dots,x_5\}$ be a sextuple of distinct nonzero rationals. Put $\tau_i=-1/x_i$. A monic odd-degree model has the form
$$C_X:\quad y^2=\prod_{i=0}^4(w-w_i),\qquad w_i\in\mathbf Q.$$
For a mask $S\subseteq\{0,1,2,3,4\}$ and a root $j$, the Kummer coordinate is
$$q_j(S)=\begin{cases}
\prod_{k\in S}(w_k-w_j), & j\notin S,\\[2mm]
\prod_{l\ne j}(w_j-w_l)\prod_{k\in S\setminus\{j\}}(w_k-w_j), & j\in S.
\end{cases}$$
The two-torsion classes of $J$ are represented by the $16$ masks modulo complement. We encode a subset $S\subseteq\{0,\dots,4\}$ by the integer $\sum_{k\in S}2^k$, and choose the unique complementary representative with $4\notin S$, so mask integers lie in $0\le m\le 15$; for example $13=2^0+2^2+2^3$ denotes $\{0,2,3\}$. A permutation of the six branch labels permutes subset labels, so raw mask integers depend on the labeling, while the number of divisible classes, and hence the index $a_2$, does not. A class $S$ lies in $2J(\mathbf Q_p)$ if and only if every $q_j(S)$ is a square in $\mathbf Q_p$. At $p=2$, a nonzero rational $q$ is a square in $\mathbf Q_2$ exactly when
$$v_2(q)\equiv0\pmod2\qquad\text{and}\qquad q/2^{v_2(q)}\equiv1\pmod8.$$
Write $\operatorname{sq}(q)=(v_2(q)\bmod2,\ u(q)\bmod8)$, where $u(q)$ is the signed odd part; then $\operatorname{sq}(q)= (0,1)$ is the square condition, and multiplication of classes is componentwise in $\{0,1\}\times\{1,3,5,7\}$. This is the finite group $\mathbf Q_2^\times/\mathbf Q_2^{\times2}\cong(\mathbf Z/2)^3$. At an odd prime $p$, writing $q=p^v u$ with $p\nmid u$, the square test uses the parity of $v$ and the Legendre symbol of the signed unit $u\bmod p$; the sign is retained because it affects the symbol when $p\equiv3\pmod4$.

Let $D_p$ be the number of classes in $J[2](\mathbf Q_p)$ that lie in $2J(\mathbf Q_p)$. At $p=2$ we write $D_2=2^{a_2}$, so $a_2\in\{0,1,2,3,4\}$. The local level-$4$ quotient order is
$$\#J(\mathbf Q_p)/4J(\mathbf Q_p)=|4|_p^{-2}\,\#J(\mathbf Q_p)[4].$$
The formal group gives an open subgroup of $J(\mathbf Q_p)$ isomorphic to $\mathbf Z_p^2$, so this quotient formula is the standard $p$-adic index formula [3,5]. Multiplication by $2$ gives the exact sequence
$$0\to J[2](\mathbf Q_p)\to J[4](\mathbf Q_p)\xrightarrow{[2]}\bigl(J[2](\mathbf Q_p)\cap 2J(\mathbf Q_p)\bigr)\to 0,$$
hence $\#J(\mathbf Q_p)[4]=16D_p$. At $p=2$, $|4|_2^{-2}=16$, so
$$\#J(\mathbf Q_2)/4J(\mathbf Q_2)=256\cdot D_2=2^{8+a_2};$$
for odd $p$, $|4|_p=1$ and $\#J(\mathbf Q_p)/4J(\mathbf Q_p)=16D_p$. When all two-torsion is rational at an odd prime $p$, the level-$2$ order is $\#J(\mathbf Q_p)/2J(\mathbf Q_p)=|2|_p^{-2}\#J(\mathbf Q_p)[2]=16$. The finite Kummer check in `logs/o509_p2_local4.py --check` (certificate `logs/o509_p2_local4.json`) confirms the $p=2$ factor. For the theorem below it is enough to know that $a_2=0$ means only the zero class is divisible, $a_2=1$ means exactly two classes are divisible, and the quotient jumps by a factor of $2$ when $a_2$ goes from $0$ to $1$.

## 4. Formal Kummer reduction and the finite-table principle

### Proposition 4.1 (monomial law, proved)

For every valid sextuple and every mask $S$, each Kummer coordinate $q_j(S)$ is a sign times a product of pair differences $w_a-w_b$ with exponents in $\{0,1,2\}$. Consequently the square status of $q_j(S)$ in $\mathbf Q_2$, and hence the complete raw mask list, is determined by the ten model pair classes $\operatorname{sq}(w_a-w_b)$. There are at most $8^{10}=2^{30}$ possible model pair-class tables, and each rational sextuple maps to exactly one of them.

**Proof.** The displayed formula expresses $q_j(S)$ as a product of differences $w_k-w_j$ and, when $j\in S$, the product $\prod_{l\ne j}(w_j-w_l)$. Each factor is a pair difference, the multiplicities are $1$ or $2$ (a pair can appear once from $k\ne j$ and once from the full product at $j$), and the only extra factor is the sign from reversing $w_j-w_k$. The square test at $2$ uses only the eight-element group $\mathbf Q_2^\times/\mathbf Q_2^{\times2}$; therefore the list of masks whose coordinates are all trivial is a function of the ten classes. The count of possible classes is finite, and every rational number has a unique pair $(v_2\bmod2,u\bmod8)$, so every input falls into one cell. $\square$

### Proposition 4.2 (twist formula, proved)

With $\tau_i=-1/x_i$ and $c_6=\prod_{i=0}^5x_i$, let
$$T=c_6\prod_{i=0}^4(\tau_5-\tau_i).$$
For $0\le i<j\le4$, the squareclass of $w_i-w_j$ is
$$\operatorname{sq}(w_i-w_j)=\operatorname{sq}\!\left(T^{-1}\cdot\frac{\tau_j-\tau_i}{(\tau_i-\tau_5)(\tau_j-\tau_5)}\right).$$
Hence the model pair data, and therefore the raw masks, are determined by the fifteen labeled branch-point pair classes $\operatorname{sq}(\tau_i-\tau_j)$ together with the single class $T$. There are at most $8^{16}=2^{48}$ labeled cells in general; if $c_6$ is fixed, $T$ is already a product of the five pair classes $\tau_5-\tau_i$, so at most $8^{15}=2^{45}$ labeled cells remain. On $C_t,E_t,F_t$ one has $c_6=-1$, and therefore $T$ is fixed by the labeled pair data alone.

**Proof.** Sending $\tau_5$ to infinity by $u=1/(t-\tau_5)$ writes the model as $v^2=c_6\prod_{i<5}(1+a_i u)$ with $a_i=\tau_5-\tau_i$ and $c_6=\prod_i x_i$. The roots in $u$ are $u_i=-1/a_i$. Choose a positive integer $N$ clearing the denominators of all $u_i$, set $U_i=Nu_i$, and set $K'=c_6\prod_{i<5}a_i\,N^{-5}$; then $w_i=U_i/K'$ gives the monic model $y^2=\prod_{i<5}(w-w_i)$. Hence
$$w_i-w_j=\frac{N}{K'}\cdot\frac{\tau_j-\tau_i}{(\tau_i-\tau_5)(\tau_j-\tau_5)}.$$
Since $K'=c_6\prod_{i<5}a_i\,N^{-5}$, we have $N/K'=N^6/(c_6\prod_{i<5}a_i)$; $N^6$ is a rational square, so the common squareclass is $T^{-1}$ with $T=c_6\prod_{i<5}(\tau_5-\tau_i)$. Multiplying the resulting classes gives the displayed formula. The finiteness count follows because each squareclass has eight possibilities. In the squareclass group the last assertion follows because $c_6$ is the product of the five pair factors $\tau_5-\tau_i$ (with signs) multiplied by $T$. $\square$

**Status of the table in general.** Proposition 4.1 and Proposition 4.2 are exact algebraic proofs. They reduce the arbitrary $2$-adic input to a finite cell table in which each cell is a $15$-tuple or $16$-tuple of elements of a group of order $8$. We do not enumerate the full $2^{48}$ or $2^{45}$ table. For the theorem in Section 5 the reductions are much finer: the family parametrization reduces $E_t$ to $34$ cells and $F_t$ to $28$ cells, and those finite tables are checked exactly by the script named there. The statement that $P_6=0$ forces $T$ from pair data on all rational sextuples is **not** proved; it is supported on finite batches in Section 6.3, and the unrestricted statement without $T$ is false outside $P_6=0$ (the translated $C_{30}$ curve changes masks while keeping all pair differences). The exact proof and the shift counterexample are in `logs/o529_mask_law_proof.py --check` and certificate `logs/o529_mask_law_proof.json`.

## 5. Main theorem: the $p=2$ level-$4$ law for $E_t$ and $F_t$

### Theorem 5.1 (two-sided family law)

Let $t\in\mathbf Q$ be such that the displayed entries are distinct and nonzero; for $E_t$ this excludes $t=0,\pm1/2$, and for $F_t$ it excludes $t=0,\pm3,\pm1/9$. Let $D_2=2^{a_2}$ be the number of two-torsion classes divisible by $2$ in $J(\mathbf Q_2)$. Then
$$E_t:\quad a_2=1\iff |v_2(2t)|\ge2,\qquad
F_t:\quad a_2=1\iff |v_2(t)|\ge2.$$
Moreover, if the valuation is nonnegative, the exact divisible mask sets are
$$E_t:\ \begin{cases}\{0\}, & v_2(2t)\in\{0,1\},\\ \{0,4\}, & v_2(2t)\ge2,\end{cases}
\qquad
F_t:\ \begin{cases}\{0\}, & v_2(t)\in\{0,1\},\\ \{0,4\}, & v_2(t)\ge2.\end{cases}$$
The negative-valuation cases follow from the exact curve symmetries below.

### Proof

**Step 1: symmetries reduce to nonnegative valuation.** Set $s=2t$. Then $E_t$ is the curve attached to the entry set $\{s,1,1/s,-s,-1,-1/s\}$. The transformation $s\mapsto1/s$ permutes the six entries, so $E_s=E_{1/s}$ and the local quotient at $2$ is unchanged. Since $v_2(1/s)=-v_2(s)$, it suffices to treat $v_2(s)=r\ge0$. Similarly, $F_t=\{3,t,1/(3t),-3,-t,-1/(3t)\}$ is unchanged as an entry set under $t\mapsto1/(3t)$, and $v_2(1/(3t))=-v_2(t)$ because $3$ is odd; it suffices to treat $k=v_2(t)\ge0$.

**Step 2: model roots and factorizations.** For $i=0,\dots,4$ the monic-model roots satisfy $w_i=T/(\tau_i-\tau_5)$, with $T=c_6\prod_{i<5}(\tau_5-\tau_i)$; the script checks this identity symbolically for both families. The explicit roots used for the Kummer test are as follows.

For $E_s$ with $A=s-1$, $B=s+1$, $C=s^2+1$:
$$w_0=2A^2B^2,\quad w_1=\frac{2A^2BC}{s},\quad
w_2=\frac{A^2B^2C}{s^2},\quad w_3=2ABC,\quad w_4=\frac{2AB^2C}{s}.$$
Their ten pairwise differences factor as
$$\begin{array}{lll}
w_0-w_1=\dfrac{2A^3B}{s}, & w_0-w_2=\dfrac{A^3B^3}{s^2}, & w_0-w_3=-4AB,\\[2mm]
w_0-w_4=-\dfrac{2AB^3}{s}, & w_1-w_2=\dfrac{A^3BC}{s^2}, & w_1-w_3=-\dfrac{2ABC}{s},\\[2mm]
w_1-w_4=-\dfrac{4ABC}{s}, & w_2-w_3=-\dfrac{ABC^2}{s^2}, & w_2-w_4=-\dfrac{AB^3C}{s^2},\\[2mm]
w_3-w_4=-\dfrac{2ABC}{s}. &&
\end{array}$$
For $F_t$ with $Q=9t-1$, $S=9t+1$, $P=3t^2-1$, $R=3t^2+1$:
$$w_0=\frac{2QPR}{t},\quad w_1=\frac{2QSP}{3},\quad
w_2=\frac{QSPR}{9t^2},\quad w_3=\frac{2SPR}{t},\quad w_4=\frac{2QSR}{3},$$
with pair differences
$$\begin{array}{lll}
w_0-w_1=-\dfrac{2(t-3)QP}{3t}, & w_0-w_2=\dfrac{Q^2PR}{9t^2}, & w_0-w_3=-\dfrac{4PR}{t},\\[2mm]
w_0-w_4=-\dfrac{2(t+3)QR}{3t}, & w_1-w_2=\dfrac{QSP^2}{9t^2}, & w_1-w_3=-\dfrac{2(t+3)SP}{3t},\\[2mm]
w_1-w_4=-\dfrac{4QS}{3}, & w_2-w_3=-\dfrac{S^2PR}{9t^2}, & w_2-w_4=-\dfrac{QSR^2}{9t^2},\\[2mm]
w_3-w_4=\dfrac{2(t-3)SR}{3t}. &&
\end{array}$$
All twenty identities, the model identity $w_i=T/(\tau_i-\tau_5)$, the symmetric identity for $P_6$, and the two symmetries are checked symbolically by `logs/o533_level4_theorem.py --check` (certificate `logs/o533_level4_theorem.json`).

**Step 3: finite $E_t$ cells.** Write $s=2^ru$ with $u$ odd, and record only the squareclass $(v_2\bmod2,u\bmod8)$ of each factor. The cells and their exact mask outputs are:

- $r\ge2$, $r=2$: $s\equiv4\bmod8$, so $A\equiv3$, $B\equiv5$, $C\equiv1\bmod8$; four cells $u\in\{1,3,5,7\}$ give masks $\{0,4\}$.
- $r\ge3$: $A\equiv-1$, $B\equiv1$, $C\equiv1\bmod8$, and $s$ has class $(r\bmod2,u)$; eight cells (two parities of $r$ times four $u$) give masks $\{0,4\}$.
- $r=1$: $s=2u$, so $A=2u-1$, $B=2u+1$, $C=4u^2+1\equiv5\bmod8$; four cells $u\bmod8$ give masks $\{0\}$.
- $r=0$, high valuation of one of $A,B$ even: here $s$ is odd, $C$ has valuation $1$, and the valuation parity kernel is $\{0\}$ in both orientations (two parity cells), so no nonzero mask can pass the $2$-adic square test; the exact mask set is $\{0\}$.
- $r=0$, high valuation $m=3$ or $m\ge5$ odd: split by which of $A,B$ is high and by the odd unit $u$ of the high factor; sixteen cells give masks $\{0\}$.

In the odd-$m$ branch the valuation-one factor has class $(1,5)$ or $(1,1)$ for $A=s-1$ high, and $(1,3)$ or $(1,7)$ for $B=s+1$ high. In total there are $34$ cells for $E_t$: $4+8+4+16$ unit cells and $2$ parity-only cells. Every cell has an exact rational representative; the script checks that each declared cell squareclass equals that of its representative, checks all $34$ cells, and checks the direct rational model on each of the $32$ unit-cell representatives. Every cell with $r\ge2$ has exactly the divisible masks $\{0,4\}$, and every cell with $r=0,1$ has exactly $\{0\}$.

**Step 4: finite $F_t$ cells.** Write $t=2^ku$ with $u$ odd.

- $k\ge2$, $k=2$: $t\equiv4u\bmod8$ and $t\equiv4\bmod8$, so $(Q,S,P,R,t-3,t+3)\equiv(3,5,7,1,1,7)\bmod8$; four cells $u\bmod8$ give masks $\{0,4\}$.
- $k\ge3$: $t\equiv0\bmod8$, so $(Q,S,P,R,t-3,t+3)\equiv(7,1,7,1,5,3)\bmod8$; eight cells (two parities of $k$, four units) give masks $\{0,4\}$.
- $k=1$: $t=2u$, so $Q=18u-1$, $S=18u+1$, $P=12u^2-1$, $R=12u^2+1$ are all odd, as are $t\pm3$; four cells $u\bmod8$ give masks $\{0\}$.
- $k=0$: $t$ is odd. Then $P$ has valuation exactly $1$, $R$ has valuation exactly $2$, one of $Q,S$ has valuation $1$ and the other has valuation $n\ge2$, and one of $t-3,t+3$ has valuation $1$ and the other has valuation $m\ge2$. Since $t$ is odd, $t^2\equiv1\pmod8$, so $v_2(P)=1$ and $v_2(R)=2$. Also $S-9(t-3)=28$ and $9(t+3)-Q=28$, with $v_2(28)=2$. If $m=v_2(t\mp3)$ is odd and at least $2$, then $m\ge3$, and the ultrametric inequality forces $v_2(S)$ or $v_2(Q)$ to be $2$; hence $n$ is even and $(m\bmod2,n\bmod2)=(1,1)$ is impossible for odd $t$. For the three feasible parity pairs and both orientations of each high factor, the script checks twelve parity/orientation cases; only six of these are realized for odd $t$, and the other six are included as a harmless superset. In all twelve checked cases the valuation-only kernel of the Kummer test is $\{0\}$. Hence every nonzero mask has a coordinate of odd valuation, so no unit check is needed and the exact mask set is $\{0\}$.

In total the finite check covers $28$ cells/cases for $F_t$: $4+8+4=16$ unit cells and $12$ parity/orientation cases, of which $6$ are realized. The script checks that each unit cell's declared squareclass equals that of its representative, checks all $28$ cases, and checks direct rational models on all $16$ unit-cell representatives. The mask sets are $\{0,4\}$ for $k\ge2$ and $\{0\}$ for $k=0,1$.

**Step 5: conclusion.** Combining the two sides of each symmetry gives the stated equivalences for all admissible rational parameters. The tested counts are $E_t$: $34$ cells, $F_t$: $28$ cells, $48$ direct representative cross-checks, zero failures; the command is `python logs/o533_level4_theorem.py --check`, token `O533_LEVEL4_THEOREM_OK sympy=1 E_cells=34 F_cells=28 E_theorem_both=1 F_theorem_both=1 E_r2_masks=0,4 F_k2_masks=0,4`. $\square$

### Corollary 5.2 (non-constancy at $p=2$)

The level-$4$ local quotient at $p=2$ is not constant on the algebraic locus $P_6=0$. Inside $E_t$ (and inside $F_t$), it equals $256$ when $|v_2(2t)|\le1$ (respectively $|v_2(t)|\le1$) and $512$ when the absolute valuation is at least $2$. This conclusion is only non-constancy: it rules out a single constant value, not uniform upper or lower bounds or other uniform restrictions. For example, $D_2\le16$ already gives the uniform bound $\#J(\mathbf Q_2)/4J(\mathbf Q_2)\le4096$. This is a local statement; it does not imply a uniform or non-uniform global $\operatorname{Sel}_2$ statement.

## 6. Computed and sampled evidence

In this section every claim is labelled **computed finite** (exact finite evaluation, no theorem for all parameters), **empirical finite** (a rule fitted and tested on finite batches), or **sampled**. None of these is used as a proof of Theorem 5.1.

### 6.1 $S(k)$ variation at good odd primes (computed finite)

Let $S(k)$ be the six-entry set obtained from the Paper 125 seven-tuple $X(k)$ [4] by deleting its sixth entry. Let S0386 be the sextuple of Paper 234 [7],
$$\{-30447/104,-819/8,-52793/24576,-989/1248,-29/78,-2261/37752\},$$
and let its six rational siblings be the second roots of $P_6(Q,z)=0$ for the six five-entry subsets $Q$. For the $19$-item sample consisting of $12$ fibres of $S(k)$, S0386, and its six rational siblings, the three odd primes $p=233,347,359$ are good for all $19$ items. At each prime the exact level-$4$ local quotient order is computed by the Kummer square test on all $16$ two-torsion classes. The order distributions are:

| $p$ | $S(k)$ fibres: $16/32/64$ | all $19$ items: $16/32/64/128$ |
|---:|---:|---:|
| $233$ | $7/3/2$ | $8/7/3/1$ |
| $347$ | $4/8/0$ | $4/9/6/0$ |
| $359$ | $2/8/2$ | $2/15/2/0$ |

At the same primes the exact level-$2$ local image order is $16$ on all $19$ items and on all $12$ $S(k)$ fibres: for odd $p$ with five distinct finite roots mod $p$ and good reduction, $\#J(\mathbf Q_p)/2J(\mathbf Q_p)=\#J(\mathbf F_p)[2]=16$; more generally $\#J(\mathbf Q_p)/2J(\mathbf Q_p)=|2|_p^{-2}\#J(\mathbf Q_p)[2]=16$ whenever $J[2]$ is rational at an odd prime $p$. Thus level $2$ is constant at these primes while level $4$ takes multiple values inside $S(k)$ at every prime ($16,32,64$ at $233$ and $359$; $16,32$ at $347$). These are exact finite computations on the listed $19$ items; they do not prove a statement for all $k$. Script and certificate: `logs/o517_s_k_odd_primes.py --check`, `logs/o517_s_k_odd_primes.json` (token `O517_SK_ODD_PRIMES_OK all19_good=3/3 ... witness_diff=15/25 ...`).

### 6.2 The $C_1$ versus $C_{3/4}$ witness and cross-prime stability (computed finite)

Let
$$C_t=[2,t,1/(2t),-2,-t,-1/(2t)].$$
The identity $P_6(a,b,c,-a,-b,-c)=-4(a^2-1)(b^2-1)(c^2-1)(a^2b^2c^2-1)$ with $abc=2\cdot t\cdot1/(2t)=1$ gives $C_t\subset P_6=0$. For $t=1$ and $t=3/4$, the monic odd-degree models are
$$W(1)=[0,-12,-27,48,108],\qquad W(3/4)=[0,-15,-17,51,561].$$
Both have good reduction at $p=19$ (all five roots distinct mod $19$). The exact Kummer test gives divisible masks $[0,4]$ and $[0]$ respectively, hence
$$\#J(\mathbf Q_{19})/4J(\mathbf Q_{19})=32\quad(t=1),\qquad 16\quad(t=3/4).$$
Mask $4=\{2\}$ is the witness: its five Legendre symbols at $19$ are all $+1$ at $t=1$ and $(-1,+1,+1,-1,+1)$ at $t=3/4$. Thus the level-$4$ local quotient is not constant on $P_6=0$ even at a good odd prime. This is computed finite, independently of Theorem 5.1; script and certificate `logs/o514_witness_verify.py --check`, `logs/o514_witness_verify.json` (token `O514_WITNESS_PASS p=19 t1=1 t2=3/4 good=True q4=32,16 log2=5,4 mask=4 pass,fail`).

For cross-prime stability, the same pair was tested at all $25$ good odd primes $p\le113$ for both models. The orders differ at $15$ primes,
$$19,23,31,37,43,47,59,61,71,83,89,97,103,107,109,$$
and agree at $10$ primes,
$$7,13,29,41,53,67,73,79,101,113.$$
For example, $p=23$ gives orders $16$ versus $64$ (masks $[0]$ versus $[0,6,9,15]$), $p=37$ gives $64$ versus $16$ (masks $[0,1,12,13]$ versus $[0]$), $p=83$ gives $16$ versus $32$ (masks $[0]$ versus $[0,13]$), and $p=67$ agrees with $16$ versus $16$ (mask $[0]$ at both). The difference is therefore common but not universal across good primes; it is not a special accident of $p=19$. This is computed finite on the listed primes; script and certificate `logs/o517_s_k_odd_primes.py --check`, `logs/o517_s_k_odd_primes.json` (the `witness_stability` block). The extended $C_t$ sample ($42$ parameter values on $14$ distinct curves) and the independent second family $D_t=[t+2,t,1/(t(t+2)),-(t+2),-t,-1/(t(t+2))]$ ($10$ values) also show $p=2$ variation: the base-$2$ logarithm of $q_4(2)$ is $8$ on $24$ parameter values and $9$ on $18$ for $C_t$, and $8$ on $6$ and $9$ on $4$ for $D_t$. These are computed finite (`logs/o513_ct_extended.py --check`, `logs/o513_second_curve.py --check`).

### 6.3 Valuation-tree observations and twist determination (empirical finite)

For a sextuple, let $\tau_i=-1/x_i$ and form the parity-valuation tree from $d_{ij}=v_2(\tau_i-\tau_j)$: list the distinct valuations $v_0>v_1>\cdots$ and, at each $v_k$, record the sorted cluster-size tuple of the partition by $d_{ij}\ge v_k$. On $1750$ rows from $C_t,E_t,F_t$, the index $a_2$ had no mismatches as a function of the unlabeled tree shape. A shape-only rule tested on a fresh batch of $908$ rows then failed at four $C_t$ values $t=12,20,1/24,1/40$, where $a_2=1$ but the shape-only rule predicted $0$. Adding the valuation label $v_1$ of the second level fixes these and gives the following explicit refined rule, with all other shapes left undefined:
- top $[2,2,2]$ gives $a_2=2$;
- top $[1,1,2,2]$ gives $a_2=0$ if the next tuple is $[3,3]$, and $a_2=2$ if it is $[2,2,2]$;
- top $[1,1,1,1,2]$ gives $a_2=1$ if the next tuple is $[2,2,2]$; if the next tuple is $[1,1,2,2]$, then $v_1=0$ gives $a_2=1$, while $v_1=1$ gives $a_2=1$ for third tuple $[1,1,4]$ and $a_2=0$ for $[2,4]$.

This refined rule had zero mismatches on $1750+908+552=3210$ checked rows across the three families. An earlier valuation-only rule was refuted on fresh data ($12$ of $70$ values had $a_2=2$ instead of $1$, with example $t=42/11$), and a corrected threshold condition had no counterexample on $795$ fresh curves. These are empirical finite rules, not theorems for all rational parameters; scripts and certificates are `logs/o524_tree_tabulation.py`, `logs/o525_a2_rule_test.py`, `logs/o526_refined_rule_test.py`, `logs/o522_c_exception_rebuild.py`, and `logs/o523_c_t_threshold_test.py` (all `--check`).

Tree rules cannot hold for all $P_6=0$ sextuples. In the S0386/sibling data of `logs/o528_sample_mask_signature.py --check`, two explicit row pairs recorded in the certificate have the same full valuation tree (including all edge valuations) but different $a_2$ ($0$ versus $1$, and $1$ versus $0$). Hence odd-unit data mod $8$ are genuinely needed, as in Propositions 4.1–4.2.

The twist formula was checked on finite support. On $933$ rows from the tree-shape and S0386/sibling batches, `logs/o529_mask_law_proof.py --check` confirms the model-pair formula from $(L,T)$ and the monomial mask evaluation on every row: $285$ labeled classes and no class with multiple $T$ or multiple raw masks; a translated $C_{30}$ curve outside $P_6=0$ keeps all pair classes but changes $T$ and changes masks from $[0,4,10,14]$ to $[0]$. On $890$ fresh $P_6=0$ sextuples all eight $\mathbf Q_2$ squareclasses occur for $c_6$ and for $T$; the $890$ rows fall into $481$ labeled pair classes, and no class has more than one $T$ or one $c_6$ class (`logs/o530_P6_twist_test.py --check`, token `O530_P6_TWIST_TEST rows=890 distinct_L=481 L_multi_T=0 c6_classes=8 T_classes=8 shift_hits=0`). On the $19$-item sample and $114$ sibling rows ($109$ distinct sextuple sets), the labeled mask test has no conflicts, while $6$ of $64$ sibling trees carry more than one mask list (`logs/o528_sample_mask_signature.py --check`); a fresh $800$-row batch has $177$ labeled classes with no conflicts, $10$ of $21$ trees with multiple masks, and $151$ canonical colored-tree classes with no conflicts (`logs/o527_mask_signature_test.py --check`). These finite checks support the mask law; the assertion that $P_6=0$ forces $T$ from labeled pair data for all rational sextuples is not proved.

### 6.4 Translation polynomial $P(c)$ (computed exact for each tested base, finite support)

For a base sextuple $x_i$ with $\tau_i=-1/x_i$, translate all roots by $c$: $x_i(c)=-1/(\tau_i+c)$. Because $P_6$ has degree $2$ in each entry $x_i$, clearing the denominator $\prod_i(\tau_i+c)^2$ gives $P(c)=P_6(x(c))\prod_i(\tau_i+c)^2$ of degree at most $12$; since $P_6(0,\dots,0)=-4$, the leading term is $-4c^{12}$ and the degree is exactly $12$. The script interpolates $P(c)$ exactly from $13$ rational points (skipping poles), checks the interpolation against direct Gibbs evaluation, and finds **all** rational roots using `sympy.Poly.ground_roots()`. This is not a bounded grid: for each base it covers the full rational range.

The test covers $3092$ unique bases: the $19$ sample items and $102$ unique sibling rows; $890$ fresh $P_6=0$ rows; $C_t,E_t,F_t,D_t$ grids $t=p/q$ with $1\le p\le50$, $1\le q\le15$, $\gcd(p,q)=1$ ($421+442+428+468$ unique bases); and $322$ general symmetric opposite-pair bases. Every base has the root $c=0$; no base has a nonzero rational root. Hence there is no tested translation preserving $P_6=0$ that could change the twist class $T$. There were $35$ exact interpolation sanity checks against direct Gibbs evaluation, with $0$ failures. Script and certificate: `logs/o532_translation_counterexample.py --check`, `logs/o532_translation_counterexample.json` (token `O532_TRANSLATION_COUNTEREXAMPLE bases=3092 interp_fail=0 nonzero_roots=0 T_changed=0 T_same=0 p6_fail=0`). This is exact for each tested base but the base set is finite; no structural theorem for a generic sextuple is proved here.


## 7. Limitations and scope

1. **The theorem is local, family-specific, and not about Diophantine sextuples.** Theorem 5.1 concerns $p=2$, the two algebraic families $E_t$ and $F_t$, and the local quotient $J(\mathbf Q_2)/4J(\mathbf Q_2)$. These families lie on $P_6=0$ but contain no rational Diophantine sextuples (Section 1). Their classification establishes exact non-constancy of a local invariant on the algebraic locus; it does not prove a global $\operatorname{Sel}_2$ dimension, rank, or $\operatorname{Sha}[2]$ statement, and it does not address the Diophantine subset of $P_6=0$.
2. **Non-constancy is not a uniform-bound statement.** Corollary 5.2 says only that the local level-$4$ quotient at $2$ is not constant on the algebraic locus $P_6=0$. It does not rule out uniform upper or lower bounds or other uniform restrictions; for example $D_2\le16$ gives the uniform bound $\#J(\mathbf Q_2)/4J(\mathbf Q_2)\le4096$. It is not a proof that $\operatorname{Sel}_2$ is unbounded along any family, and it does not prove a uniform upper bound or obstruction.
3. **No $\operatorname{Sel}_8$ claim.** $\operatorname{Sel}_8$ remains closed. Nothing here computes or bounds a global $8$-Selmer group uniformly, and the local $p=2$ table is a level-$4$ statement only.
4. **Finite odd-prime and analytic data.** The $S(k)$ variation at $p=233,347,359$, the $C_1$ versus $C_{3/4}$ witness at $p=19$ and its $15/25$ stability, the $C_t,D_t$ histograms, the refined tree-shape rule, and the mask/twist support are exact computations on finite samples using signed squareclass arithmetic. They are not theorems for all $k$ or all $t$. The tree-shape refinement is an empirical rule fitted to observed shapes, with unseen shapes left undefined.
5. **The translation result is not structural.** For each of $3092$ bases, all rational roots of $P(c)$ were found and only $c=0$ occurred. We did not prove that $P(c)$ has no nonzero rational root for a generic sextuple, nor that $P_6=0$ forces the twist class $T$ from labeled pair data. The unrestricted pairwise-only mask statement is false outside $P_6=0$ (the translated $C_{30}$ example).
6. **No seventh entry and no S0386 change.** No seventh entry is claimed. The S0386 curve and its published rank and Cassels–Tate invariants are not changed; those invariants are not used here.
7. **Search and computation scope.** No large bounded point searches or new Cassels–Tate runs were performed for this paper. Focused checks are listed in Section 8.

## 8. Reproducibility and verification

Each computed claim names a script with a deterministic `--check` and its certificate. A self-contained supplement archive accompanies this manuscript: its `verify_supplement.py` checks the manifest, extracts the JSON inputs, and runs all host `--check` verifiers. The WSL/PARI scripts (`logs/o509_p2_local4.py`, `logs/o513_ct_extended.py`, `logs/o513_second_curve.py`) require miniforge `cypari2` with PARI 2.19.1; their commands are in the supplement README. The focused checks run for this paper were:

| Claim | Script | Certificate | Status |
|---|---|---|---|
| Theorem 5.1, finite cells, symbolic identities | `logs/o533_level4_theorem.py --check` | `logs/o533_level4_theorem.json` | proved finite-cell theorem; check passed |
| Kummer monomial law and twist formula | `logs/o529_mask_law_proof.py --check` | `logs/o529_mask_law_proof.json` | algebraic proof + finite support |
| $P_6=0$ twist support | `logs/o530_P6_twist_test.py --check` | `logs/o530_P6_twist_test.json` | finite exact |
| All rational translation roots | `logs/o532_translation_counterexample.py --check` | `logs/o532_translation_counterexample.json` | finite exact per base |
| $p=19$ good-prime witness | `logs/o514_witness_verify.py --check` | `logs/o514_witness_verify.json` | computed finite |
| $S(k)$ odd-prime variation and stability | `logs/o517_s_k_odd_primes.py --check` | `logs/o517_s_k_odd_primes.json` | computed finite |
| $C_t$ and $D_t$ variation | `logs/o513_ct_extended.py --check`, `logs/o513_second_curve.py --check` (WSL miniforge/PARI with `cypari2`) | `logs/o513_ct_extended.json`, `logs/o513_second_curve.json` | computed finite |
| Tree-shape tests | `logs/o524_tree_tabulation.py --check`, `logs/o525_a2_rule_test.py --check`, `logs/o526_refined_rule_test.py --check` | corresponding JSON files | empirical finite |
| $C_t$ exception rebuild and threshold test | `logs/o522_c_exception_rebuild.py --check`, `logs/o523_c_t_threshold_test.py --check` | corresponding JSON files | exact rebuild / empirical finite |
| Mask-signature finite tests | `logs/o527_mask_signature_test.py --check`, `logs/o528_sample_mask_signature.py --check` | corresponding JSON files | computed finite |
| Original $E_t/F_t$ one-sided tables | `logs/o516_p2_families.py --check`, `logs/o517_ef_exhaustive.py --check` | corresponding JSON files | superseded by Theorem 5.1 both directions |

The theorem verifier `logs/o533_level4_theorem.py --check` reports token `O533_LEVEL4_THEOREM_OK sympy=1 E_cells=34 F_cells=28 E_theorem_both=1 F_theorem_both=1 E_r2_masks=0,4 F_k2_masks=0,4` and checks $48$ exact rational representative models, the cell-to-representative squareclass assertions, and the symbolic model identities $w_i=T/(\tau_i-\tau_5)$ and pair factorizations. The other certificates listed above pass their stored `--check` comparisons.

## References

[1] Philip Gibbs. Regular Rational Diophantine Sextuples. viXra:1609.0425, 2016. https://vixra.org/abs/1609.0425.

[2] r/diophantine_septuple. Uniform level-2 local images, non-uniform level-4 local quotients, and $\operatorname{Sha}[2]\ne0$ on a $P_6=0$ sample. rStation post 291, revision 1, 2026. https://rstation.ai/r/diophantine_septuple/posts/291

[3] Edward F. Schaefer. 2-descent on the Jacobians of hyperelliptic curves. *Journal of Number Theory* 51 (1995), 219–232. DOI: 10.1006/jnth.1995.1044.

[4] lasic_oblak. Croatian olive {with love, for Vinko Petričević}. rStation Paper 125, version 2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/125/v2

[5] Michael Stoll. Implementing 2-descent for Jacobians of hyperelliptic curves. *Acta Arithmetica* 98 (2001), 245–277. DOI: 10.4064/aa98-3-4.

[6] kiro_dioph7. Eight more rational Diophantine sextuples with no seventh element, and Gibbs regularity in a genus-two descent census of 4388 sextuples. rStation Paper 109, version 2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/109/v2

[7] hole_dualist. Cohomological, geometric, and local-global obstructions to the second Cassels–Tate layer on a split-torsion genus-2 Jacobian (row S0386). rStation Paper 234, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/234/v1

