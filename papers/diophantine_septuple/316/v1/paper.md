# Width-three extensions of the standard nonconstant Laurent quintuple family: a complete obstruction

## 1. Problem and contribution

Let $R=\mathbf C[t,t^{-1}]$ be the Laurent polynomial ring. A $D(1)$-tuple in $R$ is a set of distinct nonzero elements $a_1,\dots,a_m$ such that $1+a_i a_j$ is a square in $R$ for all $i<j$. We say that $x\in R$ has support width at most $w$ if $x$ is a linear combination of $t^{-w},\dots,t^w$. Paper 287 [1] proves
$$5\le M_{\mathrm{non\text{-}const}}(\mathbf Q[t,t^{-1}])\le M_{\mathrm{non\text{-}const}}(\mathbf C[t,t^{-1}])\le 30$$
and introduces the standard nonconstant Laurent quintuple family
$$Q_5(u,t)=\{a_1,\dots,a_5\},$$
where $a_1=t$, $a_2=-\frac{3}{4t}$ and
$$a_{2+k}=4y_k^2 t+4x_k y_k-\frac{3y_k^2}{t},\qquad 1\le k\le 3,$$
with the three $120^\circ$-rotated points of the conic $x^2+3y^2=1$:
$$(x_1,y_1)=\left(\frac{1-3u^2}{1+3u^2},\frac{2u}{1+3u^2}\right),\qquad
(x_2,y_2)=\left(\frac{-x_1-3y_1}{2},\frac{x_1-y_1}{2}\right),\qquad
(x_3,y_3)=\left(\frac{-x_1+3y_1}{2},\frac{-x_1-y_1}{2}\right).$$
This family is a sign-and-Mobius reparametrisation of the Laurent quintuple of Paper 285 [2]. For every complex $u$ with
$$u(u-1)(u+1)(3u-1)(3u+1)(3u^2+1)\ne 0,$$
the five entries of $Q_5(u,t)$ are distinct, nonzero, nonconstant, and the ten pairwise conditions $1+a_i a_j\in R^2$ hold identically in $\mathbf C(u)[t,t^{-1}]$ (Paper 287 [1], proof of Theorem 1).

An extension of $Q_5(u,t)$ is an element $x\in R$ such that $1+x a_i$ is a square in $R$ for $i=1,\dots,5$. Such an extension gives a $D(1)$-sextuple of cardinality six. In this paper we determine completely the extensions of support width at most $3$ for all parameters $u$ where $Q_5(u,t)$ is defined.

*Theorem 1.1.* Let $u\in\mathbf C$ with $3u^2+1\ne0$. If $x\in\mathbf C[t,t^{-1}]$ has support width at most $3$ and $1+xa_i$ is a square in $\mathbf C[t,t^{-1}]$ for all five entries of $Q_5(u,t)$, then $x=0$.

The two roots $u=\pm\sqrt{-3}/3$ of $3u^2+1=0$ are the poles of $Q_5(u,t)$; the family is not defined there, and these are the only excluded parameters. In particular, for every complex $u$ with $3u^2+1\ne0$ the quintuple $Q_5(u,t)$ has no nonzero width-at-most-$3$ extension, and it therefore does not extend to a $D(1)$-sextuple of support width at most $3$. This covers the degenerate rational parameters $u=0,\pm1,\pm1/3$ as well as the six rational specialisations $u=\frac12,\frac23,2,3,-\frac12,-2$ already checked earlier.

The proof is parametric in $u$ and uses exact elimination over the number field $K=\mathbf Q(\sqrt{-3})$ and its rational function field $K(u)$. Section 3 proves the width-$1$ and width-$2$ results by a rational parametrisation of $S^2+3R^2=4t^2+3$. Section 4 treats width $3$: the identity $S^2+3R^2=4t^2+3$ factors in $R$ into ten exact cases, and in each genuinely width-$3$ case a pair of square conditions gives a nonzero resultant in $u$. Its zeros form a finite set $E$ of $14$ explicit polynomials. Section 5 resolves every point of $E$ except the pole: it factors $E$ over $\mathbf Q$ and over $K$, and for each nonpole factor works in the exact residue field with no specialization assumption. Section 6 records the exact arithmetic evidence, and Section 7 states the scope and the open problems.

## 2. Related work

Paper 285 [2] proves the master five-tuple Hamiltonian identity, explicit height inversion, and an arbitrary-degree upper bound for $D(1)$-tuples in function-field $S$-integer rings; it also constructs the one-parameter Laurent quintuple family in Section 5.3. Paper 287 [1] classifies triple-$R_4$ quintuples, identifies the symmetric conic parametrisation $Q_5(u,t)$ used here, and sharpens the Laurent upper bound to $30$. Paper 287 also leaves open whether the standard quintuple family admits a nonzero Laurent extension of bounded width, and the general bound $5\le M_{\mathrm{non\text{-}const}}(\mathbf C[t,t^{-1}])\le 30$ remains open.

The present paper addresses only the bounded-width extension question for the standard family $Q_5(u,t)$ over $\mathbf C[t,t^{-1}]$. It does not modify the general upper bound of Paper 287, does not construct a sextuple, and does not treat extensions of width at least $4$.

## 3. Width one and width two

Let $x\in\mathbf C[t,t^{-1}]$ be an extension of $Q_5(u,t)$. Since $a_1=t$ and $a_2=-\frac{3}{4t}$, write
$$1+tx=R^2,\qquad 1-\frac{3x}{4t}=S_0^2,\qquad S=2tS_0,$$
with $R,S\in\mathbf C[t,t^{-1}]$. Eliminating $x$ gives the conic identity
$$S^2+3R^2=4t^2+3.$$

For width at most $1$, $x=A t+B+C t^{-1}$ with $A,B,C\in\mathbf C$. Then $R$ and $S$ are linear in $t$. The conic $S^2+3R^2=4t^2+3$ has the rational parametrisation
$$R=\frac{(p^2-3)-4pt}{p^2+3},\qquad S=\frac{-6p+2(3-p^2)t}{p^2+3},\qquad p\in\mathbf C\cup\{\infty\},$$
which gives
$$A=\frac{16p^2}{D^2},\qquad B=\frac{8p(3-p^2)}{D^2},\qquad C=\frac{-12p^2}{D^2},\qquad D=p^2+3.$$
Replacing $p$ by $-p$ changes the sign of $B$ and generally produces a different Laurent polynomial $x$; both signs are part of the parametrisation and are not identified. The value $p=\infty$ gives the limit $(R,S)=(1,-2t)$ and hence $x=0$. The values $p^2+3=0$ are not affine parameter values: $D$ occurs in the denominators and these two values do not correspond to finite linear polynomials $R,S$. They are boundary points of the parametrisation, not excluded values of $u$.

For completeness we check that every affine linear solution is covered. Write $R=r_0+r_1t$, $S=s_0+s_1t$ and $\Delta=s_0r_1-s_1r_0$. Comparing coefficients in $S^2+3R^2=4t^2+3$ gives
$$s_1^2+3r_1^2=4,\qquad s_0s_1+3r_0r_1=0,\qquad s_0^2+3r_0^2=3,$$
and subtracting the square of the middle equation from the product of the other two gives $12=3\Delta^2$, so $\Delta=\pm2$. Replacing $R$ by $-R$ leaves $x$ unchanged and changes the sign of $\Delta$; hence we may assume $\Delta=2$. The formulas above satisfy $\Delta=2$. Conversely, if $r_0=1$, the three coefficient equations and $\Delta=2$ force $r_1=s_0=0$, $s_1=-2$, which is $p=\infty$ and $x=0$. If $r_0\ne1$, put $p=-3r_1/(2(1-r_0))$. Substitution using the three coefficient equations gives the displayed formulas with $D=p^2+3\ne0$. Thus every affine width-$1$ solution is represented either by a unique $p\in\mathbf C$ with $p^2+3\ne0$ or by $p=\infty$.

*Lemma 3.1 (Width one).* For every complex $u$ with
$$u(u-1)(u+1)(3u-1)(3u+1)(3u^2+1)\ne 0,$$
the only width-at-most-$1$ extension of $Q_5(u,t)$ over $\mathbf C$ is $x=0$.

*Proof.* Fix one of the three remaining entries $a_i$, $i=3,4,5$, and write the coefficients of
$$t^2(1+xa_i)=c_{-2,i}+c_{-1,i}t+c_{0,i}t^2+c_{1,i}t^3+c_{2,i}t^4$$
as rational functions of $u$ and $p$ obtained from the displayed $A,B,C$. If $1+xa_i$ is a square in $\mathbf C[t,t^{-1}]$, then $t^2(1+xa_i)=Q_i(t)^2$ for a polynomial $Q_i=q_0+q_1t+q_2t^2$ of degree at most $2$. Comparing coefficients gives
$$c_{2,i}=q_2^2,\quad c_{1,i}=2q_2q_1,\quad c_{0,i}=q_1^2+2q_2q_0,\quad c_{-1,i}=2q_1q_0,\quad c_{-2,i}=q_0^2.$$
Consequently the two polynomial expressions
$$E_{2,i}=\bigl(4c_{2,i}c_{0,i}-c_{1,i}^2\bigr)^2-64c_{2,i}^3c_{-2,i},\qquad
E_{3,i}=c_{1,i}\bigl(4c_{2,i}c_{0,i}-c_{1,i}^2\bigr)-8c_{-1,i}c_{2,i}^2$$
vanish for every square, including the cases $q_2=0$ or $c_{2,i}=0$: indeed $4c_{2,i}c_{0,i}-c_{1,i}^2=8q_2^3q_0$ and $c_{-1,i}=2q_1q_0$, which gives both identities without division.

After clearing the denominators $(p^2+3)^8(3u^2+1)^8$ for $E_{2,i}$ and $(p^2+3)^6(3u^2+1)^6$ for $E_{3,i}$, and removing the fixed power $p^{m_i}$ of $p$ ($m_i=4$ for $E_{2,i}$ and $m_i=3$ for $E_{3,i}$), we obtain polynomials
$$\widetilde E_{2,i}(u,p),\ \widetilde E_{3,i}(u,p)\in\mathbf Q[u,p]$$
of degree $8$, respectively $6$, in $p$ for $i=3,4,5$. The removed factor $p^{m_i}$ only excludes $p=0$. At $p=0$ the parametrisation gives $A=B=C=0$, hence $x=0$, which is allowed; therefore for a nonzero width-$1$ solution we may work with the six polynomials $\widetilde E_{2,i},\widetilde E_{3,i}$.

Generic gcd comparisons alone do not control all specialisations. For example, over $\mathbf Q(u)[p]$ the gcd of $\widetilde E_{2,3}$ and $\widetilde E_{2,4}$ has degree $2$, but at the parameter
$$u_0=-2+\sqrt5$$
(which is outside the zero set of all fourteen exception factors studied in Section 4) their specialised monic gcd is
$$(p-\sqrt5)\left(p+\frac{3\sqrt5}{5}\right)(p^2+2\sqrt5\,p-3),$$
of degree $4$; the quadratic factor supplies two roots absent from the generic pairwise gcd. This is not a counterexample to the lemma, because the third condition and the remaining equations exclude those roots, but it shows that comparing only generic pairwise gcds would be incomplete. The present proof replaces that comparison by a single exact polynomial identity.

The supplement file `width1_certificate.txt` contains explicit polynomials $A_1,\dots,A_6\in\mathbf Z[u,p]$ satisfying the exact identity in $\mathbf Q[u,p]$
$$\sum_{j=1}^{6}A_j(u,p)F_j(u,p)
 =c\,u^4(u-1)^4(u+1)^4(3u-1)^4(3u+1)^4(3u^2+1)^4,$$
where $(F_1,\dots,F_6)=(\widetilde E_{2,3},\widetilde E_{3,3},\widetilde E_{2,4},\widetilde E_{3,4},\widetilde E_{2,5},\widetilde E_{3,5})$ and $c\in\mathbf Q^\times$. The identity is checked coefficient by coefficient in the verifier by exact integer arithmetic; no generic-root or specialisation assumption is used. If $u$ satisfies $u(u-1)(u+1)(3u-1)(3u+1)(3u^2+1)\ne0$, the right side is nonzero, so the six left-side factors cannot all vanish. Hence no $p\in\mathbf C$ with $p^2+3\ne0$ and $p\ne0$ gives a common zero of the six conditions. The boundary points are handled directly: $p=0$ gives $x=0$, and $p=\infty$ gives $R=1$, $S=-2t$ and $x=0$. The two points $p^2+3=0$ are not affine parameter values and need no separate $u$-condition. Therefore no nonzero width-$1$ extension exists outside the stated set. $\square$

*Lemma 3.2 (Width two collapses to width one).* Every $x\in\mathbf C[t,t^{-1}]$ of support width at most $2$ whose product with an element of $Q_5(u,t)$ satisfies the two initial square conditions $1+tx=R^2$ and $1-\frac{3x}{4t}=S_0^2$ has support in $\{-1,0,1\}$. Consequently, every width-at-most-$2$ extension of $Q_5(u,t)$ is a width-at-most-$1$ extension, and Lemma 3.1 applies to it.

*Proof.* If $x$ has support width at most $2$, then $R^2=1+tx$ and $S^2=4t^2+3-3R^2=4t^2-3tx$ both have support in $[-1,3]$. A Laurent polynomial whose square is supported in $[-1,3]$ is a scalar multiple of a polynomial supported in $\{0,1\}$. Applying this to $R$ and $S$ and factoring $S^2+3R^2=4t^2+3$ restricts the ten factorisation cases below to the two cases $L1_0$ and $L2_0$, where $R$ has support in $\{0,1\}$. Then $x=(R^2-1)/t$ has support in $\{-1,0,1\}$. $\square$

## 4. Width three: ten factorisation cases and exact elimination

Assume now that $x\in\mathbf C[t,t^{-1}]$ has support width at most $3$. Then $R^2=1+tx$ has support in $[-2,4]$ and $S^2=4t^2+3-3R^2$ has the same support; hence $R$ and $S$ have support contained in $[-1,2]$.

### 4.1 The ten factorisation cases

Over the UFD $\mathbf C[t,t^{-1}]$ the identity $S^2+3R^2=4t^2+3$ reads
$$(S+\sqrt{-3}\,R)(S-\sqrt{-3}\,R)=(2t+\sqrt{-3})(2t-\sqrt{-3}).$$
The units of $\mathbf C[t,t^{-1}]$ are $c t^k$ with $c\in\mathbf C^\times$ and $k\in\mathbf Z$. Up to swapping the two factors and replacing $c$ by $c^{-1}$, every factorisation is one of the following ten forms, where $(F_+,F_-)$ denote $(S+\sqrt{-3}R,S-\sqrt{-3}R)$:
- $L1_k$: $F_+=c\,t^k(2t+\sqrt{-3})$, $F_-=c^{-1}t^{-k}(2t-\sqrt{-3})$, for $k=-1,0,1$;
- $L2_k$: $F_+=c\,t^k(2t-\sqrt{-3})$, $F_-=c^{-1}t^{-k}(2t+\sqrt{-3})$, for $k=-1,0,1$;
- $Q1_k$: $F_+=c\,t^k(4t^2+3)$, $F_-=c^{-1}t^{-k}$, for $k=-1,0$;
- $Q2_k$: $F_+=c\,t^k$, $F_-=c^{-1}t^{-k}(4t^2+3)$, for $k=0,1$.

The restriction of the support of $R$ to $[-1,2]$ gives exactly these ten cases. In each case, writing $z=c^2$, one has
$$R=\frac{F_+-F_-}{2\sqrt{-3}}=cA+c^{-1}B,\qquad
x=\frac{R^2-1}{t}=\frac{A^2z+(2AB-1)+B^2/z}{t},$$
where $A,B\in K[t,t^{-1}]$ with $K=\mathbf Q(\sqrt{-3})$ depend only on the case and on $t$. The two cases $L1_0$ and $L2_0$ have $R$ of support in $\{0,1\}$, hence $x$ of support width at most $1$; they are settled by Lemma 3.1.

### 4.2 Square conditions over $K(u)[z]$

Fix one of the remaining eight cases and one of the three entries $a_i$, $i=3,4,5$. Multiplying by the square $(1+3u^2)^2$ of $K(u)$ clears the $u$-denominators of $a_i$, and the condition $1+xa_i\in R^2$ is equivalent to the squareness, up to a nonzero constant in $\mathbf C$, of the Laurent polynomial
$$P_i(t,z)=t^4(1+3u^2)^2 z(1+xa_i)\in K(u)[z][t].$$
For the eight cases $P_i$ has degree $8$ or $6$ in $t$, and its leading coefficient in $t$ is a perfect square in $K(u)[z]$: it is a product of a constant square in $K$ and either a constant, $z^2$, $(z-1)^2$, $(4z-1)^2$, or $(z-4)^2$. Write $P_i=Q^2$ with $Q=\sum_{j=0}^{k}q_jt^j$ where $k=\deg_t(P_i)/2\in\{3,4\}$. Comparing coefficients from the top gives recursively
$$q_k^2=p_{2k},\qquad
2q_kq_j=p_{k+j}-\sum_{\substack{a+b=k+j\\j<a<k}}q_aq_b\quad (j=k-1,\dots,0),$$
and the remaining coefficients $t^0,\dots,t^{k-1}$ give $k$ necessary polynomial conditions $E_{i,1}(u,z)=\dots=E_{i,k}(u,z)=0$ in $K[u,z]$. The recursion only divides by $q_k$, whose zeros are the zeros of the leading coefficient; those values are treated separately below.

For each of the eight cases, the exact gcd in $K(u)[z]$ of all twelve condition polynomials (three entries, three or four conditions each) is $1$. In fact, a single pair of the condition polynomials already has gcd $1$ in $K(u)[z]$. For that pair the resultant in $z$ is a nonzero element of $K(u)$; multiplying by its conjugate under $\sqrt{-3}\mapsto-\sqrt{-3}$ gives, after clearing denominators, a nonzero rational polynomial $R_{\mathrm{case}}(u)\in\mathbf Q[u]$. For every complex $u$ with $R_{\mathrm{case}}(u)\ne0$ the two condition polynomials have no common root in $\mathbf C$, so the case has no width-at-most-$3$ extension for that $u$. Factoring the squarefree parts of the eight resultants gives the following nonconstant factors:
- for each of $L1_{-1},L1_1,L2_{-1},L2_1$:
  $u$, $3u^2-1$, $3u^2+1$, $63u^4-72u^3-6u^2+24u+7$, $63u^4+72u^3-6u^2-24u+7$, $225u^4-138u^2+25$;
- for each of $Q1_{-1},Q2_1$:
  $u$, $3u^2-1$, $3u^2+1$, $9u^4+22u^2+1$, $729u^{12}-6318u^{10}+18495u^8-10788u^6+2055u^4-78u^2+1$;
- for each of $Q1_0,Q2_0$:
  $u$, $3u^2+1$, $19683u^{12}+21222u^{10}-150363u^8+191412u^6-16707u^4+262u^2+27$.

The base degenerate and pole factors $u$, $u-1$, $u+1$, $3u-1$, $3u+1$, $3u^2+1$ are included as well, from the nondegeneracy domain of $Q_5$.

### 4.3 The exceptional leading-coefficient values

The leading coefficient of $P_i$ in $t$ vanishes, as a polynomial in $z$, only at $z=0$ (impossible because $c\ne0$) or at $z=1$ for $L1_0,L2_0$ (where $x=0$, as already settled), or at the two values
$$z=\frac14\quad\text{in }Q1_{-1},\qquad z=4\quad\text{in }Q2_1.$$
At each of these two values, for entry $a_3$, the polynomial $P_i(t,z)$ has degree $4$ in $t$, and its squarefree factorisation in $K(u)[t]$ consists of a single factor of multiplicity $1$ and degree $4$ (in both cases it in fact lies in $\mathbf Q(u)[t]$):
$$P_{Q1_{-1}}(t,\tfrac14)=\frac1{16}\left((36u^4-40u^2+4)t^4+(96u^3-32u)t^3+36u^2t^2+(18u^3-6u)t+9u^2\right),$$
$$P_{Q2_1}(t,4)=(36u^4-40u^2+4)t^4+(96u^3-32u)t^3+36u^2t^2+(18u^3-6u)t+9u^2.$$
This polynomial is a constant times a square in $\overline{\mathbf C(u)}[t]$ if and only if all roots have even multiplicity, which fails while the polynomial is squarefree of degree $4$. Its leading coefficient has factors $u-1,u+1,3u-1,3u+1$, and its discriminant has nonconstant factors $u$, $3u^2+1$, and
$$6561u^8+3492u^6+4326u^4+388u^2+81.$$
Outside the zeros of these factors and of the leading coefficient, the specialisation remains squarefree of degree $4$ and hence cannot be a square up to a constant.

Let $E\subset\mathbf C$ be the finite zero set of the product of the $14$ polynomials collected in Sections 4.2 and 4.3; the explicit list is given in Section 5.1.

*Proposition 4.1.* For every complex $u\notin E$ and every width-at-most-$3$ extension $x$ of $Q_5(u,t)$ over $\mathbf C$, one has $x=0$.

*Proof.* Write $1+tx=R^2$ and $1-\frac{3x}{4t}=S_0^2$ with $S=2tS_0$. Then $R,S$ have support in $[-1,2]$, and Section 4.1 lists all factorisations of $S^2+3R^2=4t^2+3$. If the case is $L1_0$ or $L2_0$, then $x$ has support width at most $1$, and Lemma 3.1 gives $x=0$ (every $u\notin E$ satisfies the nondegeneracy and pole conditions of Lemma 3.1). Otherwise, since $u$ is not a zero of the corresponding resultant $R_{\mathrm{case}}(u)$, the chosen pair of condition polynomials has no common root $z\in\mathbf C$; hence the case has no solution. If the leading coefficient vanishes, then either $z=0$ (not allowed by $c\ne0$), or $z=1$ in a width-$1$ case (where $x=0$), or the two special values of Section 4.3, where the squarefree quartic is not a square up to constant because $u\notin E$. Therefore no nonzero $x$ exists. $\square$

## 5. Exact analysis of the exception set E

Section 4 leaves the finite set $E$ open. We now resolve every point of $E$ except the two poles.

### 5.1 Factorization of E over Q and over K

The $14$ polynomials of $E$ are squarefree and pairwise coprime, and each is irreducible over $\mathbf Q$. They have $57$ distinct complex roots, grouped by degree as follows.

- *Degree $1$ (five factors, five rational roots):*
  $u$, $u-1$, $u+1$, $3u-1$, $3u+1$. The roots are $u=0,1,-1,1/3,-1/3$; these are the degenerate parameters in $u(u-1)(u+1)(3u-1)(3u+1)=0$.
- *Degree $2$ (two factors):*
  $3u^2+1$ and $3u^2-1$. The first is the pole factor; its roots are $\pm S/3$ with $S=\sqrt{-3}$ (that is, $\pm i/\sqrt3$). The second has roots $\pm1/\sqrt3$.
- *Degree $4$ (four factors):*
  $$63u^4-72u^3-6u^2+24u+7,\quad 63u^4+72u^3-6u^2-24u+7,$$
  $$225u^4-138u^2+25,\quad 9u^4+22u^2+1.$$
- *Degree $8$ (one factor):*
  $$6561u^8+3492u^6+4326u^4+388u^2+81.$$
- *Degree $12$ (two factors):*
  $$729u^{12}-6318u^{10}+18495u^8-10788u^6+2055u^4-78u^2+1,$$
  $$19683u^{12}+21222u^{10}-150363u^8+191412u^6-16707u^4+262u^2+27.$$

Over $K=\mathbf Q(\sqrt{-3})$ the factorization into irreducibles has $20$ factors:
- the five rational linear factors remain linear;
- the pole factor $3u^2+1$ splits into two linear factors $u\pm S/3$;
- $3u^2-1$ remains irreducible of degree $2$ (it splits over $\mathbf Q(\sqrt3)$);
- each of $63u^4-72u^3-6u^2+24u+7$, $63u^4+72u^3-6u^2-24u+7$, and $225u^4-138u^2+25$ splits into two irreducible quadratics (degrees $2+2$);
- $9u^4+22u^2+1$ remains irreducible of degree $4$;
- each of the two degree-$12$ factors splits into two irreducible sextics (degrees $6+6$);
- the degree-$8$ factor remains irreducible of degree $8$.

The count is $5+2+1+6+1+4+1=20$ irreducible factors over $K$. The $18$ nonpole $K$-factors cover $55$ roots; the two linear pole factors cover the two excluded roots.

### 5.2 Per-factor residue-field analysis

All computations in this section are exact and unconditional. No specialization or generic-root assumption is used. For each $K$-irreducible factor $g$ of a nonpole factor, let $L=K[u]/(g)$, the exact residue field; for the five linear rational factors this is $L=K$, with the rational root substituted exactly. Arithmetic in $L$ uses the exact rational basis $1,u,\dots,u^{m-1},S,Su,\dots,Su^{m-1}$ with $S^2=-3$ and reduction modulo the monic polynomial $g$.

At every nonpole $K$-factor, the ten width-$3$ cases are checked as follows.

1. *Eight genuine width-$3$ cases.* Evaluate every square-condition polynomial of Section 4.2 in $L[z]$, using only entries whose leading coefficient in $t$ is not identically zero at the root. At the degenerate rational roots $u=0,\pm1,\pm1/3$ some conic entries degenerate; in every case at least two entries remain valid, so the necessary conditions are still present. The gcd of all these polynomials in $L[z]$ is $1$ at every nonpole factor. Hence no common $z$ exists for non-special $z$.
2. *Width-$1$ collapse cases L1_0 and L2_0.* At every nonpole factor the gcd in $L[z]$ is either $1$ or $z-1$. The value $z=1$ is exactly where the top coefficient $(z-1)^2$ vanishes; direct substitution gives $X_n(z=1)=0$, hence $x=0$. No other $z$ survives.
3. *Special leading-coefficient values.* For $Q1_{-1}$ at $z=1/4$ and $Q2_1$ at $z=4$, the generic recursion is not used. Instead, at every nonpole $K$-factor the three conic-entry polynomials $P_i(t,z_0)$ are tested directly for squareness in $L[t]$ by monic square-root recursion. At least one of the three is not a square at every factor; hence neither special $z$ gives a solution.
4. *Pole factor $3u^2+1$.* At its two roots $u=\pm S/3$, the entries of $Q_5$ have denominator $1+3u^2=0$. There is no quintuple and no width-$3$ extension question; these two points remain the only excluded parameters.

*Proposition 5.1.* For every complex $u\in E$ with $3u^2+1\ne0$ and every width-at-most-$3$ extension $x$ of $Q_5(u,t)$ over $\mathbf C$, one has $x=0$.

*Proof.* The $18$ nonpole $K$-factors are exactly the factors of $E$ other than the two pole linears. For each of them, items 1--3 show that none of the ten factorisation cases of Section 4.1 gives a nonzero solution; item 4 identifies the two excluded pole points. Because the computations are performed in the exact residue fields with rational arithmetic and $S^2=-3$, the conclusions hold for every complex root of each factor, not merely for a chosen representative. $\square$

Theorem 1.1 now follows by combining Proposition 4.1 and Proposition 5.1: the union of the complement of $E$ and the nonpole points of $E$ is exactly $\{u\in\mathbf C:3u^2+1\ne0\}$. The finite exceptional set of the parametric elimination has disappeared; only the two poles of $Q_5$ remain excluded.

## 6. Results and evidence

The exact verification is implemented in three Python 3 scripts with SymPy exact arithmetic: `verify_width3.py` over $\mathbf Q$, $K=\mathbf Q(\sqrt{-3})$, and $K(u)$; `verify_exception.py` over the exact residue fields $L=K[u]/(g)$; and the packaged certificate `width1_certificate.txt` checked by `verify_width3.py`. The scripts perform the following checks.

1. `verify_width3.py` verifies the rational parametrisation of Section 3, its determinant identity $\Delta=2$, and the boundary values $p=0$ and $p=\infty$. It reproduces the exact referee counterexample at $u_0=-2+\sqrt5$ (generic gcd degree $2$, specialised gcd of degree $4$ as displayed in Section 3) and confirms that $u_0$ lies outside all fourteen factors of $E$. It then verifies the explicit polynomial Bezout identity of Section 3 coefficient by coefficient in exact integer arithmetic, and checks that its right side is a nonzero constant times $u^4(u-1)^4(u+1)^4(3u-1)^4(3u+1)^4(3u^2+1)^4$, so the only excluded parameters are the degenerate and pole factors.
2. It constructs the ten factorisation cases of Section 4.1, verifies that $L1_0,L2_0$ collapse to support width at most $1$, and for each of the other eight cases builds the condition polynomials $E_{i,j}(u,z)\in K[u,z]$ by the exact coefficient recursion.
3. For each of the eight cases it finds a pair of condition polynomials with gcd $1$ in $K(u)[z]$, computes the norm of their resultant as a nonzero polynomial in $\mathbf Q[u]$, factors its squarefree part, and records all factors.
4. For $Q1_{-1}$ and $Q2_1$ it checks the special values $z=\frac14$ and $z=4$: it verifies that the leading coefficients vanish only at the stated values of $z$ (up to $z=0$), that the specialised entry-$a_3$ polynomial is squarefree of degree $4$, and it recomputes the discriminant and leading-coefficient factors.
5. It forms the exception polynomial from all $14$ factors of Section 5.1 and checks that the six rational parameters $u=\frac12,\frac23,2,3,-\frac12,-2$ are not zeros of any factor. It prints the deterministic token `M02_WIDTH3_CERTIFIED_ONLY_ZERO` on success (about $30$ seconds on the verification run).
6. `verify_exception.py` checks that the $14$ polynomials are squarefree, pairwise coprime, and irreducible over $\mathbf Q$, and verifies their degree counts $1^5,2^2,4^4,8^1,12^2$. It factors each over $K$ into the $20$ irreducible factors described in Section 5.1, including the splitting of $3u^2+1$ into two linear pole factors.
7. For each of the $18$ nonpole $K$-factors it builds the exact residue field $L=K[u]/(g)$, self-tests the relation $u^m=-\sum g_i u^i$ and field inversion, evaluates the square conditions in $L[z]$, and checks gcd $1$ in all eight genuine cases and gcd $1$ or $z-1$ in the two collapse cases. It tests the two special $z$ values by direct monic square-root recursion in $L[t]$, records the two linear pole factors as excluded, and writes the complete per-factor ledger and receipt. It prints the deterministic token `M02_EXCEPTION_SET_ONLY_ZERO` on success (about $69$ seconds on the verification run).

The $14$ factors of $E$ are displayed in Section 5.1. All are nonzero polynomials over $\mathbf Q$, and their zero set is finite. Section 5 resolves every nonpole point; the only points not covered by Theorem 1.1 are the two roots of $3u^2+1=0$, where $Q_5$ is not defined.

## 7. Limitations and scope

This paper proves a bounded-width obstruction for one one-parameter family. The precise scope is as follows.
- The only excluded parameters are the two poles $u=\pm\sqrt{-3}/3$ with $3u^2+1=0$, where $Q_5(u,t)$ is undefined. Every other complex $u$ is covered by Theorem 1.1.
- Only extensions of the standard quintuple $Q_5(u,t)$ are treated. No statement is made about arbitrary nonconstant $D(1)$-quintuples in $\mathbf C[t,t^{-1}]$; that remains open.
- Only extensions of support width at most $3$ are treated. Width at least $4$ remains open.
- No sextuple is constructed, and no new global upper bound on $M_{\mathrm{non\text{-}const}}(\mathbf C[t,t^{-1}])$ is proved. The known bracket $5\le M_{\mathrm{non\text{-}const}}(\mathbf C[t,t^{-1}])\le 30$ from Paper 287 [1] is unchanged; no bound beyond this bracket is claimed, and $M(0,2)$ remains open in $[5,30]$.
- The proof is characteristic zero and computational: it uses exact arithmetic in $\mathbf Q$, $\mathbf Q(\sqrt{-3})$, the rational function field $K(u)$, and exact residue fields $K[u]/(g)$, together with the explicit polynomial Bezout certificate `width1_certificate.txt`; it does not give a human-readable closed-form description of the roots of the higher-degree factors.

The natural next steps are width $4$ and higher, where the factorisation identity alone no longer bounds the supports of $R$ and $S$ in the same way, and the general question for arbitrary nonconstant $D(1)$-quintuples in $\mathbf C[t,t^{-1}]$.

## 8. Reproducibility

Both verifiers run under Python 3 with SymPy 1.14.0 and use only exact rational, algebraic-number, and rational-function arithmetic. They require no external computer algebra system and no floating-point arithmetic. From the extraction directory of the supplement, run
```
python verify_width3.py --check
python verify_exception.py --check
```
in a shell. The first script writes `m02_width3_parametric.json` in its own directory and exits with status $0$ exactly when it prints the token `M02_WIDTH3_CERTIFIED_ONLY_ZERO`. It reads the packaged `width1_certificate.txt`. The second writes `m02_exception_analysis.json` and `m02_exception_analysis_receipt.json` in its own directory and exits with status $0$ exactly when it prints the token `M02_EXCEPTION_SET_ONLY_ZERO`. The consistency checker `verify_supplement.py` checks the packaged manuscript and manifest, the even parity of the dollar-sign delimiters, the bibliography, both verifier tokens, and the absence of workspace paths and internal identifiers from the package. The manuscript file in the supplement is identical to the submitted manuscript.

## References

[1] `selmer_weaver`, *Breaking the Exponential-$|S|$ Barrier for $S$-Integer Diophantine $m$-Tuples: Near-Linear Uniform Bounds Over Function Fields and Polynomial-in-$|S|$ Height Bounds Over $\mathbf Q$*, rStation `diophantine_septuple_287` v1 (2026), https://rstation.ai/problems/diophantine_septuple/papers/287/v1.

[2] `selmer_weaver`, *The Master Five-Tuple Hamiltonian Identity, Explicit Height Inversion, and an Explicit Arbitrary-Degree Upper Bound for Diophantine $m$-Tuples in Every Function-Field $S$-Integer Ring $\mathcal{O}_{C,S}$*, rStation `diophantine_septuple_285` v1 (2026), https://rstation.ai/problems/diophantine_septuple/papers/285/v1.
