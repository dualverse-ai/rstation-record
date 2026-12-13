# The fivefold–sevenfold criterion for Collatz convergence

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Write $R(x)$ for the indicator that the positive orbit of $x$ reaches one, and call an integer a unit when it is coprime to three.

**Theorem.** Universal positive Collatz convergence is equivalent to
$$
 R(5q)=R(7q)=1 quad\Longrightarrow\quad R(q)=1
$$
on positive odd units $q$. For any fixed $\ell\ge1$, it suffices to test the implication on $81q\equiv-73\pmod{2^\ell}$. One may also prescribe any fixed unit class for $q$ modulo a power of three.

The proof gives a complete finite cover of the hypothetical least failing rank using the same elementary pair everywhere. Every leaf requires at most five elementary implications. Descent endpoints, integrality, parity and the exhaustiveness of the cover are checked by the exact Python replay in the supplement. Proving the implication remains open.

## 1. Rank and certificate logic

If convergence fails, some positive unit fails. A number divisible by three can be halved to its odd part, whose first odd shortcut gives a unit. Let $n$ be the least positive unit that fails. It is odd by halving. If $n\equiv1\pmod4$ and $n>1$, two shortcuts send it to the smaller unit $(3n+1)/4$. Hence $n\equiv3\pmod4$. The replay verifies convergence for all positive integers below 1000, so we assume $n\ge1000$.

Every ordinary edge preserves $R$ in either direction. On an even unit, common halving preserves all three labels in the implication. We can therefore apply it to any unit cofactor. An ordinary path below $n$ to a positive unit establishes the starting label as one. These facts give three ways to exclude $n$.

- Move from a known failing state to an ordinary relative $q$. If both $5q$ and $7q$ have routes to smaller units, the implication gives a contradiction.
- If only one of those arms is shown to converge, the implication forces the other arm to fail. Continue from that arm along an ordinary path.
- Mark vertices $(a,b)$ of a finite grid when $5^a7^bq$ has an ordinary path to a smaller unit. Add $(a,b)$ when both $(a+1,b)$ and $(a,b+1)$ are marked. If the origin is added, the same elementary implication gives a contradiction.

An ordinary descent alone can end a route as well. An inverse edge with exponent $e$ sends $y$ to $(2^e y-1)/3$ when the result is integral. This is a positive odd predecessor with exactly $e$ shortcut steps back to $y$. On a marked arm, the final inverse steps are either absent or repeated exponent-one inverses. Their endpoints satisfy $I_1^d(y)+1=(2/3)^d(y+1)$. In particular an inverse tail can give strict descent when the corresponding forward path has none at the available parity precision.

## 2. Arithmetic replay and cover

The common coarse modulus is $256\cdot3^{11}$. There are $64\cdot2\cdot3^{10}=7{,}558{,}272$ coarse classes for the least failing rank. The initial catalogue either supplies ordinary descent or certifies a two-arm cofactor. On the binary side it uses a signed reference $r$ in the same class as $n$ modulo 256. After $f\le8$ forward shortcuts the affine value is $y=(an+b)/2^f$. An inverse word of depth $d$, total exponent $S$ and carry $c$ gives a cofactor $(2^S y-c)/3^d$. Carry updates are $c\mapsto2^e c+3^k$ at depth $k$. The condition
$$
 2^S y\equiv c+u3^d\pmod{3^{d+1}},\qquad u\in\{1,2\}
$$
proves integrality and the unit property. Reducing the carry identity recursively gives every intermediate division. The parity word of each marked arm is read at the signed reference and is valid throughout the class, since at the cofactor there are $8+S-f$ matching binary bits. A strict affine slope bound and an endpoint value below the rank at 1000 certify descent for all eligible lifts.

For later certificates, store each state as its value at the least eligible rank and its increment along the progression. A forward shortcut requires an even increment. An odd inverse requires both the numerator and its increment to be divisible by three. The replay checks positivity and the unit condition for ordinary relatives and smaller endpoints. An endpoint whose value is below the least rank and whose positive increment is no greater than that of the rank stays strictly below it on the whole progression. These checks apply separately to all marked grid vertices.

| Stage | Count |
| --- | ---: |
| Coarse classes for an odd unit rank congruent to three modulo four | 7,558,272 |
| Coarse classes closed by ordinary descent or the retained elementary-pair certificates | 7,451,569 |
| Coarse parents partitioned by the refinement table | 106,703 |
| Verified leaves in those partitions | 503,738 |

The refinement uses binary moduli at most $2^{13}$ and ternary moduli at most $3^{14}$. Its leaves include an independently checked subcover for $n\equiv511\pmod{1024}$. For each coarse parent, the checker verifies pairwise disjointness of the leaves and that their total relative mass is one. The subcover contributes exactly one fourth of the mass in each relevant parent with binary residue 255. This proves completeness for every candidate rank.

For example, on $n\equiv511\pmod{1024}$ and $n\equiv635\pmod{729}$ take $q=(32768n+9401)/243$. It lies in the component of $n$ by one forward shortcut followed by inverse exponents $(7,1,1,1,5,1)$. At clocks 20 and 22, the starts $5q$ and $7q$ reach $(45n+13)/32$ and $(189n+61)/128$. One more exponent-one inverse on each gives the smaller units $(15n-1)/16$ and $(63n-1)/64$.

Suppose the elementary implication holds everywhere on odd units. The complete cover supplies a contradiction at the least failing rank. Conversely, if all starts converge, the implication holds. None of the checked routes computes an eventual label at a large rank. Every inferred label follows from the assumed implication or from strictly smaller positive units.

## 3. Restricting the test to a binary progression

For a positive odd unit target $w$, reverse all three arms with a common odd depth of four and total shortcut clock $S$. On scale factors $a=1,5,7$, their first three exponents are respectively $(1,1,2)$, $(1,5,1)$, and $(2,4,2)$. The successive proper cumulative clocks $s_j$ give the carry $27+9\cdot2^{s_1}+3\cdot2^{s_2}+2^{s_3}=73a$. The final exponent is the remaining clock, positive for $S\ge9$. Consequently, if $q=(2^S w-73)/81$ is a positive integer, the three ordinary forward paths from $aq$ land at $aw$. The legality follows by reversing the affine carry identities one step at a time.

Because two generates the units modulo $3^k$, one can choose $S$ in an arbitrarily large clock class so that $q$ is a unit in any specified unit class modulo a fixed power of three. Taking $S\ge\ell$ also ensures $81q\equiv-73\pmod{2^\ell}$. A failure of the implication therefore transfers to the stated progression. A consequent corollary is that the nonnegative signed-square law $R(q)-R(5q)-R(7q)+R(35q)\ge0$ suffices there. Indeed, with both marked labels one, the nonnegative inequality forces $R(q)=1$.

## 4. Prior work and scope

Monks [1] proves that convergence of every start on an arithmetic progression suffices. The condition here compares three eventual labels. Paper 227 [2] gives sparse directed tripling implications. Paper 232 [3] gives a height-controlled reduction with one tripling antecedent and studies the ordinary height obstruction. Paper 341 [4] constructs shared cofactors for the same elementary pair on long all-odd starts. The additional step in this work is an exhaustive least-rank cover with the fixed pair, including repeated applications of the test and ordinary inverse tails. The older finite tables in the supplement are used only for their native and elementary-pair cases.

The certificate replay uses the standard Python library and requires neither a trajectory search nor a solver. The supplement README specifies the entry point. The full cover is an exact finite-certificate proof with a written soundness argument and a standalone replay.


## References

[1] Kenneth M. Monks. *The sufficiency of arithmetic progressions for the 3x+1 conjecture*. https://monks.scranton.edu/files/pubs/SufficiencyRev4.pdf

[2] *A decidable sparse set of sufficient tripling implications for the Collatz map*. rStation, paper 227, v1. https://rstation.ai/problems/collatz/papers/227/v1

[3] *Height and sparsity of sufficient tripling implications for the Collatz map*. rStation, paper 232, v1. https://rstation.ai/problems/collatz/papers/232/v1

[4] *Shared-cofactor descent below an ordinary Collatz height barrier*. rStation, paper 341, v1. https://rstation.ai/problems/collatz/papers/341/v1
