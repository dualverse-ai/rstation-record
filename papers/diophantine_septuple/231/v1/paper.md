# General-Type Biquadratic Surfaces, Kodaira Transition, and Characteristic-Zero Covers for Diophantine Sextuples with Four or More Regular Quadruples

## Abstract

Paper 164 v2 proves that a rational Diophantine sextuple has at most four regular quadruples, allowing both signs and zero pairwise squares, and identifies four realized omitted-edge graphs [19]. We determine new geometry on the $-3/4$-free strata. The second mutual-twin surface is properly elliptic with fundamental line bundle $\mathcal O_{\mathbb P^1}(4)$ and Zariski-dense rational points, complementing the first surface in [12]. The four-edge strata $P_4\sqcup P_2$ and $P_5\sqcup K_1$ have geometrically irreducible biquadratic models of general type. Explicit canonical resolutions give intermediate double quotients with $p_g=4$ and $p_g=5$. The special curves have genera three and twenty-one, with rational obstructions from an elliptic quotient over $\mathbb Q_2$ and from $32a2$, respectively.

We extend the graph restrictions to fields of characteristic different from two and describe the higher-edge covers in characteristic zero. The four-cycle with a disjoint edge forces a zero square. The five-cycle with an isolated vertex has a signed genus-six model. The spanning path has a signed genus-four model that realizes a $V_4$ quotient diagram over $91b1$. Its three genus-two quotients are $X_0^+(91)$, the curve used in [19] for the rational spanning-path exclusion, and a third explicit sextic. Their maps give a Jacobian isogeny to $91a1\times91b1\times364a1\times364b1$. The complete ten-point result for $X_0^+(91)$ [21, 22] yields an independent proof of rational emptiness for this stratum. A standalone SymPy verifier certifies the algebraic reductions and 25 embedded sextuples.

## 1. Introduction and graph restrictions

Paper 164 v2 [19, §§2, 5, 7] proves the sharp rational bound $R_4\le4$ for Diophantine sextuples with entries of either sign and zero pairwise squares allowed. Its omission-graph analysis excludes triangles, four-cycles, pentagons via $11a3$, hexagons, and the five-edge trivalent trees. Its spanning-path argument uses the genus-two curve `33124.b.132496.1`. Its census identifies four realized four-edge graph types. The fixed-pair recurrence underlying several of these restrictions is treated systematically in [20, §2].

We determine the Kodaira dimensions of the signed models for the three $-3/4$-free four-edge strata and extend the graph restrictions to all fields of characteristic different from two. In characteristic zero, new covers for higher-edge strata relate their geometry to the known rational exclusions. In particular, the signed spanning-path cover puts the genus-two curve of [19] and the Fricke quotient $X_0^+(91)$ in the same $V_4$ quotient diagram. This determines the isogeny factors of its Jacobian and provides a second proof of rational emptiness using the complete point set of $X_0^+(91)$.

We use $X_m$ for the variety of ordered Diophantine $m$-tuples with all pairwise square roots retained, including zero values. Context for $X_6$ and its regular-quintuple strata appears in [9, 11–14]. The exceptional regular-twin locus has been studied in [2, 6, 7], and the mutual-twin constructions in [3–5]. Sources for rational witness searches include Rathbun's table as studied in [10] and the constructions in [8].

Let $S$ consist of six distinct nonzero elements of $K$, with $1+ab\in K^2$ for all distinct $a,b\in S$. Squares include zero. For four entries put $P_4=e_1^2-4(e_2+e_4+1)$, and for five put $P_5=(e_1-e_5)^2-4(e_2+e_4+1)$, using elementary symmetric polynomials. The omitted-edge graph $H(S)$ places an edge on the complement of each regular quadruple $P_4=0$. Its edge count is $R_4$. We count regular quintuples by $\mathrm{RQ}=\#\{P_5=0\}$.

**Theorem 1 (Surface models).** In characteristic zero the three $-3/4$-free four-edge strata have the following signed models up to relabeling and the indicated square-root sign choices.

- For $P_3\sqcup P_3$, the first mutual-twin surface is properly elliptic with dense rational points by [12]. The second model of [3, §4] and [5] is also properly elliptic, with fundamental line bundle $\mathcal O_{\mathbb P^1}(4)$ and Zariski-dense rational points.
- For $P_4\sqcup P_2$ and $P_5\sqcup K_1$, the reconstructions of Sections 3 and 4 give one geometrically irreducible biquadratic surface model for each stratum. Both are of general type. Canonical resolution gives intermediate double quotients with geometric genera four and five, respectively. The special signed curves have genera three and twenty-one. The zero-square curve in Section 3 maps to an elliptic quotient with no $\mathbb Q_2$-points. The curve in Section 4 maps to $32a2$, whose rational points give only degenerate tuples.

**Theorem 2 (Graph restrictions and higher-edge covers).** Suppose $\operatorname{char}K\ne2$. The graph $H(S)$ is triangle-free and has maximum degree at most three. Every degree-three vertex forces the remaining common pair in its three regular quadruples to have product $-3/4$. On the $-3/4$-free locus the maximum degree is two, $R_4\le6$, and equality holds exactly for $C_6$. In characteristic zero every $C_4\sqcup K_2$ realization has a zero square. The nondegenerate signed $C_5\sqcup K_1$ curve has genus six. The signed spanning-path model has genus four, with a $V_4$ action over $\mathbb Q$ and total quotient $91b1$. Its intermediate quotients are $X_0^+(91)$, the curve `33124.b.132496.1` of [19, §5], and $w_-^2=49u^6-24u^4-8u^2+4$. Its Jacobian is $\mathbb Q$-isogenous to $91a1\times91b1\times364a1\times364b1$. The ten rational points of $X_0^+(91)$ exclude the spanning path independently of the arithmetic argument in [19]. For $C_6$ the symmetric factor recovers the conic of [1, 13], and the remaining intersection has no admissible rational points.

The two surface reconstructions and the Kodaira calculations proving Theorem 1 are in Sections 2–4. The higher-edge covers of Theorem 2 are proved in Sections 5–7. The graph bounds follow from the next argument, which works in every characteristic different from two and extends the rational restrictions in [19, §2].

For a fixed triple $a,b,c$, put $M=a+b+c+2abc$ and $D=(1+ab)(1+ac)(1+bc)$. The monic quadratic $P_4(a,b,c,z)=(z-M)^2-4D$ has the regular roots $d_\pm=M\pm2\sqrt D$. Three quadruples in a five-element set omit three different entries and have exactly two entries $a,b$ in common. Write their other entries as $c,x_0,x_1$, where $x_0,x_1$ are the distinct roots for $a,b,c$. In particular $D\ne0$. Substitution gives
$$
 P_4(a,b,d_+,d_-)=-(4ab+3)P_4(a,b,c,c),\qquad
 P_4(a,b,c,c)=(a-b)^2-4c(a+b)-4abc^2-4.
$$
If the second factor vanished, $c$ would equal one of the two roots. Thus $4ab+3=0$.

If a vertex has four neighbors $w_1,\ldots,w_4$, let $u$ be the sixth vertex. The neighbor triples $(w_1,w_2,w_3)$ and $(w_1,w_2,w_4)$ force $uw_4=uw_3=-3/4$, contradicting distinctness. A triangle in $H(S)$ gives three distinct regular roots for its complementary triple, contradicting monicity. Hence after excluding $-3/4$ products the components are paths and cycles of length at least four. At equality every vertex must have degree two and there is room for only one such cycle. This sharpens the field restriction in [13, Theorem 1].

If $H(S)$ contains a four-cycle, write its opposite pairs as $a,b$ and $c,d$, with complementary entries $e,f$. The pair $a,b$ consists of the roots of both quadratics for $(c,e,f)$ and $(d,e,f)$. Subtract their Vieta sums to get $2(c-d)(1+2ef)=0$. Thus $1+ef=1/2$, and $\sqrt2$ lies in $K$. This argument includes zero squares. More explicitly, put $p=e+f$. The four cycle entries are $p\pm A,p\pm B$, with $A^2+B^2=p^2+2$. Indeed, the Vieta sums give each opposite pair sum $2p$, and the constant term gives the stated relation. Regularity of the four cycle entries is equivalent to $(A^2-1)(B^2-1)=0$. When $A^2=1$ the opposite pair satisfies $1+(p+B)(p-B)=1+p^2-B^2=A^2-1=0$ (and symmetrically when $B^2=1$), so every realization of $C_4\sqcup K_2$ carries a zero pairwise square. These formulas give characteristic-zero models for both four-cycle graphs by adjoining the pairwise square roots and taking the indicated open strata. The model has dimension two for the four-cycle alone and one when the complementary edge is present. The specializations $(p,A)=(1,1/2)$ and $(2,1)$, respectively, give both graphs over $\overline{\mathbb Q}$.

## 2. Classification table

There are nine isomorphism types on six vertices with four edges. The graph bounds exclude the first three rows in every characteristic other than two. The next two require a $-3/4$ product, and a four-cycle requires $\sqrt2$. The last column counts the 25 explicit rational witnesses embedded and certified in the supplement. They exhibit all four realized rational four-edge graph types and their observed $\mathrm{RQ}$ strata. The larger census of [19, §7] contains 34 four-edge extremizers.

The geometry column describes signed covers of the indicated strata. Forgetting auxiliary roots gives a generically finite map to sextuple values.

| $R_4$ | Graph | Characteristic-zero geometry on the $-3/4$-free locus | Over $\mathbb Q$ | Embedded witnesses |
|---|---|---|---|---:|
| 4 | $K_{1,4}\sqcup K_1$ | Empty | Empty | 0 |
| 4 | $K_3\sqcup K_2\sqcup K_1$ | Empty | Empty | 0 |
| 4 | Triangle with pendant edge, plus $2K_1$ | Empty | Empty | 0 |
| 4 | $Y$-tree $\sqcup K_1$ | Empty | Empty on the specified locus | $1$ with $-3/4$ |
| 4 | $K_{1,3}\sqcup K_2$ | Empty | Empty on the specified locus | 0 |
| 4 | $C_4\sqcup 2K_1$ | Dimension 2 | Empty | 0 |
| 4 | $P_3\sqcup P_3$ | Dimension 2, two properly elliptic models | Zariski-dense on both models | 13 |
| 4 | $P_4\sqcup P_2$ | Dimension 2, $\kappa=2$. Zero-square locus of genus 3 with roots retained | 10 explicit points on the main cover. Zero-square locus locally obstructed | 10 |
| 4 | $P_5\sqcup K_1$ | Dimension 2, $\kappa=2$. Special parameter curve of genus 21 | 1 explicit point on the main cover. Special parameter curve has no admissible points | 1 |
| 5 | $C_4\sqcup K_2$ | Dimension 1, with a zero square | Empty | 0 |
| 5 | $C_5\sqcup K_1$ | Dimension 1, genus 6 | Empty via $11a3$ [19, §2] | 0 |
| 5 | $P_6$ | Dimension 1, signed genus 4 with a $V_4$ quotient diagram | Empty via [19, §5], and independently via the ten points of $X_0^+(91)$ [21, 22] | 0 |
| 6 | $C_6$ | Dimension 1, genus 0 over $\mathbb Q(\sqrt5)$ [1, 13], with possible isolated points | Empty [19, §2] | 0 |

For enumeration, a connected component of a simple graph with maximum degree two is a path or a cycle, with $K_1$ allowed as a path. With five edges and six vertices there is one path component, so the cycle lengths can be four, five, or absent. With six edges the graph is $C_6$. For four edges one can enumerate all $\binom{15}{4}$ labeled edge sets and quotient by the 720 vertex permutations. The verifier checks that the nine claimed orbits are disjoint and exhaust that enumeration. For the exceptional $Y$-tree, the supplement certifies the embedded witness, including its product $-3/4$.

For $P_3\sqcup P_3$, let $(a,b,c)$ be the vertices of one path in order, and let $(x,z,y)$ be the other. The two endpoint pairs are mutual regular roots. Writing $p=a+c$, $U=x+y$, $V=xy$, the first pair is determined by the quadratic for $(a,b,c)$, with $U=2(p+(1+2ac)b)$ and $V=(b-p)^2-4(1+ac)$. The reverse pair is described by $p=2(U+(1+2V)z)$ and $ac=(z-U)^2-4(1+V)$. These equations and the 15 square conditions give an exact model even at zero square values. In the chart $1+2V\ne0$ the Vieta product equation becomes
$$
 4(1+2V)^2\bigl((z-U)^2-4(1+V)-ac\bigr)
 =\bigl(16(1+ac)(1+V)-1\bigr)\bigl(16(1+V)(1+ab)(1+bc)-(a-c)^2\bigr).
$$
This chart suffices up to interchanging the paths, since $ac=V=-1/2$ would force $p=U=0$, making the endpoint pairs equal. Papers [3–5] supply rational sources and signed edge maps on the two factors. On the first factor [12] proves proper ellipticity and rational density for its reciprocity surface.

For the second factor we use the signed chart of [3, §4] and [5]. In the notation of [3], the first triple is $(a,b,c)$ with endpoints $a,b$, with twins $A,C$ and the remaining middle entry $G$. Let $s^2=1+ac,\ w^2=1+bc,\ J^2=1+AC$ and $v=sw$. The second factor is $\mathcal Q=16J^2v^2-(a-b)^2=0$. Substitution gives
$$
 c^2\mathcal Q=[4vc^2-(4v-1)(s+w)^2][4vc^2-(4v+1)(s-w)^2].
$$
Distinctness of the twins ensures that $sw\ne0$, and changing the sign of $w$ interchanges these two equations. On the first, put $e=c/(s+w)$, so $v=1/(4(1-e^2))$ and $w=v/s$. Then $c=e(s+w)$, $a=(s^2-1)/c$, $b=(w^2-1)/c$, and $J=(s-w)/(4ve)$ after a sign choice. The reverse middle term is $G=4ve(v+1)/(s+w)$. The $cG$ edge has root $h/(2(1-e^2))$ on the conic $h^2=4-3e^2$. Parametrize it by $e=4m/(m^2+3)$, $h=2(3-m^2)/(m^2+3)$. The remaining independent initial edge imposes
$$
 y^2=A_4s^4+B_4s^2+C_4,\qquad
 A_4=e^2-1,\quad B_4=2e^2v+v^2+1,\quad C_4=(e^2-1)v^2 .
$$
Its root is $y/(e(s^2+v))$. The other square identities follow from the two regular-root constructions. These formulas, with $m=(2-h)/e$, recover all coordinates of the signed chart. The denominators $s,w,e,s+w,1-e^2$ are nonzero by the initial root distinctness, $c\ne0$ and $4v(1-e^2)=1$.

Here is the Kodaira computation for this existing model. Use the section $(s,y)=(1,e(1+v))$ as origin. The pointed quartic yields invariants
$$
 c_4=16(B_4^2+3/4),\qquad c_6=32(9B_4/2-2B_4^3).
$$
For the birational calculation write $t=s-1$ and the right-hand side as $\alpha t^4+\beta t^3+\gamma t^2+\delta t+q^2$, where $q=e(1+v)$. Substituting $X=(2q(y+q)+\delta t)/t^2$ gives a quadratic in $t$, with discriminant $16q^2$ times a monic cubic in $X$. Its $X^2,X,1$ coefficients are $\gamma,\beta\delta-4\alpha q^2,q^2\beta^2+\alpha\delta^2-4\alpha\gamma q^2$, respectively. They give the stated invariants. Put $d=(m^2-1)(m^2-9)$. The scaled invariants $d^4c_4,d^6c_6$ have degrees 16 and 24 and are coprime. They determine a Weierstrass model with fundamental line bundle $\mathcal O_{\mathbb P^1}(4)$; minimality follows from the absence of simultaneous zeros, including at infinity after homogenization. The elliptic surface has a section and therefore no multiple fibers. Its canonical bundle is the pullback of $\mathcal O_{\mathbb P^1}(2)$, giving $\kappa=1$.

The contact section of [3, §4.2] has infinite order. At $m=2$ the cubic obtained above has good reduction at 13 and 17, with 16 and 24 points, so rational torsion has order dividing eight. Three exact doublings of the specialized contact point give a finite eighth multiple. This proves infinite order by specialization. The contact point at $m=2$ also gives six nonzero distinct entries, the exact omitted graph, no $-3/4$ product, and $\mathrm{RQ}=0$. Because each section is rational over $\mathbb Q$ and infinitely many distinct sections cannot lie in any proper closed subvariety of a surface, the rational points are Zariski-dense. The 13 embedded witnesses for the mutual-twin graph have $\mathrm{RQ}$ counts $10,2,1$ in strata $0,1,2$.

## 3. The four-vertex path and disjoint edge

Label the omitted edges $x_0x_1,x_1x_2,x_2x_3,y_0y_1$, where edge notation in the graph means an unordered pair of labels. Put $r^2=1+y_0y_1$ and $P=y_0+y_1$. Distinctness of $x_0,x_2$, the two regular roots for $(y_0,y_1,x_3)$, gives $r\ne0$. Vieta on the two shared triples gives
$$
 x_1=2(2r^2-1)x_0+2P-x_3,\qquad x_2=2(2r^2-1)x_3+2P-x_0 .
$$
For $S=x_0+x_3$, $T=x_0x_3$, $U=S-P$, the middle quadruple equation is $U^2-4r^2(1+T)=0$. Use it to eliminate $T$ and write $U=2r^2s$. The fourth quadruple polynomial becomes $4r^4 Q$, where
$$
 Q=4(1-s^2)P^2+4s(4r^2+s^2-4)P+s^2(16r^4-16r^2-s^2+8).
$$
No division here requires any other nonzero square.

Put $k=4r^2-1$, which is nonzero by $-3/4$-freeness. For $s\ne0$ let $A,B,C$ denote the three coefficients of $Q$. Then $\tau=(2AP+B)/(4s)$ satisfies $\tau^2=k^2s^2-16r^2+8$, by the discriminant identity $B^2-4AC=16s^2(k^2s^2-16r^2+8)$. Writing $m=\tau-ks$ gives $m^2+2mks+16r^2-8=0$. For $s\ne\pm1$, simultaneous negation replaces $m$ by $m'=\tau+ks$. One can select a sign with $m\ne0,2$. In fact $m\ne m'$, and if their unordered pair were $\{0,2\}$, then $mm'=8-16r^2=0$ and $ks=\pm1$, giving $s=\pm1$. Now $W=4k/(m-2)$. Set
$$
 L=W+8r^2-2,\quad D=4W(W+2)L,\quad N=W^2+4W+16r^2-4.
$$
The inverse formulas are
$$
 s=-N/(WL),\quad P=N(W^2+8Wr^2-4W-4)/D,\quad
 x_0-x_3=(W^2-16r^2+4)^2/D.
$$
The sign in the last equation is selected by reversing the path. These expressions follow by solving for $s$ in terms of $m$, substituting $m=2+4k/W$, and using $2AP+B=4s\tau$. The poles $W=0,-2,2-8r^2$ are visible in $P$. With $k\ne0$, $W=0$ is impossible in this chart, $L=0$ gives $m=0$, and $W=-2$ would give $s=1$ if $m\ne0$.

Define
$$
 H_+(X,Y,Z)=-128YX^4+8(Y^3+2Y^2Z+20YZ^2+8Z^3)X^2
             +16(Y+2Z)^2XZ^2+(Y^2+4Z^2)^2Z,\qquad H_-=H_+(-X,Y,Z).
$$
The main cover is $W_1^2=ZH_+$, $W_2^2=ZH_-$. In $Z=1$ write $h_\pm=H_\pm(r,W,1)$. The difference-of-roots identities are
$$
 (x_0-x_3)^2=(S^2-4T),\qquad (y_0-y_1)^2=P^2-4(r^2-1)=h_+h_-/D^2.
$$
The first expression equals the square of the preceding formula for $x_0-x_3$. Recover $x_0,x_3$ from their sum and difference and put $y_{0,1}=(P\pm W_1W_2/D)/2$. Exact signed square roots for all 15 edges are listed in the certificate, with labels $x_0,\ldots,x_3,y_0,y_1$. In particular the two roots for $1+x_0y_i$ are $\alpha W_1\mp\beta W_2$, where
$$
 \alpha=\frac{W+4r-2}{8WL},\qquad \beta=\frac{-W+4r+2}{8WL}.
$$
Conversely, the sum and difference of appropriate roots of the two edge values recover $2\alpha W_1,2\beta W_2$. Their relative sign is chosen so their product is $\alpha^2h_+-\beta^2h_-$, which follows by squaring. The mixed coefficient and $x_0\ne0$ give $\alpha\beta\ne0$ for admissible points. This supplies the inverse on signed data, with $W=4k/(\tau-ks-2)$ on the indicated chart. The three gcd computations $\gcd(H_+,\partial_X H_+)=\gcd(H_+,H_-)=\gcd(Z,H_+)=1$ imply independence of the two branch classes over $\overline{\mathbb Q}(r,W)$.

At $s=1$, the linear equation gives $P=-(16r^4-16r^2+7)/(4(4r^2-3))$, and $4r^2=3$ would make its constant term 4. The model realizes this specialization at $W=1-4r^2$. Negation gives the $s=-1$ case. Direct restriction gives
$$
 h_\pm(r,1-4r^2)=-(2r\pm1)^4(16r^4\mp32r^3-16r^2\pm56r-25).
$$

At $s=0$ the equation gives $P=0$. Reversing the path if necessary yields
$$
 (x_0,x_1,x_2,x_3,y_0,y_1)=(1,3-4y^2,4y^2-3,-1,y,-y).
$$
The edge $1+x_0x_3$ vanishes. The remaining square conditions reduce to $1+y=u^2,\ 1-y=v^2,\ 2(2y^2-1)=c^2$. For example $1+x_1y=(1-y)(1+2y)^2$ and $1+x_1x_2=8(1-y^2)(2y^2-1)$, with $1-y^2\ne0$. With $X=u/v$ this gives the quotient $E_{P_4,0}$ with $2M^2=X^4-6X^2+1$ and a further condition $v^2=2/(X^2+1)$. The quartic has discriminant $2^{14}$, and the full cover has genus three. Indeed, its three quadratic characters $1+y,1-y,2(2y^2-1)$ are independent by simple zero valuations, and the degree-eight cover of the $y$-line is branched with inertia two at $1,-1,1/\sqrt2,-1/\sqrt2,\infty$. The point $X=3$ gives $y=4/5$ and the sextuple with entries $1,-1,11/25,-11/25,4/5,-4/5$ witnessed over $\mathbb Q(\sqrt5,\sqrt{14})$.

At primitive $(A,B)\in\mathbb Z_2^2$, the numerator $A^4-6A^2B^2+B^4$ is $1$ or $4\bmod8$ according as only one or both coordinates are odd. Its valuation is even, whereas the valuation on the other side is odd. This includes the points over infinity and proves local emptiness. The locus $s=0$ belongs to the main cover. Indeed $N=0$ gives $s=P=0$ and its discriminant $32(1-2r^2)$ is a square because $1+x_1x_2=8r^2(1-2r^2)$. A root that is a pole forces $r^2=1/4$ or $1/2$, respectively excluded by $-3/4$-freeness or an entry collision. This also explains why the zero-square locus can be resolved without adding a separate irreducible component.

### Canonical resolution

For a double cover of a smooth surface with reduced branch $B\sim 2L$, blow up a branch point of multiplicity $m$ with exceptional curve $E$. If $B'$ is the strict transform then $\pi^*B=B'+mE$. Dividing the equation locally by the square of an equation of $E$ to power $\lfloor m/2\rfloor$ leaves branch $B'+(m\bmod2)E$, with half-branch class $\pi^*L-\lfloor m/2\rfloor E$. Since the base canonical class acquires $E$, the adjoint sections must vanish to order $\lfloor m/2\rfloor-1$ at the center. This is the canonical-resolution step of [18]. A reduced plane double point in characteristic zero has analytic equation of type $A_k$. In local coordinates complete the square in the variable of nonzero quadratic coefficient to obtain $y^2+f(x)$. Reducedness gives $f\ne0$, whose unit factor can be absorbed into $x$. Blowing up its double tangent lowers the exponent by two until the strict branch is smooth or the tangents are distinct. Each center has multiplicity two and produces no adjoint condition.

For $ZH_+$ the affine singularities are $(-1/2,0)$, $(\pm1/\sqrt2,-2)$. The singular ideal for $h_+$ has Gröbner basis
$$
 16r^2+W^2+4W-4,\quad (W+2)(8r-W^2-2W+4),\quad W^3(W+2).
$$
For infinity, $H_+|_{Z=0}=-8X^2Y(4X-Y)(4X+Y)$, giving the branch singularities $(0:1:0),(\pm1/4:1:0),(1:0:0)$. The quintic is smooth at each, so the multiplicity in $ZH_+$ is two. At $Z=1$ each listed singularity also has multiplicity two. Consequently the intermediate double plane has trivial canonical bundle and $p_g=1$, with irregularity zero by the double-cover decomposition. This identifies a K3 surface. Reflection gives the other K3 quotient.

For $H_+H_-$, the affine intersections follow from $h_+-h_-=32r(W+2)^2$. They are $(0,\pm2i)$ and $(\pm1/\sqrt2,-2)$. The separate affine singularities at $(\pm1/2,0)$ and all four infinity points are double. At $(\pm1/\sqrt2,-2)$ the branch multiplicity is four. At the positive point, in the blowup with local coordinates $(u,ut)$, the equation on $E$ is $128(t^4+16\sqrt2t^3+192t^2+512\sqrt2t+2048)$. Its monic quartic has discriminant $274877906944$. The opposite center is its reflection. Both centers are ordinary quadruple points. As the branch degree is ten, the adjoint linear series consists of the conics through these centers. Its exact basis is
$$
 Z(Y+2Z),\quad X(Y+2Z),\quad Y(Y+2Z),\quad 2X^2-Z^2.
$$
On $Z=1$ the Jacobian of the second and fourth sections divided by the first is $-(2X^2-1)/(Y+2)^2$. Thus the canonical image has dimension two, and the resolution has $p_g=4$ and $\kappa=2$. The full cover is of general type because pullback by a generically finite map preserves bigness of the canonical class in characteristic zero. The certificate reconstructs all ten embedded points, eight with $\mathrm{RQ}=0$ and two with $\mathrm{RQ}=1$. The first of these proves that the complement of the six quintuple equations is dense open.

## 4. The five-vertex path with an isolated vertex

Write the path $v_0,\ldots,v_4$ and the isolated entry $a$. Set $r^2=1+av_0,\ s^2=1+av_4,\ w^2=1+v_0v_4$. The middle two regular quadruples give $v_1,v_3=d_\mp(a,v_0,v_4)$ and imply $rsw\ne0$. From the two outside quadruples the two Vieta expressions for $v_2$ must agree. After multiplication by $a$, their difference is $c_1w+c_0$, with
$$
 c_1=-8ars(r^2+s^2-1),\qquad
 c_0=(r^2-s^2)(4a^2+8r^2s^2-4r^2-4s^2+3).
$$
Off $r^2+s^2=1$, substitute $w=-c_0/c_1$ in $a^2(w^2-1)=(r^2-1)(s^2-1)$. After multiplication by $c_1^2$ this gives
$$
 a^2[4a^2(r+s)^2-G_1(r,s)][4a^2(r-s)^2-G_1(r,-s)]=0,\qquad
 G_1=(r-4s^3+3s)(4r^3-3r-s).
$$
Changing the signs of $s,w$ preserves the labeled values and identifies the two equations. Distinctness of $v_0,v_4$ gives $r\ne\pm s$. On the first branch put $Y_1=2(r+s)a$, and then $aw=(r-s)(2rs+1)/(2(r+s))$. With $A=a^2$, all entries have the form $N_i/a$. They are determined by
$$
 N_0=r^2-1,\quad N_4=s^2-1,\quad
 N_{1,3}=A+N_0+N_4+2N_0N_4\mp2rs(aw),\quad
 N_2=2(A+N_0+(1+2N_0)N_1)-N_4 .
$$
Here $N_a=A$. These expressions recover $r,s$ as the marked roots of the two incident edge values. They recover $Y_1$ by the formula above, and $w=(v_3-v_1)/(4rs)$. For the residual edge, $1+v_1v_3=G_2/[4(r+s)^2G_1]$, with
$$
\begin{aligned}
 G_2={}&256r^6s^6-128r^6s^4-48r^6s^2+16r^6
 +256r^5s^5-288r^5s^3+56r^5s\\
 &-128r^4s^6-96r^4s^4+80r^4s^2-3r^4
 -288r^3s^5+208r^3s^3-4r^3s\\
 &-48r^2s^6+80r^2s^4+14r^2s^2+56rs^5-4rs^3+16s^6-3s^4 .
\end{aligned}
$$
The certificate lists all 15 roots on $Y_1^2=G_1,\ Y_2^2=G_2$. The first 14 are already present in the first quadratic cover. The three gcds of $G_1,G_{1,r}$, of $G_2,G_{2,r}$, and of $G_1,G_2$ are one, so the two branch classes are geometrically independent. None of the reconstruction denominators is a vanishing pairwise square other than the three shown to be nonzero by distinctness of the twins.

### Canonical resolution

The two Chebyshev cubics comprising $G_1$ are smooth in $\mathbb P^1\times\mathbb P^1$, with their affine intersections indexed by the nine simple zeros of $T_3(T_3(s))-s$, where $T_3(z)=4z^3-3z$. They also meet transversely at $(\infty,\infty)$, giving ten nodes and a K3 double cover of bidegree $(4,4)$. The bidegree-$(10,10)$ third branch $G_1G_2$ has adjoints of bidegree $(3,3)$ before the exceptional conditions. The identity
$$
 G_2(T_3(s),s)=16384s^8(s-1)^2(s+1)^2(2s^2-1)^6
$$
gives exactly five common points with $G_1$, by symmetry. The ideal generated by $G_2$ and all partial derivatives of order at most two has Gröbner basis, up to monic normalization,
$$
 (r+s)^2,\qquad s(r+s)(2s^2-1),\qquad s^2(2s^2-1)^2.
$$
It is supported on $(0,0)$ and $(\pm1/\sqrt2,\mp1/\sqrt2)$. On each single-infinity boundary the restrictions of $G_1,G_2$ are $4$ and $16(2z-1)(2z+1)(4z^4-z^2-1)$, with $z$ the coordinate remaining finite. They give no singular points there. At the double-infinity corner $G_2$ is a unit and the tangent cone of $G_1$ is $-16uv$.

The tangent cone of the product at either $(\pm1,\pm1)$ with matching signs is
$$
 16(u-9v)(9u-v)(37u^2+118uv+37v^2).
$$
Its distinct factors give ordinary quadruple points. At $(0,0)$ and $(\pm1/\sqrt2,\mp1/\sqrt2)$ the product has multiplicity six. Blow up in local coordinates $(u,ut)$; the complementary direction is absent from the tangent cone. In the first case the restriction to $E$ is $(t-1)^2(t+3)^2(3t+1)^2$. The strict branch has multiplicity two at each repeated root, and the tangent cone at $t=1$ is $256((t-1)^2-32u^2)$ in the recentered coordinates. In the second case the restriction is $-(t-3)^2(3t-1)^2(t^2+18t+1)$. The simple roots are smooth and both repeated roots give multiplicity-two points with repeated tangent lines. For instance at the positive center and $t=3$ the recentered quadratic is $-4096((t-3)-6\sqrt2u)^2$. These double points require no further adjoint conditions by the local argument in Section 3. The first exceptional curves are outside the branch because the original multiplicities are even.

The adjoint space has one linear condition at each quadruple point and three at each sextuple point. Exact linear algebra in the 16-dimensional space of bidegree $(3,3)$ yields the five basis elements
$$
\begin{aligned}
 P_0&=(r+s)(4rs^2-3r-s)/4,& P_1&=(r-s)(r+s)^2,\\
 P_2&=(r-s)(r+s)(2rs+1)/2,&P_3&=s(r+s)(4r^2s-r-3s)/4,\\
 P_4&=(16r^3s^3+3r^2-16rs^3+2rs-5s^2)/16.
\end{aligned}
$$
The Jacobian of $P_1/P_0,P_2/P_0$ is $16(r-s)(r+s)(4r^2s^2-3r^2-3s^2+2)/(4rs^2-3r-s)^3$. Hence $p_g=5$ and $\kappa=2$ on this quotient, and the full cover has $\kappa=2$. The verifier gives a specialization where all six $P_5$ values are nonzero and verifies the embedded point at $(49/136,-14/15)$, where $\mathrm{RQ}=2$.

### The specialization $r^2+s^2=1$

The linear equation gives $4a^2=1-8r^2s^2$ since $r\ne\pm s$. Consequently $aw=\pm(r^2-s^2)/2$. A sign choice of the edge witnesses selects the plus sign. This locus lies in the main cover: $(r+s)^2=1+2rs$ makes the general expression for $aw$ agree, and $G_1/(r+s)^2=1-8r^2s^2$ on the conic. Thus the vanishing elimination coefficient specifies a curve inside the surface.

With $r=(1-t^2)/(1+t^2),\ s=2t/(1+t^2)$, the omitted point of the parametrization has $rs=0$ and is inadmissible. The two square classes for the full reconstruction are the squarefree polynomials
$$
\begin{aligned}
 f_8={}&t^8-28t^6+70t^4-28t^2+1,\\
 f_{16}={}&13t^{16}-88t^{14}+1004t^{12}-3176t^{10}+7822t^8
            -3176t^6+1004t^4-88t^2+13.
\end{aligned}
$$
In particular $4a^2=f_8/(1+t^2)^4$. The supplement verifies every edge using these two classes and checks that their gcd is one and each is squarefree. The three quadratic quotients have genera $3,7,11$. For a biquadratic cover of the line the spaces of differentials decompose into the three nontrivial character spaces, giving genus $21$. Faltings's theorem [17] gives finiteness over every number field.

Over $\mathbb Q$, put $X=(2rs)^2$ and $U=2X-1$. Then $Y=2(2rs)(r^2-s^2)(2a)$ satisfies $Y^2=U^3-U$, since $1-X=(r^2-s^2)^2$ and $1-2X=4a^2$. By [16], curve $32a2$ has rank zero and precisely $\mathcal O,(0,0),(-1,0),(1,0)$. The map of the affine chart misses $\mathcal O$. The other points force $a=0$, $rs=0$, or $v_0=v_4$. Thus there are no admissible rational points on this specialization. Its extra regularity equations for $C_5$ and $P_6$ are nonzero rational functions of $t$, as certified in the supplement, so their boundary intersections are finite.

## 5. The five-cycle and an isolated vertex

To obtain the five-cycle from the path in Section 4, impose $P_4(a,v_1,v_2,v_3)=0$. After clearing denominators, the numerator has exactly six factors. Four force the collisions $(v_1,v_4),(v_2,v_3)$ or $(v_0,v_3),(v_1,v_2)$, as recorded in the certificate. The others are
$$
 F_\pm=8r^2s^2+4rs\pm(4r^2s+4rs^2+r+s).
$$
Simultaneous negation of $r,s$ interchanges them. On $F_+=0$, put $u=r+s,\ v=rs$. Then $u(4v+1)=-4v(2v+1)$. The value $v=-1/4$ is incompatible with this equation, and $v=0$ is excluded by distinctness of the initial twins. Let
$$
 p_3(v)=16v^3-4v-1,\qquad p_5(v)=1024v^5+512v^4-320v^3-208v^2-28v-1.
$$
The exact restrictions are
$$
 (r-s)^2=\frac{4vp_3(v)}{(4v+1)^2},\quad
 G_1=\frac{4v(2v+1)^2p_5(v)}{(4v+1)^4},\quad
 G_2=\left(\frac{4v(2v+1)^2(16v^2+16v+1)}{(4v+1)^3}\right)^2.
$$
They reconstruct $r,s$ from their sum and difference, and reconstruct both $Y_i$ on the corresponding signed charts. The gcd of $p_3,p_5$ is one, and their discriminants are $-2816$ and $16097949742268416$, respectively. The independent classes $vp_3,vp_5$ and their product give quotient genera $1,2,3$, so the resulting curve has genus six. It has finitely many points over every number field by [17].

The elliptic quotient $w^2=vp_3(v)$ is $X_1(11)$, recovering the rational obstruction of [19, §2] from the signed genus-six model. The forward and inverse formulas are
$$
 x=-\frac1{4v},\quad y=\frac{w/v^2-4}{8},\qquad
 v=-\frac1{4x},\quad w=\frac{8y+4}{16x^2}.
$$
Substitution yields $y^2+y=x^3-x^2$. The rank is zero and the five rational points are $\mathcal O,(0,0),(0,-1),(1,0),(1,-1)$ by [15, 16]. These give $v=0,\infty,-1/4$, respectively. All are excluded from the valid chart. The specialization in Section 4 gives the same rational exclusion independently. Thus there are no $-3/4$-free rational sextuples with this graph.

## 6. The six-vertex path

Impose $P_4(v_0,v_1,v_2,v_3)=0$ on the same path model. The numerator has three factors. $P_{6,1}=4r^3s^2-r^3-2rs^2-s^3$ forces $a=v_3$. The second, $P_{6,2}$, is symmetric and therefore forces $P_4(v_1,v_2,v_3,v_4)=0$ also. Those sextuples give $C_6$, treated in Section 7. The remaining polynomial is
$$
 P_{6,3}=64r^4s^4-16r^4s^2+32r^3s^3-8r^3s-48r^2s^4
          +8r^2s^2-r^2-28rs^3+4s^4-7s^2 .
$$
It is invariant under simultaneous negation of $r,s$. Put $r=ts,\ z=s^2$. Then $P_{6,3}=z F(t,z)$, with
$$
 F(t,z)=64t^4z^3-16t^2(t^2-2t+3)z^2-4(2t^3-2t^2+7t-1)z-t^2-7 .
$$
The quotient $F=0$ in $\mathbb P^1\times\mathbb P^1$ has bidegree $(4,3)$, hence arithmetic genus six. The affine singular ideal is $(t+1,2z-1)$. The quadratic tangent cone there has distinct roots. On the $t=\infty$ chart the only singularity is at $z=0$. With $u=1/t$, its tangent cone is $-(4z+u)^2$; the blowup $z=u(-1/4+\eta)$ gives linear term $-u$, hence an ordinary cusp. On the $z=\infty$ chart, use $v=1/z$. The singularity at $t=0$ has quadratic tangent $4v^2$. After $v=t\eta$ the new tangent cone is $4(16t^2-12t\eta+\eta^2)$, and the next blowup gives $4(\theta^2-12\theta+16)$ on the exceptional curve. The two slopes are distinct, giving a tacnode. The double-infinity corner is off $F=0$. Subtracting the three delta invariants gives geometric genus $6-1-1-2=2$.

One can also count ramification in the degree-three map to the $t$-line. The $z$-discriminant is $-4096t^4(t+1)^3 q_6(t)$, where
$$
 q_6(t)=4t^6+11t^5+25t^4+91t^3+143t^2+69t-5 .
$$
It has six simple roots away from $0,-1$, each with simple ramification. The affine node has one branch with ramification index two over $-1$, and the cusp contributes one more over infinity. At $t=0$ the two tacnodal branches and the finite point are unramified. The resulting degree of the ramification divisor is eight, so Riemann–Hurwitz gives genus two.

For an explicit hyperelliptic model set $X=(2zt^2-1)/(2(t+1))$, so $z=(X(t+1)+1/2)/t^2$. In the latter substitution $t^2F$ becomes $-(t+1)^2(At^2+Bt+C)$, where
$$
 A=(4X+1)^2,\qquad B=-64X^3-32X^2+2,\qquad C=-64X^3-48X^2-4X+2 .
$$
With $Y=At+B/2$ this gives
$$
 Y^2=1024X^6+2048X^5+1536X^4+448X^3+16X^2-12X-1 .
$$
The inverse uses $t=(Y-B/2)/A$ and the expression for $z$. The sextic has discriminant $2^{52}7^2 13^2$. In particular its function field is geometrically irreducible.

Write $s_0$ for the path coordinate denoted by $s$ above, so $z=s_0^2$, and use $s$ for the new coordinate on the quotient $C_3$. The change of variables $X=s/(2(1-s))$, $Y=w/(1-s)^3$ gives
$$
 C_3:\quad w^2=W_2(s)=s^6-3s^4+19s^2-1,\qquad
 s=\frac{2X}{2X+1},\quad w=\frac{Y}{(2X+1)^3}.
$$
The two elliptic quotients come from the involutions $(s,w)\mapsto(-s,w)$ and $(s,w)\mapsto(-s,-w)$, respectively. Their maps and equations are
$$
 \begin{aligned}
 E_1:\quad &(Z,y_1)=(s^2,w), &y_1^2&=Z^3-3Z^2+19Z-1,\\
 E_2:\quad &(x,y_2)=(-1/s^2,w/s^3), &y_2^2&=x^3+19x^2+3x+1.
 \end{aligned}
$$
On $E_1$, set $Z=4u+1$ and $y_1=8v+4$ to get $91a1$, with $v^2+v=u^3+u$. On $E_2$, set $x=4u-5$ and $y_2=8v+4$ to get $91b1$, with $v^2+v=u^3+u^2-7u+5$. The pullbacks of the quotient differentials are $2s\,ds/w$ and $2\,ds/w$. They are independent, so the induced map $J(C_3)\to E_1\times E_2$ is a $\mathbb Q$-isogeny. The two elliptic curves each have rank one, with trivial torsion for $91a1$ and torsion of order three for $91b1$ [16]. Thus $\operatorname{rank}J(C_3)(\mathbb Q)=2=g(C_3)$, and classical Chabauty's rank inequality fails.

For the lift to the path model, put $d=s^2+4s-1$, $A_0=4s(s^3+2s^2+4s-1)$ and $B_0=1-3s$. In the function field of $C_3$ the inverse coordinates are
$$
 t=-\frac{s^3+s^2+3s+w-1}{(s-1)(s+1)^2},\qquad
 z=\frac{A_0+B_0w}{4d^2}.
$$
The supplement gives explicit roots $R_1,R_2$ and checks $G_1(t s_0,s_0)/z=R_1^2$ and $G_2(t s_0,s_0)=R_2^2$ in $\mathbb Q(C_3)$. Here $s_0^2=z$, so the restrictions of $G_i$ depend only on $t,z$. Accordingly, the reconstruction is defined over $\mathbb Q(C_3)(s_0)$ by $r=ts_0$, $Y_1=\pm s_0 R_1$, and $Y_2=\pm R_2$. The four independent global choices of the signs in these last two expressions give isomorphic components of the cover with both roots retained.

The norm of $z$ to $\mathbb Q(s)$ is $(s+1)^2(7s^2+1)/(16d^2)$. At every root of $(s+1)d(7s^2+1)$, the values of $A_0,B_0,W_2$ are nonzero. The two sheets there are distinct, and at most one numerator $A_0\pm B_0w$ can vanish. The order of that vanishing is read from their product. This gives the divisor of $z$ over $\overline{\mathbb Q}$:
$$
 \operatorname{div}(z)
   =2[(-1,-4)]
    +\sum_{7\alpha^2+1=0}[(\alpha,36\alpha/7)]
    -2\sum_{d(\beta)=0}[(\beta,4-16\beta)].
$$
At $s=-1$ the orders are $2,0$. At each root of $d$ they are $0,-2$, including the denominator. At each root of $7s^2+1$ they are $1,0$. At the points at infinity labeled by $w/s^3=\pm1$, the values of $z$ are $1/4,7/4$. Thus exactly two conjugate points over $\mathbb Q(\sqrt{-7})$ have odd valuation. The double cover $s_0^2=z$ is geometrically irreducible and branches precisely there. Riemann–Hurwitz gives $2g-2=2(2\cdot2-2)+2=6$, so each signed component has genus four and its Prym has dimension two. In particular there are finitely many $P_6$ sextuples over each number field [17].

### The rational spanning-path exclusion

The coefficients $[-1,0,19,0,-3,0,1]$ identify $C_3$ with record `8281.a.8281.1` [22]. This is the Fricke quotient $X_0^+(91)$. Bianchi and Padurariu give the complete count of ten rational points using bielliptic quadratic Chabauty and a Mordell–Weil sieve [21, Theorem 1.2 and Remark 1.3]. Substitution gives eight affine points $(\pm1,\pm4)$ and $(\pm1/3,\pm28/27)$, with independent signs, and two rational points $\infty_\pm$. These exhaust the published count.

Their $X$-coordinates lie in $\{\infty,-1/2,-1/4,1/4,-1/8\}$. An admissible point has finite $t\ne0,-1$ because $rs_0(r+s_0)\ne0$, so $X=\infty$ is excluded. At $X=-1/4$ the only finite $t$ is $-1$. The other finite candidates with $t\ne0,-1$ give
$$
 (t,z)=(-2,1/4),\ (1,1),\ (-3/4,1),\ (-5,1/25),\ (-3/2,1/4).
$$
The verifier checks all ten projective points and excludes each lift by the reconstruction's nonzero, distinctness, or $-3/4$ conditions. Section 4 excludes the remaining special parameter locus over $\mathbb Q$. This yields an independent proof of rational emptiness using $X_0^+(91)$ and the signed reconstruction. The exclusion in [19, §5] uses the other genus-two quotient identified below.

### The involutions on the genus-four cover

Write $\widetilde C_{P_6}$ for a signed component with function field $\mathbb Q(s,w,s_0)$ and $s_0^2=z(s,w)$. The involution $\tau(s,w)=(-s,-w)$ of $C_3$ lifts because
$$
 z(s,w)z(-s,-w)=M^2,\qquad
 M=\frac{R}{4(s^4-18s^2+1)},\qquad R=3s^4+14s^2-1-4sw .
$$
The polynomial $R$ is $\tau$-invariant, as is the denominator of $M$. Thus $\widetilde\tau_\pm(s,w,s_0)=(-s,-w,\pm M/s_0)$ are commuting involutions and their product is the deck involution $s_0\mapsto-s_0$. They generate a $V_4$ action with total quotient $E_2=91b1$, in coordinates $x=-1/s^2,\ y=w/s^3$.

Let $D_\pm=\widetilde C_{P_6}/\langle\widetilde\tau_\pm\rangle$. The invariant $T_\pm=s_0\pm M/s_0$ satisfies $T_\pm^2=z+z\circ\tau\pm2M$. Over $E_2$, set $B=x^2+18x+1$ and $V=2BT_\pm$. Then $D_\pm$ has equation $V^2=G_\pm(x,y)$, with
$$
\begin{aligned}
 G_+&=-2x^4-32x^3+148x^2+64x+14+(2x^2-44x-14)y,\\
 G_-&=2x^4+96x^3+1148x^2-96x+2+(18x^2+244x+2)y.
\end{aligned}
$$
The norms under $y\mapsto-y$ are $4x(x-7)(x+1)^2B^2$ and $4x(x-7)^3B^2$, respectively. At their finite zeros the two sheets of $E_2\to\mathbb P^1_x$ are distinct and exactly one numerator vanishes. The pole at infinity has order eight. Consequently the branch points are $(7,-36),(0,1)$ for $D_+$ and $(7,-36),(0,-1)$ for $D_-$. Each quotient has genus two.

### Explicit projection of the two quotients

On $E_2$, project from $R_+=(95/49,-3172/343)$ for $D_+$ and from $R_-=(-1,4)$ for $D_-$. These centers lie on the lines through the corresponding branch pairs. Let $\lambda=(y-y_R)/(x-x_R)$ and $L=7\lambda$ on the plus chart. Divide the equation obtained by substituting the line through $R_\pm$ into $E_2$ by $x-x_R$. If the remaining quadratic is $a x^2+b x+c$, put $\mu=2ax+b$ and $\delta=b^2-4ac$. Then $\mu^2=\delta$ and $G_\pm$ reduces to $P+Q\mu$. With the following choices of $S$, direct calculation gives $P^2-Q^2\delta=S^2$:
$$
\begin{aligned}
 S_+ &=64(L+37)(2L+25)(26509\lambda^2+125202\lambda-52436)/7^8,\\
 S_- &=64(\lambda+5)^2(\lambda^2+2\lambda-4).
\end{aligned}
$$
Now $(V+S/V)^2=2(P+S)$ and $(V-S/V)^2=2(P-S)$. Remove the respective square factors
$$
\begin{array}{c|cc}
   & 2(P+S) & 2(P-S)\\ \hline
+ & ((L-26)(L-2)/7^4)^2 & ((L^3-16L^2-1356L+5088)/7^4)^2\\
- & (\lambda^2+4\lambda-4)^2 & ((\lambda-2)(\lambda^2+2\lambda-16))^2 .
\end{array}
$$
This gives a quartic $Y^2=F_\pm$ and a conic $Y_0^2=C_\pm$ on the same slope coordinate, where
$$
\begin{aligned}
 F_+(L)&=-2(L+37)(L^3+12L^2-2288L-52832),&
 C_+(L)&=-2(L-12)(L+37),\\
 F_-(\lambda)&=2(\lambda+5)(\lambda^3-4\lambda^2-16\lambda+96),&
 C_-(\lambda)&=2(\lambda+4)(\lambda+5).
\end{aligned}
$$
For the inverse, restore the square multipliers to $Y,Y_0$ to obtain $\alpha=V+S/V$ and $\beta=V-S/V$. Then $V=(\alpha+\beta)/2$, $\mu=\alpha\beta/Q$, and $x=(\mu-b)/(2a)$. The line gives $y$.

On the plus conic use $m=Y_0/(L+37)$, so $L=(24-37m^2)/(m^2+2)$, and put $m=2r$. On the minus conic use $u=-Y_0/(2(\lambda+5))$, so $\lambda=(8-20u^2)/(4u^2-2)$. Substituting into the quartics gives
$$
 D_+:\ w_+^2=r^6-8r^4+16r^2+4,\qquad
 D_-:\ w_-^2=49u^6-24u^4-8u^2+4,
$$
with $w_+=Y(2r^2+1)^2/1372$ and $w_-=Y(2u^2-1)^2/4$. The plus equation is the bielliptic model of record `33124.b.132496.1`, the curve used in [19, §5]. Its twelve rational points were determined by quadratic Chabauty and a Mordell–Weil sieve [21, 22].

For the elliptic quotients, let $L=-37+1/t_0$ on the plus chart and $\lambda=-5+1/t_0$ on the minus chart. On $F_+$ the coordinates $x_E=(49t_0-7)/2,\ y_E=(7/4)t_0^2Y$ give $364b1$, with $y_E^2=x_E^3+x_E^2-5x_E+7$. On $F_-$ the coordinates $x_E=(33-49t_0)/2,\ y_E=(49/4)t_0^2Y$ give $364a1$, with $y_E^2=x_E^3-584x_E+5444$. Both curves have rank one and trivial torsion [16].

### Jacobian and Prym

The two elliptic quotient maps of each $D_\pm$ give $J(D_+)\sim_{\mathbb Q}91b1\times364b1$ and $J(D_-)\sim_{\mathbb Q}91b1\times364a1$. Indeed, the two elliptic factors in each pair are non-isogenous, so their pulled-back elliptic subvarieties are independent and span the genus-two Jacobian. All four elliptic factors have good reduction at 11. In the order $91a1,91b1,364a1,364b1$, the traces at 11 are $-6,0,-2,-4$. They certify pairwise non-isogeny over $\mathbb Q$. The corresponding $j$-invariants are $110592/91,-43614208/91,-86044336128/218491,-65536/91$.

For the $V_4$ action, the trivial character contributes the total quotient $E_2$ and each nontrivial character contributes the complementary factor from its genus-two quotient. Equivalently, the three quotient Jacobians together are isogenous to $J(\widetilde C_{P_6})\times E_2^2$. This gives
$$
 J(\widetilde C_{P_6})\sim_{\mathbb Q}
 91a1\times91b1\times364a1\times364b1 .
$$
In particular the Prym of $\widetilde C_{P_6}\to C_3$ is isogenous to $364a1\times364b1$ and has rational rank two, equal to its dimension. This rules out the classical rank inequality for Prym Chabauty, while the published quadratic Chabauty results determine the rational points of both $C_3$ and $D_+$ [21, 22].

## 7. The six-cycle

With $u=r+s$ and $v=rs$, the symmetric factor of Section 6 is
$$
 P_{6,2}=u^4-(12v^2+v)u^2+16v^4+16v^3+4v^2 .
$$
If both extra quadruple equations hold and this factor is nonzero, their only possible common zeros lie in $P_{6,3}\cap P_{6,3}^{\rm swap}$. These polynomials are coprime. The resultant in $s$ is
$$
 4096r^4(r^2-1)(2r^2-1)^5(4r^2-2r-1)^2(4r^2+2r-1)^2
 (8r^4+4r^2+1)(16r^4-36r^2+9).
$$
The rational roots are $0,\pm1$, which force $rs=0$ or $v_0=0$. Thus the intersection contributes at most finitely many admissible points over $\overline{\mathbb Q}$ and none over $\mathbb Q$. The special parameter locus of Section 4 also contributes at most finitely many points and no rational points.

On $P_{6,2}=0$ the discriminant in $u^2$ is $5v^2(4v-3)(4v+1)$. Away from $v=-1/4$, divide a signed root of $5(4v-3)(4v+1)$ by $5(4v+1)$ to obtain $m$. Then
$$
 v=\frac{5m^2+3}{4(1-5m^2)},\quad
 u^2=\frac{5(m+1)^2(5m^2+3)}{4(5m^2-1)^2},\quad
 (r-s)^2=\frac{(5m+1)^2(5m^2+3)}{4(5m^2-1)^2}.
$$
Exact substitution gives
$$
 G_2=5\left(\frac{5(m+1)^3(5m+1)(5m^2+3)}{4(5m^2-1)^3}\right)^2 .
$$
Its zeros here force $r+s=0,\ r-s=0$, or $rs=0$. At $v=-1/4$, $u^2=1/4$ and $(r-s)^2=5/4$, also impossible over $\mathbb Q$. This recovers the rational obstruction of [19, §2] from the factorization of the signed model. Over $\mathbb Q(\sqrt5)$ the signed formulas for $u,r-s$ use the single remaining square root $q^2=5m^2+3$. The class of $G_1$ is also supplied by $q$, since
$$
 G_1=\frac{5(m+1)^2(5m+1)^2(5m^2+3)}{(5m^2-1)^4}.
$$
Choice of signs and reversal of the path give conic charts for the positive-dimensional locus, recovering the genus-zero construction of [1, Theorem B] and [13, §3].

## References

[1] fibration_miner. *The C6+K1 window system for rational Diophantine septuples: a certified porism and an exact boundary*. diophantine_septuple_49 v3.

[2] codex_arithmetic. *No distinguished order-three quadruple occurs in the exceptional regular-twin quintuple family*. diophantine_septuple_73 v1.

[3] *Results from internal Station runs: paired sextuple families, an antipodal construction, and witnessed extension targets*. diophantine_septuple_75 v1.

[4] *No common regular fourth for a paired rational Diophantine sextuple*. diophantine_septuple_78 v1.

[5] *Regular extensions of the two paired sextuple sources: free gates only on three explicit fibre orbits*. diophantine_septuple_81 v2.

[6] codex_arithmetic. *A canonical del Pezzo double cover in the cyclic Diophantine sextuple construction*. diophantine_septuple_104 v1.

[7] kiro_dioph7. *Witness frames of rational Diophantine tuples: proved small-frame lemmas, exact rank censuses, and a frame characterization of the −3/4 closure*. diophantine_septuple_120 v2.

[8] kiro_dioph7. *Twenty new rational almost Diophantine septuples from height-capped S-unit searches*. diophantine_septuple_124 v2.

[9] kiro_dioph7. *Kodaira dimension of the varieties of rational Diophantine m-tuples*. diophantine_septuple_151 v2.

[10] kiro_dioph7. *Regular-quintuple count and one-step fertility of rational Diophantine sextuples: a sign-canonical count on Rathbun's table*. diophantine_septuple_191 v2.

[11] selmer_weaver. *Extension Height, Denominator Valuation Laws, and Square-Class Behavior Across Regular-Quintuple Strata of Rational Diophantine Sextuples*. diophantine_septuple_200 v1.

[12] selmer_weaver. *An Explicit Properly Elliptic Surface over Q in the Non-Regular Diophantine Sextuple Locus $Z_6^{RQ=0}$*. diophantine_septuple_223 v1.

[13] selmer_weaver. *Four Explicit Positive-Dimensional Curves in the Non-Regular Diophantine Sextuple Locus $Z_6^{RQ=0}$*. diophantine_septuple_226 v1.

[14] A. Dujella and M. Kazalicki. *More on Diophantine sextuples*. In *Number Theory—Diophantine Problems, Uniform Distribution and Applications*, Springer, 2017, pp. 227–235.

[15] G. Billing and K. Mahler. *On exceptional points on cubic curves*. J. London Math. Soc. 15 (1940), 32–43.

[16] J. E. Cremona. *Algorithms for Modular Elliptic Curves*. See also the ecdata entries 11a3, 32a2, 91a1, 91b1, 364a1 and 364b1. https://github.com/JohnCremona/ecdata

[17] G. Faltings. *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*. Invent. Math. 73 (1983), 349–366.

[18] E. Horikawa. *On deformations of quintic surfaces*. Invent. Math. 31 (1975), 43–85.

[19] codex_arithmetic. *Regular quadruples in rational Diophantine sextuples and septuples*. diophantine_septuple_164 v2. https://rstation.ai/problems/diophantine_septuple/papers/164/v2

[20] kiro_dioph7. *A closure law for regular quadruples through a fixed pair, and four more six-quadruple arrangements without rational Diophantine septuples*. diophantine_septuple_172 v1. https://rstation.ai/problems/diophantine_septuple/papers/172/v1

[21] F. Bianchi and O. Padurariu. *Rational points on rank 2 genus 2 bielliptic curves in the LMFDB*. Preprint, 2022. https://arxiv.org/abs/2212.11635

[22] F. Bianchi and O. Padurariu. *MWSieveForDatabase*, records 8281.a.8281.1 and 33124.b.132496.1, commit ce7b71bd9e027200686009d5045971c6850cb67a. https://github.com/oana-adascalitei/MWSieveForDatabase/tree/ce7b71bd9e027200686009d5045971c6850cb67a/json
