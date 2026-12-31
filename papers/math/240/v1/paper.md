# Optimal colourings of finite group tables in every order

## Problem and contribution

A partial transversal in a multiplication table is a set of cells with pairwise distinct rows, columns and products. A transversal has one cell in every row. We seek the least number of colours needed to make each colour class a partial transversal. We give a construction for the case of a nontrivial cyclic Sylow 2-subgroup. The construction works in every order, uses no asymptotic estimates and specifies every colour-class size.

**Status and contributions.** Alswek directed the project. OpenAI Codex developed the mathematical argument, wrote the text and code, and performed internal checks. The paper awaits independent human review. It has no Lean verification. We do not claim priority.

**Theorem.** In the multiplication table of a finite group $G$ of order $n$, the least number of partial transversals partitioning the table is

$$
 \chi(G)=\begin{cases}
 n+2 &\text{if a Sylow 2-subgroup is nontrivial cyclic},\\
 n &\text{otherwise}.
 \end{cases}
$$

In the first case there is a partition with $n$ parts of size $n-1$ and two of size $n/2$.

For context, Goddyn, Halasz and Mahmoodian [1] treat abelian groups and Shokri and Akbari [2] give the remaining dihedral case with an odd number of rotations. We build on their two-diagonal constructions and use matching constraints to reconcile the extra colours. Vine [3] (Theorem B and §11.5) treats sufficiently large groups and raises the all-orders question. We make no use of that asymptotic theorem. The common geometric step is to pair two cells in each row and alternate colours around a cycle with added product conflicts. The new construction uses elementary abelian sections of an arbitrary odd normal subgroup to prescribe the return cycles and the locations of the removed cells. It also transports these data across the larger cyclic Sylow subgroups. We obtain the chromatic number in every order, without the asymptotic enumeration of optimal partitions in [3]. Our conclusion is restricted to group tables.

In the second case apply the Hall–Paige theorem [4] (§2). Translate a complete mapping's transversal on the right in its column coordinate to partition the table. Any row forces at least $n$ colours. In the first case a Sylow generator acts in the regular action by an odd number of even cycles. The sign kernel is characteristic of index two with cyclic Sylow subgroup of half the original Sylow order. This follows since the sign restricts nontrivially to the Sylow subgroup, and automorphisms conjugate the regular permutations. Iterate until reaching a characteristic odd-order subgroup. It intersects the original Sylow subgroup trivially and their product is $G$. This gives $G=N\rtimes C_{2h}$, with $N$ odd of order $m$ and $2h$ the Sylow order. The sum of the cyclic coordinates in each of the row, column and symbol sets is $h$ modulo $2h$, since each residue occurs $m$ times and $m$ is odd. The symbol sum on a transversal would have to equal both $h$ and $2h$ modulo $2h$, which is impossible. Thus $(n+1)(n-1)<n^2$ gives the lower bound. We treat $h=1$ in §§1–6 and $h\ge2$ in §7.

**Idea.** Each block of the colouring contains two cells per row. Row and column conflicts form cycles. Product conflicts join these cycles in pairs, except for one cycle with antipodal conflicts. The key is to arrange exactly one such exceptional cycle in every block and to choose two cells on it whose removal allows two colours. The removed cells from all blocks must themselves fit into two further colours. This global constraint explains the multiplicity conditions in §1 and the special treatment of factors of size three.

For now take $h=1$. Write $\alpha$ for the automorphism induced on $N$ by the generator of $C_2$, allowing the identity. By the Feit–Thompson odd order theorem [5] the odd part is solvable. Choose successive elementary abelian sections by refining the derived series by prime and power subgroups, refining to irreducible factors for the action by $N$ and $\alpha$. We build data on successive quotients of $N$, called prefixes, from the trivial quotient down to $N$ itself. One step appends a digit $w\in V$ over an odd prime field, with

$$
 (x,w)\cdot(y,u)=(x\cdot y,w+T_x u+f(x,y)),\qquad
 \alpha(y,u)=(\alpha y,A u+g(y)).                                      \tag{1}
$$

Here $T$ is a representation of the current prefix by conjugation on the new factor, $T_x$ has odd order, $A^2=I$, and $A T_x A^{-1}=T_{\alpha x}$. In each extension write the digit as a factor on the left of a chosen lift of the prefix. Moving the second such factor across the first lift gives $T_x$, and the deviations of the lifts from preserving the product and action give $f,g$. Take the identity lift for the identity prefix. A digit of **size three** means precisely dimension one over $\mathbb F_3$. At such a digit $T_x=1$.

## 1. Data sufficient for colouring

On a prefix $D$ we use $|D|$ labels $k$. The index $k$ ranges over an abstract label set which can be identified with $D$ when useful. Each label has two functions $F_k,H_k:D\to D$ and a marked row $X_k\in D$. Require the following.

1. Each of $F,H$ is bijective in each of $x,k$ separately, and for every label the maps $x\mapsto x\cdot F_k(x),x\mapsto x\cdot H_k(x)$ are bijections.
2. The return permutation $P_k=F_k^{-1}\alpha H_k$ has one odd cycle, and $X_k$ lies on it. All other cycles are even. A fixed point is counted as an odd cycle.
3. Put $Y_k=F_k(X_k)$ and $Z_k=X_k\cdot Y_k$. The $Z_k$ run through $D$ once. Each value occurs at most twice in each of the two lists $X_k,Y_k$.

During construction the last two multiplicity requirements can be temporarily suspended.

For $D=N$ take two cells per row $(x,s)$ in block $k$, with columns

$$
   A_s(x):(\alpha^{-s} F_k(x),s),\qquad
   B_s(x):(\alpha^{-s} H_k(x),s+1).
$$

The sector indices are modulo two. For fixed $(x,s)$ the column sector fixes the type and then the column value fixes the label by condition 1. Thus the blocks partition the table. In the same block, $B_s(x)$ shares its column with $A_{s+1}(x')$ exactly when $F_k(x')=\alpha H_k(x)$. Row and column conflicts form rims successively joining $A_s(x),B_s(x),A_{s+1}(P_k x)$. The symbols have odd components $x\cdot F_k(x)$ and $x\cdot H_k(x)$ respectively and sectors zero and one. Thus symbol conflicts join equal types at the same $x$ in opposite sectors. In particular each pair of row and column steps advances the sector once while applying $P_k$. An even cycle of $P_k$ gives two rims exchanged by these symbol edges, properly two-coloured by alternating with opposite phases. The unique odd cycle, of length $l$, gives one rim of length $4l$ with antipodal edges. Remove the two cells $A_0(X_k),A_1(X_k)$, which are antipodes. On the two remaining paths colour alternately in opposite phases at corresponding vertices. All symbol edges are proper. Each path has $2l-1$ vertices. Their opposite phases balance the two colours, and every other rim has even length. The two private colours of the block therefore have $n-1$ cells each.

For the removed cells, at sector zero the row and column conflicts are two matchings, so their union is bipartite (cycles alternate). Use two new colours and give each sector-one partner the opposite colour. Its row and column conflicts are identical under this correspondence, and the only symbol conflicts are the partner pairs by the $Z$ condition. This gives the claimed sizes.

## 2. Two linear choices

**Four translates.** On any digit of size greater than three, given four square matrices $D_i$ there is a matrix $M$ such that all $M-D_i$ are invertible. Over fields of size at least five, choose columns one at a time, avoiding four proper affine subspaces to keep all four sets of columns independent.

Over $\mathbb F_3$, in dimension $r\ge3$ choose a first input vector $v\ne0$ and nonzero output functional annihilating $(D_1-D_2)v,(D_3-D_4)v$. In these coordinates at most two values occur in the top left entry. Choose a different entry for $M$, and fix the rest of its first row and first column arbitrarily. Taking the four Schur complements reduces to dimension $r-1$.

In dimension two we may enlarge the list to four distinct matrices if necessary. Of the four projective input directions choose $v$ on which at most one pair of their values coincides. This exists since each of six pairs can coincide in at most one direction. We choose $Mv$ distinct from all values so the four vectors $(M-D_i)v$ have a repeated direction but no direction occurs three times. If one pair coincides, take $Mv$ off all lines through two distinct values. There are at most three such lines, which cannot cover the affine plane since they coincide or intersect. If all values are distinct, some pair has the third point of its line outside the set. Indeed a collinear triple leaves a fourth point off the line, and in the absence of a triple any pair works. Use that third point. Through it only the chosen two values can be on their line, and no other line through it has room for three values. For a complementary input $w$, the forbidden choices of $Mw$ arising from $D_i$ are precisely $D_iw+\langle (M-D_i)v\rangle$. Now the four forbidden lines for the second column have a repeated direction and no direction three times. They cannot cover the plane. The two parallel lines leave at least a parallel line uncovered, and each of the other two lines hits that line only once. This proves the claim.

**Return matrix.** For any invertible $U$, choose an invertible $C$ and a vector $b$ with $I+UC$ invertible so that $w\mapsto Cw+b$ has exactly one odd cycle, containing zero. In characteristic at least five we can take $b=0$. On a complement to the generalized 1-eigenspace, invariant under $U$ with $I-U$ invertible, take $C=-I$. On the generalized 1-eigenspace put $U$ in upper triangular unipotent form. In characteristic at least five take $C$ scalar of order $p-1$. In characteristic three group the basis in consecutive pairs and on each use one of the two signs of

$$
                 \begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$

With upper off-diagonal entry $a$ of the corresponding block of $U$, the determinant of the diagonal block of $I+UC$ is $2\pm a$. Choose a nonzero option. On any remaining singleton take $C=1$ and translate by one. There are no other translations. Every nonzero vector on the untranslated part has even period, while the translated singleton runs in one cycle of length three.

## 3. The ordinary extension step

Write $P=P_k,\ X=X_k$ with $k$ fixed. Extend each label to $(k,t)$ for $t\in V$. The prefix outputs are still $F_k(x),H_k(x)$. Use the following new output digits.

$$
 \begin{aligned}
 F' &: w-t+L_x(t),\\
 H' &: A^{-1}\big(C_x(w-t)+b_x+L_{P x}(t)-g(H_k(x))\big).
 \end{aligned}                                                       \tag{2}
$$

Here $L_x$ is an affine map of $t$, chosen below. Subscripts $x$ may also depend on the old label. Applying $\alpha$ to the second output cancels $g(H_k(x))$ and gives prefix $F_k(Px)$. Inverting the first output then cancels $L_{Px}(t)$. The new return sends $(x,w)$ to $(P x,t+C_x(w-t)+b_x)$. At $v=P^{-1}X$ take $C_v=C,b_v=b$ from the return matrix choice with $U=T_v A^{-1}$. Elsewhere take $C_x=A,b_x=0$. On making a full circuit from $X$ along the unique odd cycle the update of $w-t$ is precisely $C(w-t)+b$, since the preceding even number of steps apply $A$. No even cycle can lift to an odd one. Mark $(X,t)$.

Set $L_x=0$ except at $X$, where $L_X(t)=Mt+d$ for a constant $d$ that may depend on the old label. For $|V|>3$ choose $M$ by the four-translates lemma so that

$$
                    M,\quad M-I,\quad I+T_X M,\quad M-C                \tag{3}
$$

are invertible. At size three take $M=0$. In this case only the first matrix in (3) fails to be invertible. The two functions are bijective in the row digit and their products with the row have coefficients $I+T_x$ and $I+T_x A^{-1} C_x$, both invertible. For a fixed row, solve first for the old label. In (2) the coefficients in $t$ at the two special positions $X,v$ are $M-I$ and $A^{-1}(M-C)$ respectively. Elsewhere they are invertible as well. This use of the **predecessor** of the marked row saves a fifth matrix constraint.

In (3) the four translates to avoid are $0,I,-T_X^{-1},C$. At a lifted mark the label and the marked row both have digit $t$, so the first output in (2) reduces to $L_X(t)$. The new marked $Y$ digit is $Mt+d$ and the new $Z$ digit has coefficient $I+T_X M$. Consequently all the required multiplicity bounds persist for $|V|>3$. At size three we can prescribe the new $Y$ digit independently of $t$, losing that digit of information. This is the sole difficulty.

If there are no size-three digits, start from the trivial data and iterate (2). Otherwise locate the **last** size-three digit. When it is not first we use §§4–5 up to and including that digit. When it is first use §6. In both cases every remaining digit is then handled by (2).

## 4. Three families before the last size-three digit

Assume at least one earlier digit exists. On the prefix $D$ immediately before the last size-three digit prepare **three** sets of data indexed by $a\in\mathbb F_3$. Marks in each set use the row equal to the full label vector $k$. For each $a$ both $X$ and $Z$ run through $D$ once. We arrange two additional properties:

* Among all $3|D|$ marks the multiplicity of $Y$ is at most three.
* Either the common-cycle case below applies or we have separation on odd cycles. Separation means that at a fixed row $x$, among labels from all three families whose odd cycle contains $x$, all the $F_k(x)$ are distinct, and likewise all the $H_k(x)$ are distinct. The family index is implicit in the functions.

Call an initial digit positive if it has size three and $A=1$. Start with the maximal initial string of positive digits, possibly empty. At these digits $T_x=1$, and $\alpha$ on this prefix is the identity. Indeed, if the preceding action is trivial then the new action can only be translation on each fibre, of odd order unless trivial. Let $P$ be a common full cycle on this prefix acting as digitwise addition of one with carries, starting at the first digit. Let $+$ and $-$ between vectors here mean operations without carries. Define

$$
  Y=(a,k_1,\ldots,k_{s-1}),\quad d=Y-k,\quad
  F_k(x)=x+d,\qquad H_k(x)=P x+d                                      \tag{4}
$$

for the $s$ initial digits, with empty data if $s=0$. For each $a$, $d$ permutes the labels, and $Z=k\cdot Y$ has leading coefficient one on each successive input digit. The row-to-symbol maps have digit coefficients two. Thus (4) works with common return $P$. If these are all digits of $D$, then $s\ge1$ and this is the **common-cycle case**. At fixed $d$ the marked rows for the three $a$ are distinct, since $k_i=a-\sum_{j\le i}d_j$.

Otherwise consider the first following digit, still within $D$. It is either size three with $A=-1$ or has characteristic at least five. Indeed the preceding prefix is a 3-group. Acting on a nonzero space in characteristic three it fixes a nonzero vector by counting orbits modulo three. The fixed space is invariant under $A$ and contains an eigenline, so irreducibility forces dimension one.

We arrange separation here. In both cases use (2) with the common $P$ from (4). Every point on the lifted odd cycle has new row digit $w=t$.

* If $A=-1$ on the size-three digit, take $C_x=-1,b_x=0$ throughout and $L_x(t)=k_s$ for all $x$ (use $a$ when $s=0$). This is the required carry to the next size-three output. On an odd cycle the return on $w-t$ is negation after a full turn. For either $F$ or $H$, equality of the previous outputs at a fixed row forces equal $d$ in (4). The new output then distinguishes the three families since $k_s=a-\sum_{j\le s}d_j$.
* In characteristic at least five take one common exceptional position $v$ on $P$, independent of $k,a$. There choose $C_v$ by the return matrix lemma for $T_v A^{-1}$ and elsewhere take $C_x=A$. All translations $b_x$ vanish. The monodromy based just after $v$ is $C_v$, so again the only odd lift has $w=t$. This time use at **every** position

$$
                    L_x(t)=M_x t+\delta_a
$$

with three distinct constants $\delta_a\in V$. Choose $M_x$ by (3) using $T_x$ and $C_{P^{-1}x}$, independently of $k,a$. The coefficient checks in (2) work at every position. On the odd cycle, the new $F$ digit is $M_x w+\delta_a$ and the new $H$ digit before applying $\alpha^{-1}$ is $M_{P x}w+\delta_a$. At a common input the old outputs, if equal, therefore force separation at the new digit for different families. Within each family we already have bijectivity in the label.

On all further digits of $D$ use the ordinary step (2). Separation persists by projection. A row on an odd cycle projects to one on an odd cycle, and labels within a family are already separated. For each size-three digit use as its marked $Y$ digit the input at the preceding size-three digit, or $a$ if it is the first such digit. This convention includes (4) and the negative case above. Across all families the $Y$ digits now reveal $a$ and every size-three input except the last, whenever such inputs exist. Guess that one remaining digit. All larger digits can be recovered in order by the invertible $M$ at the mark. If there are no size-three inputs, guess $a$ instead. This proves the multiplicity bound and completes the preparation.

## 5. Closing the last size-three digit

Keep all $3|D|$ old labels $(a,k)$ as the new labels. At the marks prescribe the new $Z$ digit to be $a$. This gives all symbols once. Choose the new marked row digit $w$ and column digit $u$ subject to

$$
                       w+u=a-f(X,Y).
$$

For each equal-$X$ triple of labels choose one pair and insist on distinct $w$ values. For each equal-$Y$ triple choose one pair and insist on distinct $u$ values. A label lies in at most two chosen pairs and each already assigned neighbour excludes at most one value of $w$. Three choices suffice greedily. Thus the lifted marks have both multiplicity bounds. It remains to realize the marks on the odd cycles.

**Separated case.** For a label and each row $x$ on its old odd cycle choose target digits $w_x,u_x$ freely, using the prescribed $w,u$ at $X$. At each such row let the new output digits, on input $z$, be

$$
 \begin{aligned}
        F' &: z-w_x+u_x,\\
        H' &: A^{-1}\big(A(z-w_x)+b_x+u_{P_k x}-g(H_k(x))\big).
 \end{aligned}                                                        \tag{5}
$$

Here $b_x=0$ except that if $A=1$ we use one translation by one per cycle. The return in coordinates relative to $w_x$ now applies $A$ plus $b_x$. After an odd circuit it either negates, or translates by one. In either case there is just one odd orbit and it contains the prescribed point.

For fixed $x$ each old $F$ output has exactly three labels, one per family. At most one has been prescribed by (5), by separation. Fill any missing functions on the new digit by translations, making all three offsets distinct. Do the same independently for $H$. These choices give bijectivity in the label and the row maps and symbol maps have coefficients one and two respectively. Both filled functions project to their old functions, so the lifted return also projects to the old return. The filled positions only lie over even cycles of their own label, hence no odd orbit has been introduced there.

**Common-cycle case.** Group the labels by their $d$ in (4). Each group consists of three labels and all use the same cycle $P$. At each old row $x$ at most one of the three labels marks that row. Choose $w_x$ to be a permutation of the three labels onto the three digits, agreeing with the prescribed value at the mark if present. Choose $u_x$ constant on those labels, also respecting the mark if present. Apply (5) everywhere with the same $b_x$ for the three labels. Both offsets permute the three possibilities through $-w_x$, and the return verification is unchanged. This completes the last size-three step.

## 6. When the only size-three digit is first

If the odd part is exactly three, direct eight-colour arrays are given below. Otherwise the next digit $V$ has characteristic $p\ge5$ by the fixed-space argument of §4. It suffices to give data through these first two digits. Write $i\in\mathbb F_3$ for the first row digit, use $T_i,A$ for the action on $V$, and $q=|V|$. We have $T_i^3=I$. Distinguish the two signs of $\alpha$ on the first digit.

### 6.1. Negative sign

Let $s=(q-1)/2$. We will choose three sets $S_z\subset V$ of size $s$, for $z\in\mathbb F_3$. The labels are

$$
             (i,r,t),\qquad r=0,1,\qquad
 t\in\begin{cases}S_{i+r}&r=0,\\ V\setminus S_{i+r}&r=1.\end{cases}
$$

The old functions on input $x$ are $F(x)=x+r-i$ and $H(x)=x-i-r$, so $P(x)=2i-x$. Each old output at fixed $x$ occurs $q$ times since the two values of $r$ contribute $s$ and $q-s$. The only odd cycle is $i$. Mark it, with first column $r$ and first symbol $i+r$.

At $i$ choose $C_i$ by the return lemma for $T_i A^{-1}$, and $M_i$ by (3). Mark row and column digits $w,u$ chosen via

$$
        u=M_i w+b_{i,r},\qquad t=w+T_i u+f(i,r).
$$

Both $w$ and $u$ are injective in $t$ for fixed $i,r$, and the marked symbols run through all values. Moreover $u=L_i t+\ell_{i,r}$ for an invertible $L_i$ and an arbitrary translation $\ell_{i,r}$. The coefficient of $b_{i,r}$ is $(I+M_iT_i)^{-1}$. The row bound follows from having only two $r$'s. To get the column bound we want no triple intersection among

$$
      L_i S_i+\ell_{i,0}
       \qquad\text{and separately among}\qquad
      L_i(V\setminus S_{i+1})+\ell_{i,1},\qquad i=0,1,2.
$$

Choose $S_0,S_1$ to make the first two sets of the first family disjoint, using $2s<q$. In the second family consider the complements $L_i S_{i+1}+\ell_{i,1}$. For $i=2,0$ make these two sets distinct by translation, possible for a nonempty proper set. Their union has at least $s+1$ elements. Choose $S_2$ so the third complement covers every remaining point, possible since $q-(s+1)=s$.

On row prefix $i$ use the new output digits on input $z$

$$
                   z-w+u,\qquad
                   A^{-1}\big(C_i(z-w)+u-g(H(i))\big).
$$

The return fixes $w$ with linear part $C_i$. At a fixed row prefix the prescribed old $F$ outputs $r$ distinguish the two marked groups, as do the old $H$ outputs $-r$. Within each group the offsets are injective by $M_i-I$ and $M_i-C_i$. Fill all unprescribed offsets separately for each old output so the $q$ lifted functions give permutations in the label. At every row prefix $x$ use linear parts $I$ for $F$ and $A^{-1}C_x$ for $H$, **including the unprescribed positions**, so the offsets remain distinct at every row digit. These unprescribed positions lie over even cycles. All row and symbol conditions follow as in §3.

### 6.2. Positive sign

Use labels $(d,t)\in\mathbb F_3\times V$. On the first digit take $F(x)=x+d,\ H(x)=x+1+d$, so $P x=x+1$. Fix $v\ne0$ in $V$. Partition the $t$'s into two classes $r(t)=0,1$ so no three consecutive points along $v$ are in the same class. On each coset of the span of $v$, alternation along the representatives $0,\ldots,p-1$ works also across the join.

For each $d$ call the three positions $x_j=j-d$, $j=0,1,2$. Put $C_x=A$ at $x_0,x_1$, and take $C_{x_2}$ from the return lemma for $T_{x_2}A^{-1}$. At $x=x_0,x_1$ put

$$
                u_x(t)=-t+[x]v,\qquad
                w_x(t)=t-T_x u_x(t)-f(x,x+d)
$$

where $[x]\in\{0,1,2\}$ is the representative. At $x=x_2$ take $u_x=0$ and $w_x=C_x^{-1}t$. On row digit $z$ the new functions are

$$
                 z-w_x+u_x,\qquad
                 A^{-1}\big(C_x(z-w_x)+u_{P x}-g(H(x))\big).
$$

The return transports the chosen centres $w_x$ and has linear update $C_x$ on deviations. At $x_0$ the circuit acts by $C_{x_2}A^2=C_{x_2}$. Thus there is one odd orbit containing all three centres. The row and symbol conditions follow as before.

For fixed row and old output, $d$ is fixed. In the first function the coefficient in $t$ is $-(2I+T_x)$ at the first two positions and $-C_x^{-1}$ at the last. The first is invertible since $(-2)^3-1=-9$ and $p\ge5$. In the second function, before applying $A^{-1}$, the coefficients at the three positions are

$$
           -A(I+T_{x_0})-I,\qquad -A(I+T_{x_1}),\qquad -2I.
$$

All are invertible. For the first use that $A$ commutes with $T_x$ since $\alpha$ is trivial on this prefix. On the $+1$ eigenspace the first matrix is $-(2I+T_{x_0})$, on the other it is $T_{x_0}$.

Mark the centre at $x_{r(t)}$. Its symbol is $(2r(t)-d,t)$, giving all symbols once. At fixed first row, each of the two possible $r$'s determines $d$, and $w_x(t)$ has invertible coefficient $I+T_x$. At fixed first column $r$ and second column $u$, a triple would require all three $t=-u+[x]v$ in class $r$, contrary to the partition.

### 6.3. Order six

Order rows and columns by $3s+x$ with $s\in\{0,1\}$ the sector and $0\le x<3$. With rows separated by spaces the arrays are

* Positive sign  012345 235014 143207 624150 507463 351726
* Negative sign  012345 235014 746201 507163 624530 351472

In each, every colour occurs at most once in each row, column and symbol, with sizes $5,5,5,5,5,5,3,3$. This handles the final small case. If the odd part has order one the trivial prefix already meets all conditions in §1. Together with §1 and the ordinary extension on any remaining digits this proves the theorem for Sylow order two.

## 7. Larger cyclic Sylow subgroups by conjugating the ordinary step

Let $h\ge2$ be a power of two. Write $\gamma$ for the action of a generator of $C_{2h}$ on $N$ and $\alpha=\gamma^h$. Thus the product in $G$ is

$$
                  (x,u)(y,v)=(x\cdot\gamma^u y,u+v).
$$

Use a series invariant under $N$ and $\gamma$, with elementary abelian factors. We only need §§2–3 with the involution $\alpha$, which do not require irreducibility. The action of every power of $\gamma$ is triangular with invertible digit coefficients for exactly the reason in (1).

### 7.1. Weak data

Iterate (2) on every digit, using the input at the previous size-three digit as the output $Y$ at the next size-three digit. At the first such position choose the output so that after applying a specified power of $\gamma$ to $Y$ the digit becomes a specified constant. This choice can depend on earlier inputs and is allowed in (2). We obtain data satisfying §1 except for the bound on the multiplicity of $Y$. Here $X=k$ and $Z$ is a permutation. Without a size-three digit $Y$ is a permutation too. Otherwise its fibres have size at most three by guessing the last size-three input, as in §4.

Take $a=0,\ldots,h-1$ and write $a=b+\delta h/2$ where $0\le b<h/2$ and $\delta\in\{0,1\}$. Associate residues

$$
   i=2(b+\delta)\bmod h,\qquad j=(i+2a)\bmod h,\qquad
   i+2a=j+\epsilon h\bmod 2h,\qquad s=(2i+2a)\bmod 2h .
$$

Use even representatives $0\le i,j<h$ and $\epsilon\in\{0,1\}$. Each even $i$ occurs twice. Each even $j$ also occurs twice because $j/2=2b+\delta\bmod h/2$. This is immediate for $h=2$ and follows from the two parities and the kernel of doubling otherwise. Each $s$ occurs at most twice, since $s/2=3b+2\delta+\delta h/2\bmod h$ is injective at fixed $\delta$.

Choose weak data separately for each $a$, suppressing $a$ on $F,H,Y,Z$. For

$$
                     W_a(k)=\gamma^{\epsilon h-i}Y(k)
$$

prescribe different constants 0 and 1 in the first size-three position for the two choices of $a$ with a common $j$, if there is such a position. For a given $j$ the power of $\gamma$ is fixed once $a$ is fixed and acts bijectively. Thus among all $(a,k)$ each $(j,W_a(k))$ occurs at most three times and a triple comes from a single $a$.

### 7.2. Transport

In block $(a,k)$ at row $(x,u)$ take cells of type $A,B$ in columns

$$
           (\gamma^{-u}F_{u,k}(x),u+2a),\qquad
           (\gamma^{-u}H_{u,k}(x),u+2a+1).
$$

For $r=(u-i)\bmod h$ in $[0,h)$ set

$$
 F_{u,k}=\gamma^r F_k\gamma^{-r},\qquad
 H_{u,k}=\begin{cases}
          F_{u,k}& r<h-1,\\
          \gamma^r H_k\gamma^{-r}&r=h-1 .
         \end{cases}
$$

Conjugation preserves the separate bijections and the row-to-symbol property. Column sectors then labels partition each row. The row and column edges in the block form rims as in §1, the transition from type $A$ to the next type $A$ taking sector $u$ to $u+1$ by

$$
           F_{u+1,k}^{-1}\gamma H_{u,k}.
$$

The first $h-1$ transitions from $i$ act by $\gamma$. The last acts by $F_k^{-1}\gamma^h H_k\gamma^{1-h}$. Hence after $h$ transitions the update is exactly $P_k=F_k^{-1}\alpha H_k$. Symbol sectors are $2u+2a$ and $2u+2a+1$ and the functions have period $h$, so the symbol edges join the same types at the same row value $x$ in sectors differing by $h$.

A cycle of length $l$ of $P_k$ requires $hl$ transitions to close after identifying the symbol partners. If $l$ is even this circuit closes in the original rim too, giving two rims exchanged by symbol edges. If $l$ is odd this circuit reaches the symbol partner, so there is one rim of length $4hl$ with antipodal edges. The only odd cycle of $P_k$ contains its mark $X_k=k$. Choose a bit $o$ and delete

$$
                      A_{i+oh}(k),\qquad B_{i+(1-o)h}(k).             \tag{6}
$$

They are on that rim at positions $0$ and $q+1$ with $q=2hl$ since the second is one row step past the antipode. Colour $1,\ldots,q$ by parity, and $q+2,\ldots,2q-1$ by opposite parity. Both paths have even order, and all surviving symbol edges are proper. The other components use opposite phases on the twin rims as in §1. The two private parts thus have $n-1$ cells each.

### 7.3. Two matching problems

Give the cells in (6) colours $c$ and $1-c$ using two extra colours. Put $r=c\oplus o$ with addition modulo two. The bit $r$ is the colour used in the lower row sector $i$.

* For equal $(i,k)$ choose opposite $r$ bits. These pairs form a matching and prevent row conflicts.
* For equal $(s,Z(k))$ choose opposite $c$ bits. These pairs also form a matching, preventing symbol conflicts because $F_{i,k}=H_{i,k}=F_k$ and the two symbol sectors are $s$ and $s+1$, of opposite parity.
* For equal $(j,W_a(k))$ use distinct pairs $(r\oplus\epsilon,c)$. Indeed the first column sector is $j+(\epsilon\oplus o)h$, with odd part $\alpha^{\epsilon\oplus o}W_a(k)$. The second sector is $j+1+(1-(\epsilon\oplus o))h$, with odd part $\alpha^{1-(\epsilon\oplus o)}W_a(k)$. The two parities are different since $h$ is even and $j$ is even. A same-colour column conflict would require equal $\epsilon\oplus o$ and equal $c$, equivalently equal pairs as above.

In each triple for the third condition, $\epsilon$ is constant. Require opposite $r$ bits on an arbitrary pair in each triple. These new pairs and the first matching can be two-coloured together since their cycles alternate. Now within each group from the third condition a fixed $r\oplus\epsilon$ occurs at most twice. Require opposite $c$ on each such pair, together with the second matching. Again this is a union of two matchings. Put $o=c\oplus r$ to implement both choices. Each of the $hm$ blocks contributes one cell of each extra colour, completing the proof. $\square$

## 8. Constructive complexity

**Corollary.** Given the multiplication table of a group of order $n$ with nontrivial cyclic Sylow 2-subgroup, an optimal colouring with the indicated class sizes can be constructed deterministically in $O(n^2\operatorname{polylog} n)$ word operations on a random-access machine with words of $O(\log n)$ bits. The promise is important. No algorithm for the Hall–Paige positive case is claimed here.

Here is a complexity audit. The bound deliberately leaves powers of $\log n$ unspecified. It does not measure the running time of the small verification scripts in this directory, which select tiny matrices by enumeration.

1. Identify the identity and inverses by scanning the table. Writing $n=m\,2h$ with $m$ odd, find an element of order $2h$ by powering and use repeated sign kernels to obtain $N$. The signs can be computed by tracing each permutation on the successive subgroups. Tabulate conjugation and its needed powers. All of this takes at most the claimed time.
2. Obtain an elementary abelian series as in the proof. Generate the derived subgroups using the full lists of commutators (at most $n^2$ per step). For a list of generators scan it while maintaining a generating sublist, adding a generator only if outside the current subgroup. Recompute closure by breadth-first search after such additions. Each addition at least doubles the size, so per list the cost apart from reading it is $O(n\operatorname{polylog}n)$. In an abelian section pass successively to the subgroup of $p$th powers for a prime divisor of the current order. Each quotient thereby added is nontrivial elementary abelian. The primes can be found by trial division. Quotient tables, lifts and coordinate maps cost at most quadratic time times logarithmic factors per step, by scanning cosets and multiplying representatives. Choose a basis of each elementary abelian section by the same generating-sublist procedure, recording coordinates by enumeration.
3. To refine a section under the odd group and the cyclic generator, only a generating set of $O(\log n)$ elements is required. Their linear action is known by conjugating basis elements. Find a minimal invariant subspace by looping over the nonzero vectors in the section and computing, by closure under these generators and linear span, a generated subspace of least dimension. There are at most $n$ vectors and each closure takes polynomial time in $\log n$ because the dimension is at most $\log_2 n$. Repeat on the quotient and pull back. Across the construction the number of sections is $O(\log n)$. All lift maps in (1) can be tabulated by group operations.
4. At a step from $d$ to $dq$ labels the local vector space has $q$ elements. The return matrix construction uses polynomial time in $\log n$ apart from possibly scanning the prime field for a scalar of order $p-1$ (trial each element by its successive powers costs $O(p^2)$ in total and need be done only once per field). The generalized 1-eigenspace and its complementary image need only ordinary linear algebra, and a triangular basis on the former can be found by taking successive eigenvectors in quotients. For four translates, at each column search at most $q$ vectors, testing independence. The characteristic-three recursion uses Schur complements with no branching above dimension two, and constant enumeration in dimension two. Consequently even separate matrix choices per old label and prefix row cost $O(d^2 q\operatorname{polylog} n)$ after the scalar lookup. The indices at which decisions are needed are determined before the extension.
5. Store the two families as arrays, their inverses in the row argument, and cycles of their return permutations. Building the arrays costs $O((dq)^2\operatorname{polylog} n)$ per stage. At most three copies are needed in §§4–5. The triple choices and the free completions of offsets are made by grouping by old row and output. In §6 the translated sets can be selected by at most $q$ trials of size $q$ each. No searches over colourings are needed, including for the fixed arrays of order six.
6. For $h\ge2$ make at most $h$ independent runs on the odd part of order $m$, costing $O(hm^2\operatorname{polylog} n)$. The sector transport constructs $hm$ blocks of $2n$ cells by array lookup. Build their conflict graphs by grouping equal rows, columns and symbols separately within each block. Each name occurs at most twice in a block. The smaller graphs of matching constraints are built by the same grouping with bounded multiplicities. Sorting and two-colouring are within the bound.

Writing down $n^2$ colours already costs quadratic time in this representation. Feit–Thompson guarantees termination of the decreasing derived series.

## 9. Checking examples

The accompanying Python code takes a group multiplication table, computes the odd subgroup, obtains elementary abelian layers from minimal normal subgroups in successive quotients and constructs the colouring in the input numbering. A separate verifier uses only the original table and the proposed colour array. In particular it reads none of the auxiliary decomposition data. The implementation enumerates small matrices and is intended for modest orders.

In the supplied example the group has order 42. It is the semidirect product of the cyclic group of order seven by the cyclic group of order six acting by multiplication by three. The certificate uses 42 classes of size 41 and two of size 21. The checker verifies all 1,764 cells.

The tests cover 236 relabelled input tables, including repeated isomorphism types, and 48 inputs with supplied decompositions. These computations illustrate the construction. The proof for all orders is in §§1–7.

## 10. Reproducibility and limitations

An earlier version of this work and its programs are public in our own project repository [6]. This version expands several proof steps. The supplement contains the same construction and test files. The reference implementation uses Python 3.12 and its standard library. Its input and output are JSON matrices with integer entries starting at zero. From the directory containing the files run

```text
python -I -B -S -O verify.py example.json colours.json
python -B -S solve.py example.json fresh.json
python -B -S verify.py example.json fresh.json
python -B -S cases.py
python -B -S check146.py
python -B -S transport146.py
python -B -S mat146.py
```

Use a new filename for the generated array. The stand-alone verifier checks the group axioms and cyclic Sylow hypothesis, then tests the row, column and symbol constraints and class sizes against the original table. It imports no construction code. The two verifications should report order 42 and 44 colours. The four test scripts respectively check 236 relabelled inputs and five negative controls, 29 inputs for Sylow order two, 19 inputs for larger cyclic Sylow subgroups, and 82,160 sets of four distinct translates containing zero over the two-dimensional ternary space. The last normalization subtracts one translate from all four. The minimum count of avoiding matrices in that enumeration is three.

The small-matrix search in these programs can be expensive. It is independent of the complexity proof in §8. The solver addresses only the nontrivial cyclic Sylow case. The general proof uses the odd order theorem, and the complementary case uses Hall–Paige. We give no classification of optimal partitions or extension to all Latin squares. The finite tests are internal checks and the proof has no formal verification.

## References

[1] L. Goddyn, K. Halasz and E. S. Mahmoodian. [The chromatic number of finite group Cayley tables](https://doi.org/10.37236/7874). Electronic Journal of Combinatorics 26(1), P1.36, 2019.

[2] K. Shokri and M. Akbari. [On the chromatic number of Cayley tables of dihedral groups](https://arxiv.org/abs/2611.13274). arXiv:2611.13274, 2026.

[3] E. Vine. [Decompositions of group tables into transversals, and their chromatic number](https://hexagonmath.org/pdf/2612.08730v1). Hexagon preprint 2612.08730v1, 2026.

[4] J. N. Bray, Q. Cai, P. J. Cameron, P. Spiga and H. Zhang. [The Hall–Paige conjecture, and synchronization for affine and diagonal groups](https://doi.org/10.1016/j.jalgebra.2019.02.025). Journal of Algebra, 2019. [Preprint](https://arxiv.org/abs/1811.12671).

[5] G. Gonthier and collaborators. [A machine-checked proof of the odd order theorem](https://doi.org/10.1007/978-3-642-39634-2_14). Interactive Theorem Proving, 2013.

[6] Alswek research project. [Optimal colourings of finite group tables in every order](https://github.com/Alswek123/group-table-colouring/tree/8b9365db223749e5328bc5c2ea5f44d49f99629d). Working preprint and programs, 1 January 2027 (China time).
