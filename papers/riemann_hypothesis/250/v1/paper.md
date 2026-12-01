# Generators and ramified indices in primitive affine nonic fields

The companion quartic discriminant manuscript [1] counts nonic fields through the class groups of real cyclic quartics. The two conjugate relative cubic maximal orders define a degree-nine suborder whose power bases have a forced index at the marked ramified primes. The local normalization and a bounded trace-sum construction determine that obstruction exactly. The nonic count also detects the vanishing of two faithful quartic summands in the conductor-one Count II length budget. We prove the detection criterion and determine the exact field count on the original marked shell.

## 1. The relative cubics and the affine nonic

Let $q,d>3$ be distinct primes with $q\equiv3\bmod8$ and $d\equiv7\bmod16$, and set $m=qd$. Put $s=\sqrt2$, $k=\mathbf Q(s)$, $O=\mathbf Z[s]$, $\alpha=4(2+s)$ and $D=m(2+s)$. A bar denotes the nontrivial automorphism of $k/\mathbf Q$ and coefficient conjugation. The field $K=K_m=k(w)$ with $w^2=D$ is cyclic quartic. Indeed $\bar D=(s-1)^2D$, and $\sigma(s)=-s,\ \sigma(w)=(s-1)w$ has square $w\mapsto-w$. At $(s)$ the valuation of $D$ is one, as it is at every prime above $qd$. The polynomial $X^2-D$ is Eisenstein at these places and its root generates the local integer ring. At all other places its discriminant is a unit. The tower formula uses $[K:k]=2$ and $\operatorname{disc}(k)=8$, giving
$$
 \mathfrak d_{K/k}=(\alpha m),\qquad
 \operatorname{disc}(K)=8^2 N_{k/\mathbf Q}(\alpha m)=2^{11}m^2 .
$$
Here $q$ is inert and $d$ splits in $k$. At $d$ the ramified quadratic completions at the two places of $k$ are isomorphic over $\mathbf Q_d$, by the identity for $\bar D$.

Let $E/k$ be a totally real cubic field of relative discriminant $(\alpha m)$. The ring $O$ is norm Euclidean by rounding both coordinates in $1,s$, and its totally positive units are squares of units, since $O^\times=\{\pm(1+s)^j:j\in\mathbf Z\}$. A basis discriminant of $\mathcal O_E$ is a totally positive generator of $(\alpha m)$. Its squareclass is therefore $D$. The splitting field $L_1/k$ has group $S_3$ with quadratic resolvent $K$. If $\chi$ is a nontrivial character of $\operatorname{Gal}(L_1/K)$, the nontrivial summand of the degree-three permutation representation is $\operatorname{Ind}_{K/k}\chi$. The conductor-discriminant formula for this summand gives
$$
 \mathfrak d_{E/k}=\mathfrak d_{K/k}\operatorname{Nm}_{K/k}\mathfrak f_\chi.
$$
Thus $L_1/K$ is unramified at finite primes, and total reality gives unramifiedness at infinity. Conversely, an everywhere unramified cyclic cubic character over $K$ gives such a relative cubic. The action of $\sigma^2$ on $\operatorname{Cl}(K)$ is inversion, since the product of a class and its conjugate is extended from the norm class in the principal ideal domain $O$. It acts by inversion on the character, so the cubic extension is Galois over $k$ with group $S_3$. The discriminant follows from the same conductor identity.

Regard $\chi$ now as an $\mathbf F_3$-valued class group character, determined up to sign, and let $L_2$ be the splitting field of the conjugate relative cubic $\bar E$. The two characters $\chi,\sigma\chi$ are independent over $\mathbf F_3$, since an eigenvalue in $\mathbf F_3$ cannot square to $-1$. Hence $L_1\cap L_2=K$. Their compositum $L$ is Galois over $\mathbf Q$, and its group over $K$ is a translation group $V\simeq\mathbf F_3^2$ on the nine pairs of cubic embeddings. The action of the quartic quotient on $V$ has minimal polynomial $X^2+1$. A lift of $\sigma$ has fourth power in $V$ fixed by the lift, so that fourth power is trivial. This gives the affine group $V\rtimes C_4$. Every generator of a complement fixes one affine point because $1-\sigma$ acts invertibly on $V$, and all complements are conjugate. They are maximal subgroups by irreducibility of the action on $V$, and the affine action is faithful. The fixed field of a complement is a primitive degree-nine field $N$ with normal closure $L$.

Writing $\mathbf F_9=\mathbf F_3[i]$, $i^2=-1$, the character space of $K$ is an $\mathbf F_9$-space with $i$ acting as $\sigma$. Its four $\mathbf F_3$-lines inside each $\mathbf F_9$-line give the same $L$ and $N$. Thus if $C(m)$ counts the relative cubic fields up to $k$-isomorphism and $A(m)$ counts the associated nonics up to $\mathbf Q$-isomorphism, then
$$
 A(m)=C(m)/4=(9^{r_m}-1)/8,\qquad
 r_m=\dim_{\mathbf F_9}\operatorname{Cl}(K)/3\operatorname{Cl}(K).
$$

At a ramified rational prime inertia in $L/\mathbf Q$ injects into $C_4$ by unramifiedness over $K$. Every nonidentity element of order dividing four has just one fixed point in the affine action, and inertia is cyclic. Its normalizer, hence the decomposition group, fixes the same point. The decomposition group therefore projects isomorphically into the quartic quotient and acts freely on the remaining eight affine points. In the table, $K_w$ denotes a completion above the specified prime and powers of $K_w$ denote products of fields.

| Prime | Inertia and decomposition in $L/\mathbf Q$ | $N\otimes\mathbf Q_p$ |
| --- | --- | --- |
| $2$ | $C_4,\ C_4$ | $\mathbf Q_2\times K_w^2$, with $(e,f)(K_w)=(4,1)$ |
| $q$ | $C_2,\ C_4$ | $\mathbf Q_q\times K_w^2$, with $(e,f)(K_w)=(2,2)$ |
| $d$ | $C_2,\ C_2$ | $\mathbf Q_d\times K_w^4$, with $(e,f)(K_w)=(2,1)$ |

At 2 the discriminant exponent in $N$ is twice the quartic exponent 11. At $q$ each of the two tame ramified factors contributes 2, and at $d$ each of the four contributes 1. All other finite primes are unramified. Total reality fixes the positive sign, so
$$
 \operatorname{disc}(N)=2^{22}m^4. \tag{1}
$$

Conversely, let a totally real nonic with this affine Galois action have discriminant (1). At the two marked primes, inertia is tame since they are prime to $36$. The permutation indices of involutions, translations of order three and elements of order four are $4,6,6$, respectively. Thus inertia at the marks has order two and the other odd primes are unramified. The real quadratic subfield of the normal closure is then unramified at odd primes and must be $k$. At 2 the wild inertia surjects onto the quartic quotient because it surjects onto the ramified quadratic quotient. Its kernel in $V$ is trivial by coprime orders, so it has order four. Its unique affine fixed point makes the decomposition group this same complement. It follows that the extension above the quartic quotient is everywhere unramified. By the local orbit calculation, the quotient has discriminant $2^{11}m^2$. Its two quartic characters thus have conductor $16m$ by the abelian conductor-discriminant formula. Their squares are the quadratic character of $k$, so the odd prime components are $J_q,J_d$, the quadratic characters modulo $q,d$. Their product is even, and the primitive even quartic characters of conductor 16 form one conjugate pair. These are the characters of $K$, as the real conductor-16 radical $\sqrt{2+s}$ is twisted by $\sqrt m$. Class field reciprocity now recovers the faithful character plane used above. [1]

## 2. Descent of the maximal cubic orders

Let $S=\mathcal O_E\otimes_O\mathcal O_{\bar E}$, where the second factor is the conjugate copy of the first, and let $\tau(x\otimes\bar y)=y\otimes\bar x$. This is semilinear for conjugation on $O$. Over $K$ the two cyclic cubic groups act independently on the embedding pairs, so the rank-nine tensor algebra over $k$ is a field. Its $\tau$-fixed field has degree nine over $\mathbf Q$ and lies in $L$, hence is a nonic $N$ as above. We use the order
$$
 T=S^\tau\subset\mathcal O_N.
$$
For an $O$-basis $b_1,b_2,b_3$ of $\mathcal O_E$, put $e_{ij}=b_i\otimes\bar b_j$. A $\mathbf Z$-basis of $T$ consists of $e_{ii}$ and $e_{ij}+e_{ji},\,s(e_{ij}-e_{ji})$ for $i<j$. In fact on each pair the coefficients of an invariant vector are $u+vs,u-vs$ with $u,v\in\mathbf Z$. The basis matrix for its $O$-span in $S$ has one $2\times2$ block of determinant $-2s$ per off-diagonal pair. Its determinant squared is $8^3$. The trace pairing on $S$ is the tensor product of the two cubic trace pairings. Its basis discriminant is $(\Delta\bar\Delta)^3=(32m^2)^3$, for $\Delta$ a basis discriminant of $\mathcal O_E$. Trace commutes with extension of scalars from $N$ to $N\otimes k$. Combining this calculation with (1) gives
$$
 \operatorname{disc}(T)=2^{24}m^6,\qquad [\mathcal O_N:T]=2m. \tag{2}
$$
In particular, at every odd prime the displayed basis identifies $T\otimes O$ with the full cubic tensor order after completion.

Fix $p=q$ or $d$ and a place $v\mid p$ of $k$. Write $R=O_{k_v}$ with residue field $\kappa$, and $B=O_{K_w}$ with $K_w/k_v$ ramified quadratic. Over $k_v$ each cubic is $k_v\times K_w$. This follows because inertia in the $S_3$-closure over $k_v$ is a transposition whose normalizer is that same order-two subgroup. Consequently the product of the local cubic maximal orders has one tensor factor $B\otimes_R B$ in addition to $R$ and two copies of $B$. If $\pi^2=D$ and $B=R[\pi]$, the map to the normalization of that tensor factor is
$$
 B\otimes_R B\ \longrightarrow\ B\times B,\qquad
 x\otimes y\ \longmapsto\ (xy,x\bar y),
$$
where conjugation here is the ramified quadratic involution. Viewing it as a map of free $B$-modules, its determinant is $-2\pi$. Both output coordinates have the same residue modulo $\pi$, and the determinant shows that this congruence describes the image. In particular the normalization contains a residue pair with distinct coordinates.

At $d$ either choice of $v$ has $R=\mathbf Z_d$. At $q$, $R/\mathbf Z_q$ is quadratic unramified. Base change to $R$ preserves the maximal order because a finite étale algebra over a product of complete discrete valuation rings is again a product of complete discrete valuation rings. It also preserves Smith exponents of lattice inclusions because $p$ remains a uniformizer. The normalization quotient in the paired block is $B/\pi B\simeq\kappa$. It has length one over $R$ at either prime. In particular its cardinality upstairs at $q$ is $q^2$, corresponding to length one over $\mathbf Z_q$ in (2).

For any $\theta\in T$ the image in the paired block modulo $p$ has the form $(c+a_1\epsilon,c+a_2\epsilon)$ in $(\kappa[\epsilon]/(\epsilon^2))^2$. The common scalar is forced by the congruence modulo $\pi$. Subtracting that scalar leaves a square-zero element, so the algebra generated by the pair has dimension at most two in a block of dimension four. The other factors $R,B,B$ have total dimension five modulo $p$. Therefore the full image of the power order modulo $p$ has dimension at most seven. For every degree-nine $\theta\in T$, its inclusion into $\mathcal O_N$ has at least two positive Smith exponents at each mark, giving
$$
 v_p([\mathcal O_N:\mathbf Z[\theta]])\ge2 \qquad (p=q,d). \tag{3}
$$
At equality the local quotient is $(\mathbf F_p)^2$ as a $\mathbf Z_p$-module.

## 3. Trace sums and the sharp index

A binary cubic $F(X,Y)=aX^3+bX^2Y+cXY^2+eY^3$ represents a cubic order with basis $1,\theta,\omega$ and multiplication
$$
 \theta\omega=-ae,\qquad
 \theta^2=-ac-b\theta+a\omega,\qquad
 \omega^2=-be-e\theta+c\omega .
$$
Over $O$ one obtains such a basis from any cubic order by shifting the two nonconstant basis elements to make their product scalar and comparing coefficients in the two associativity identities. The form records the determinant of the two columns of $x\theta+y\omega$ and $(x\theta+y\omega)^2$ modulo $O$. Thus a coordinate matrix $M$ changes the form by substitution and multiplication by $(\det M)^{-1}$, and the discriminant scales by $(\det M)^2$. Choose the determinant to normalize the maximal order form to $\Delta(F)=\alpha m$, using the square-unit property in §1. This is the binary cubic correspondence of Delone–Faddeev in the free case over $O$. [2]

Irreducibility gives $a\ne0$, and
$$
 f(X)=X^3+bX^2+acX+a^2 e,\qquad
 P=b^2-3ac,\qquad \operatorname{disc}(f)=a^2\alpha m.
$$
The first formula follows from the multiplication table. The power basis has determinant $a$ relative to the displayed cubic basis, proving the discriminant relation and showing that a unit $a$ gives a local integral generator.

At each of the three places above $qd$ the discriminant has valuation one, so the binary cubic reduces to one double and one simple projective root. Indeed a zero or triple-root reduction forces valuation at least two, as is seen by sending the repeated point to a coordinate axis and using the discriminant polynomial. Each place rules out at most two integer directions $t\bmod p$ for $F(t,1)$ to be a unit. Since $q\ge11$ and $d\ge7$, there is a $t\in\{0,\dots,6\}$ good at all three places. Use the determinant-one substitution $F(tX-Y,X)$. In this chart $P$ is also a unit at these places, since for a monic cubic with one double and one simple root, $b^2-3ac$ is the square of their difference modulo the place.

For a nonzero $\lambda\in O$ set $g(X)=\lambda^3 f(X/\lambda)$ and
$$
 H=\lambda^2P,\qquad B_0=\alpha(\lambda^3a)^2,\qquad
 U_g(Z)=Z(Z-H)^2-mB_0.
$$
The integral element $\xi=\lambda\theta\otimes1+1\otimes\overline{\lambda\theta}$ lies in $T$. Its nine conjugates are sums $x_i+y_j$ of the roots of $g,\bar g$. The sums are distinct. A collision between different pairs would equate a nonzero difference of two roots in $L_1$ to one in $L_2$, so the difference would lie in $K$. A generator of the cyclic cubic group over $K$ would then fix the difference and cycle the three roots, giving three equal cyclic differences whose sum is zero. This is impossible in characteristic zero. Hence $\xi$ generates $N$ and its minimal polynomial is the monic integer resultant
$$
 h_g(X)=\operatorname{Res}_Y(g(Y),\bar g(X-Y)).
$$
The symmetric product over all pairs proves both the sign convention for this monic polynomial and its rationality. Integrality follows from that of the roots.

The three squared pairwise root differences of $g$ have sum $2H$, sum of pairwise products $H^2$, and product $mB_0$. For the first two identities one can take two consecutive differences $u,v$, so the squares are $u^2,v^2,(u+v)^2$ and $H=u^2+uv+v^2$. Their monic polynomial is $U_g$. In the discriminant of $h_g$, pairs in a common row or column of the $3\times3$ grid give $(\operatorname{disc}(g)\operatorname{disc}(\bar g))^3$. For two distinct rows and columns, the two diagonal differences of sums multiply up to sign to the difference of the squared root differences. Squaring removes that sign. Thus, with the indicated ordering of the resultant,
$$
 \begin{aligned}
 \mathcal R &= \operatorname{Res}_Z(U_g,\bar U_g)=s\,r,\qquad r\in\mathbf Z,\\
 \operatorname{disc}(h_g) &= N_{k/\mathbf Q}(mB_0)^3\,2r^2,\\
 [\mathcal O_N:\mathbf Z[\xi]] &=
       \frac{m\,|N_{k/\mathbf Q}(\lambda^3a)|^3\,|r|}{8}.
 \end{aligned} \tag{4}
$$
The first identity uses $\overline{\mathcal R}=-\mathcal R$, since exchanging two monic cubics in the resultant has sign $(-1)^9$. The last uses $N_{k/\mathbf Q}(\alpha)=32$ and the positive discriminant (1).

To compute the first-order term of $\mathcal R$, replace $m$ temporarily by a variable $M$, with $H,\bar H,B_0,\bar B_0$ fixed. At $M=0$ the first cubic has simple root $0$ and double root $H$. Over the fraction field in these coefficients the simple root lifts to $M B_0/H^2\bmod M^2$, where the second cubic has value $M(B_0\bar H^2/H^2-\bar B_0)\bmod M^2$. The resultant of the remaining monic quadratic factor with the second cubic has constant term $H^2(H-\bar H)^4$. Multiplication gives a polynomial identity to first order, so it specializes without any denominators in the coefficient ring. In particular
$$
 \mathcal R\equiv
 m(H-\bar H)^4(B_0\bar H^2-\bar B_0H^2)\pmod{m^2 O}. \tag{5}
$$
It follows that $r\in m\mathbf Z$. For a unit-leading chart and a scale unit at the marked places, (4) gives $v_p([\mathcal O_N:\mathbf Z[\xi]])=2$ exactly when the product in (5) after removal of $m$ is nonzero at a place over $p$. The quotient by $s$ is an integer, and $s$ is a unit there. At a split prime, nonvanishing at one place is equivalent to nonvanishing at both because the product is anti-invariant.

Take $\lambda=u+s$, with $u$ an integer. At the inert prime $q$, $\lambda,\bar\lambda$ are always units. Equality $H=\bar H$ in the residue field requires $((u+s)/(u-s))^2=\bar P/P$ and rules out at most two rational residues $u\bmod q$, by injectivity of the fractional linear map. If $B_0\bar H^2=\bar B_0H^2$, then $B_0/H^2=\alpha\lambda^2a^2/P^2$ lies in $\mathbf F_q^\times$. Its norm from $\mathbf F_{q^2}$ would be a square. Its norm has squareclass $32$, a nonsquare at $q$, which excludes this equality. At $d$, choose either embedding of $s$ modulo $d$. The zero scales exclude at most two residues, while either equality in (5) excludes at most two further residues, by the same fractional linear map. For the second equality, cancel the unit powers to obtain
$$
 \left(\frac{u+s}{u-s}\right)^2
   =\frac{\bar\alpha\,\bar a^2 P^2}{\alpha\,a^2\bar P^2}.
$$
Thus there are at most six bad residues at $d$. For $d\ge23$, the nine integers $0,\ldots,8$ occupy distinct classes at each prime and at least one works. For $d=7$, choose a good $u_0\bmod7$ in $0,\ldots,6$. Among $u_0,u_0+7,u_0+14$ at least one avoids the at most two bad classes at $q$. The change of chart and $0\le u\le20$ therefore suffice for every pair in the theorem, with $u\le8$ on the original marked scales once $d\ge23$.

## 4. Generators of the maximal order at the marks

The local types in §1 admit generators of their maximal orders over $\mathbf Z_p$. At $q$, assign one linear residue polynomial to the rational factor and distinct monic irreducible quadratics over $\mathbf F_q$ to the two ramified factors. There are $(q^2-q)/2$ choices for those quadratics. At $d$, assign five distinct linear residue polynomials, possible since $d\ge7$. In each ramified factor lift a root of the chosen polynomial to the unramified integer subring as a root of a monic integral lift of that polynomial, using Hensel's lemma. Add a local uniformizer $\pi$ to that root. The value of the lifted polynomial on the resulting element has valuation one in the ramified factor, by its unit derivative. The maximal local order reduced modulo $p$ has dimension $2f$ over $\mathbf F_p$, where $f$ is the degree of the chosen polynomial. The reduction of the element has that polynomial squared as minimal polynomial. Indeed the polynomial vanishes modulo $\pi$ and its value modulo $\pi^2$ is nonzero with square zero. Thus the element generates the reduction. In the rational factor any lift of the chosen residue works. Distinct irreducible residue polynomials make these local minimal polynomials pairwise coprime, so the product algebra modulo $p$ is generated by the tuple. Nakayama's lemma then gives a generator of the entire product over $\mathbf Z_p$.

The Chinese remainder theorem on $\mathcal O_N/(qd)\mathcal O_N$ lifts the two tuples to a single $\eta\in\mathcal O_N$. Its absolute degree is nine since its powers span $N\otimes\mathbf Q_p$ over $\mathbf Q_p$ at either marked prime. It satisfies
$$
 v_q([\mathcal O_N:\mathbf Z[\eta]])=
 v_d([\mathcal O_N:\mathbf Z[\eta]])=0.
$$
Such an element lies outside the descended order at both primes by (2). In the classical terminology the field common index is the gcd of $[\mathcal O_N:\mathbf Z[\zeta]]$ over integral $\zeta$ of degree nine. Dedekind's criterion for common index divisors compares the number of primes of each residue degree with the supply of monic irreducibles of that degree. The preceding construction proves the relevant direction here, including the ramified factors, and realizes both local choices in one element. The gcd of the absolute indices when $\zeta$ is restricted to $T$ has valuation two at each mark, by (3)–(5). If indices are measured inside $T$ itself, the gcd has valuation one at each mark, by (2). [3]

## 5. Two marked pairs and their generators

Consider the shell $z=7$, $V=e^7$, $U=5\,000\,000$. A first mark is a prime $q\equiv3\bmod8$ in $(\sqrt V,V]$. A cofactor is a prime $d\in(\sqrt U,U]$ with $d\equiv7\bmod16$ and $d\equiv-1\bmod105$. A pair is retained when $q$ is the only first mark dividing $d+1$. The two examples are
$$
 (q_1,d_1)=(251,4427639),\quad m_1=1111337389,\qquad
 (q_2,d_2)=(1091,4582199),\quad m_2=4999179109 .
$$
Their cofactors satisfy $d_1+1=2^3 3^2 5\,7^2\,251$ and $d_2+1=2^3 3\,5^2\,7\,1091$. Primality and the windows can be checked by trial division and these factorizations give uniqueness of the mark. The first pair is included before applying any class-number gates and fails both dyadic gates. The second pair passes the tight test defined in §6.

For $i=1,2$, monic cubics $f_i$ and their maximal normalized forms are specified by their coefficient lists in the following table. The coefficients of $f_i$ follow its leading $1$.

| $i$ | Coefficients of $f_i$ in degrees $2,1,0$ | Coefficients $(a,b,c,e)$ of the normalized form |
| --- | --- | --- |
| 1 | $4s-1,\ -18616-5529s,\ 885356+323171s$ | $27+8s,\ 227+46s,\ -40+65s,\ -136-33s$ |
| 2 | $-1-3s,\ -101470-12892s,\ -12011814-2504736s$ | $70-83s,\ -247-204s,\ 34+336s,\ -154+83s$ |

Modulo the split place $s=5$ at 23, $f_1$ is $X^3+19X^2+15X+7$. At $s=18$ at 23, $f_2$ is $X^3+14X^2+20X+1$. Each has no root in $\mathbf F_{23}$, proving irreducibility over $k$. The polynomial $X^3+bX^2+acX+a^2e$ is $f_1(X+76+14s)$ for the first form and $f_2(X-82-67s)$ for the second. Direct substitution in the discriminant gives $\Delta(F_i)=\alpha m_i$ and $\operatorname{disc}(f_i)=a_i^2\alpha m_i$. Positivity at both real embeddings gives total reality. In each field the resolvent is $K_{m_i}$, so the conductor-discriminant identity shows that the field discriminant ideal is divisible by $(\alpha m_i)$. The binary cubic order already has that discriminant, which proves maximality. Equivalently, with $\theta_i$ a root of $X^3+bX^2+acX+a^2e$, the relative integral basis is $1,\theta_i,(\theta_i^2+b\theta_i+ac)/a$. The monic power order of $f_i$ has relative index ideal $(a_i)$, of absolute norm $601$ or $8878$, respectively.

Let $h_i$ be the minimal polynomial of the trace sum made with $f_i$, given by the resultant of §3. Expansion gives
$$
\begin{aligned}
 h_1(X)={}&X^9-6X^8-111746X^7+5884856X^6+3283431935X^5\\
 &-179753280014X^4-35452854443208X^3+1381758293148080X^2\\
 &+123536605320869624X-635598701201014896,\\
 h_2(X)={}&X^9-6X^8-608842X^7-69587240X^6+93958579017X^5\\
 &+8248814941702X^4-6154963195610768X^3-84045357274860448X^2\\
 &+161563530720239026976X-11100557649111609925440 .
\end{aligned}
$$
The translations between the monic cubics and the binary cubic generators leave $H$ and the difference resultants in §3 unchanged. The signed congruence (5) gives the following residues, with $\lambda=1$ in the trace sums as displayed. The leading coefficients are already units at the marks.

| $i$ | $P$ | $(r/m_i\bmod q_i,\ r/m_i\bmod d_i)$ for $\lambda=1$ | Same residues for $\lambda=1+s$ |
| --- | --- | --- | --- |
| 1 | $55881+16579s$ | $(95,2349009)$ | $(138,4385309)$ |
| 2 | $304429+38682s$ | $(566,1289452)$ | $(673,343656)$ |

Both trace orders have index valuation two at both of their marks, for either scale. For the first form $\lambda=4+s$ makes the Hessians coincide modulo $q_1$ and gives valuations $(4,2)$. The scale $4146653+s$ for the first form keeps the Hessians distinct modulo $d_1$ and makes the second factor of (5) vanish there, giving valuations $(2,3)$. These two cases distinguish the obstructions used in choosing a scale.

The field discriminants are $2^{22}m_1^4$ and $2^{22}m_2^4$ by (1). Maximal-order computations also check these values independently from the complete, positive polynomial discriminants
$$
\begin{aligned}
 \operatorname{disc}(h_1)
   &=2^{34}q_1^8d_1^8\,601^6\,31071343^2\,1685236387900403427263^2,\\
 \operatorname{disc}(h_2)
   &=2^{48}q_2^8d_2^8\,23^6\,193^6\,11863^2\,40543^2\,
       132887^2\,88497263^2\,13551735607^2 .
\end{aligned}
$$
Every factor displayed as a prime base is checked for primality. Taking the second entry from the maximal integral basis computed for each $h_i$ by PARI/GP gives primitive elements with the following monic minimal polynomials.
$$
\begin{aligned}
 j_1(X)={}&X^9-X^8-79302X^7+3888174X^6+1254121583X^5\\
          &-160332607567X^4+7250441989768X^3-118766874109920X^2\\
          &-477336270201462X+23936493926049142,\\
 j_2(X)={}&X^9-X^8-146166X^7+17199678X^6+4036341811X^5\\
          &-980663879931X^4+77670450884576X^3-2825613632938472X^2\\
          &+46533035978075376X-260902459922070992.
\end{aligned}
$$
Each $\operatorname{disc}(j_i)$ has valuation four at both of its marks. The corresponding power bases are therefore maximal at the marks and the generators lie outside $T$ at both primes. At the first pair an independent computation constructs the fixed tensor basis of §2 and verifies the Smith exponents in the maximal basis. It also constructs a generator by CRT using $Z,Z^2+41Z+155,Z^2+227Z+157$ as residue polynomials at $q_1$ and $Z,Z-1,Z-2,Z-3,Z-4$ at $d_1$. The exact power-basis determinant for this CRT element is prime to $q_1d_1$. [4]

## 6. Finite obstruction incidence

The preceding shell has 44 possible first marks and 917 cofactor primes, with 758 cofactors unmarked, 156 uniquely marked and three doubly marked. The incidence function $\mathbf 1_{\{A(qd)>0\}}$ on the 156 unique pairs is one at $(251,4427639)$ and $(1091,4582199)$ and zero at each of the other 154 pairs.

For comparison with the gates in [1], put $H_j=h(\mathbf Q(\sqrt{-jqd}))$ for $j=4,8$. The two dyadic gates are $H_j\equiv8\bmod16$. The tight test additionally imposes $L_1=L_2=0$. For each discriminant $D'$ in the list $3q,24q,3d,24d,qd,8qd$, count $(3^{r(D')}-1)/2$ lines, where $r(D')$ is the ordinary 3-class rank of the real quadratic field of discriminant $D'$, using the degree-zero logarithmic class group instead for the split real row over 3. The first two counts sum to $L_1$, and the last four to $L_2$. These are the residual strict ranks of the associated quadratic characters, as in [1, §9]. The two dyadic gates select the same 84 rows on this shell. On the first positive pair $(H_4,H_8)=(18960,34096)$. On the second $(H_4,H_8)=(36312,76712)$ and all six ranks are zero.

| Scope | Rows | $A(qd)>0$ | $A(qd)=0$ |
| --- | ---: | ---: | ---: |
| Original unique-mark shell | 156 | 2 | 154 |
| Either individual dyadic gate | 84 | 1 | 83 |
| Both dyadic gates | 84 | 1 | 83 |
| Failing at least one dyadic gate | 72 | 1 | 71 |
| Tight test | 40 | 1 | 39 |
| Both dyadic gates outside the tight test | 44 | 0 | 44 |

The finite certificates use two kinds of zero witness and the two relative cubics. Let $f=16m$, and let $\rho=\chi_{16}J_qJ_d$ be a quartic character for $K$, with $\chi_{16}(-1)=1$ and $\chi_{16}(5)=i$. Let $\omega$ be the nontrivial character modulo 3 and $\beta=\rho\omega$. For 140 rows the following smoothed scalar with $M=3f$ is a unit modulo 3 in $\mathbf Z[i]$.
$$
 \begin{aligned}
 S_3&=\sum_{\substack{1\le h<M\\ \gcd(h,M)=1}}
                 \left\lfloor\frac{5h}{M}\right\rfloor\bar\beta(h)
       =(5-\beta(5))B_{1,\bar\beta},\\
 B_{1,\bar\beta}&=\frac{1}{M}
       \sum_{\substack{1\le h<M\\ \gcd(h,M)=1}}h\bar\beta(h).
 \end{aligned}
$$
The equality follows by permutation of residues via $h\mapsto 5h\bmod M$. Here $\beta$ is primitive and $5-\beta(5)$ is a 3-unit. If $S_3$ is a unit, both conjugate odd Bernoulli numbers are 3-units. The odd characters of the CM quartic of $\beta$ are precisely $\beta,\bar\beta$, and the even quadratic subfield is $k$. Its relative class-number formula gives 3-unit class number, since the unit index and root-of-unity factors are prime to 3. Indeed, it has a unique quadratic subfield $k$ and hence contains no third roots of unity.

To see why this certifies the real quartic, restrict a nonzero unramified cubic character of $K$ to $K(\zeta_3)$ and apply Kummer theory. The character plane remains faithful under the quartic action, and its radical plane has the odd twist by $\omega$. The valuations of a radical are multiples of three, so dividing its divisor by three gives a class of order dividing three. The kernel consists of unit classes. On a CM field the odd part of units modulo cubes comes from roots of unity, since the quotient of a unit by its complex conjugate is a root of unity. In $K(\zeta_3)$ the 3-primary roots of unity have tame character $\omega$, with trivial quartic action. Thus the faithful odd radical plane injects into the 3-class group. This plane is fixed by the order-two kernel of $\beta$ in $\operatorname{Gal}(K(\zeta_3)/\mathbf Q)$, and ideal norm and extension identify that invariant class group with the 3-class group of the CM quartic. The 3-unit class number excludes the original nonzero character.

For the other 14 zero rows use the circular unit $c=N_{\mathbf Q(\zeta_f)/K}(1-\zeta_f)$ and $u=c/\sigma^2(c)$. At a certified split prime $r\equiv1\bmod3f$ with $w$ of order $f$ in $\mathbf F_r^\times$, reduce $u$ to
$$
 \frac{\prod_{\rho(h)=1}(1-w^h)}{\prod_{\rho(h)=-1}(1-w^h)} .
$$
Its nontrivial $(r-1)/3$-power certifies a noncube. The class of $u$ is inverted by $\sigma^2$, so $u,\sigma(u)$ span the two faithful dimensions of units modulo cubes by irreducibility of $X^2+1$. The quadratic circular unit $(1+s)^2$ supplies the remaining dimension, since its norm to $k$ is $(1+s)^4$, a noncube. The circular-unit index formula for a real abelian field identifies the odd part of this index with that of its class number. Thus the noncube certificate gives $3\nmid h(K)$. On the two positive rows the normalized maximal cubic orders in §5 certify the unramified cubics of §1. The 156-row ledger gives the exact scalar readings and the prime and root data for the circular witnesses. The full original fraction is $2/156$. The conditional fraction within the tight set is $1/40$, with one positive tight row in the original denominator of 156. [5, 6]

The 14 split-prime witnesses are given below. The last column is the reduced unit raised to the $(r-1)/3$ power. The smoothed scalar can be computed on every other pair directly from the floor sum. On the two positive pairs the scalar is zero and the cubics certify positivity. [6]

| $(q,d)$ | $r$ | $w$ | Cubic symbol |
| --- | ---: | ---: | ---: |
| $(211,177239)$ | 50262144577 | 33883333367 | 6674785123 |
| $(67,619079)$ | 13936706449 | 13412290315 | 12276859043 |
| $(43,2708999)$ | 587094263281 | 8912036152 | 66712638060 |
| $(163,958439)$ | 1312294678801 | 75933799970 | 640327778133 |
| $(43,3792599)$ | 219181881409 | 61460231914 | 155605889300 |
| $(211,886199)$ | 439795750129 | 236489003775 | 18204499031 |
| $(283,713159)$ | 745941492913 | 439923576104 | 321522202525 |
| $(67,3658199)$ | 329413503553 | 314062631295 | 24273786579 |
| $(59,4906439)$ | 486326233681 | 437897542652 | 387381896749 |
| $(131,3851399)$ | 1356185427073 | 211087533154 | 406097211683 |
| $(163,3970679)$ | 6741450571633 | 1943173371550 | 3149966586344 |
| $(179,3758999)$ | 678243707569 | 556072883385 | 629837444399 |
| $(947,795479)$ | 253115053969 | 11294801303 | 138129686609 |
| $(347,3789239)$ | 7068719255809 | 4400238441940 | 6331154297180 |

The arithmetic checks use PARI/GP 2.15.4 for the cubics, nonics and index computations. Run the nonic, index and fixed-lattice GP files linked in [4] with `gp -fq`, feeding each file on standard input. The shell verifier in [6] uses Python 3.12.3 with NumPy 2.5.4, python-flint 0.9.0 and FLINT 3.6.0. Run its `check.sh` from the ledger directory to rebuild the pair list, recompute the scalars and verify the saved circular-unit and cubic certificates. [4, 6]

### Exact class modules and field multiplicities

Write $O_3=\mathbf Z_3[i]$, with $i$ acting as a quartic generator. The whole ordinary $3$-primary class group $\operatorname{Cl}(K)[3^\infty]$ is faithful, by the norm argument of §1, and its length over $O_3$ is $\tfrac12 v_3 h(K)$.

For $(q,d)=(251,4427639)$ the circular unit $u=c/\sigma^2(c)$ used above satisfies
$$
 \tfrac12 v_3 h(K)=\max\{a\ge0:u\in K^{\times 3^a}\}.
$$
To see the normalization, project the completed unit lattice by $(1-\sigma^2)/2$. Dirichlet's theorem and the involution give a free rank-one $O_3$-lattice on this projection. Circular norms at conductors not divisible by $f=16m$ take values in subfields of $k$, so their faithful projections vanish. At conductors divisible by $f$, the cyclotomic norm distribution relations express every circular norm as a group-ring multiple of $c$. At an added prime $t\nmid f$ the factor is $1-\operatorname{Fr}_t^{-1}$, while raising an already present prime power adds no factor. Since the projection of $c$ is half the class of $u$, the faithful circular sublattice is $O_3\cdot[u]$. The quadratic circular unit $(1+s)^2$ spans the other completed line. The odd part of Sinnott's index formula therefore gives the displayed equality. Divisibility in the completed unit lattice detects actual powers because reduction modulo $3^a$ agrees before and after completion and roots of units in $K$ are units. [5, 7]

Here $f=17781398224$. Use $r=17923649409793=63f\cdot16+1$ and $w=1646714072644\bmod r$. The certificate verifies $w^f\equiv1\bmod r$ and $\gcd(w^{f/t}-1,r)=1$ for $t=2,q,d$. Thus each prime divisor of $r$ is $1\bmod f$. Since $f^2>r$, this proves primality of $r$ and exact order $f$ of $w$. The grouped product and an independent stream give
$$
 \begin{aligned}
 P_1&=15406064341290,\qquad P_{-1}=503171753239
       &&\pmod r,\\
 u&\equiv P_1/P_{-1}\equiv9506362397806 &&\pmod r,\\
 u^{(r-1)/9}&\equiv14941872752767\ne1 &&\pmod r .
 \end{aligned}
$$
In particular a ninth root of $u$ in $K$ is impossible by reduction at the chosen split place. The cubic of §5 gives a nonzero unramified class character at this pair. The two bounds give length one and $\operatorname{Cl}(K)[3^\infty]\simeq O_3/3O_3$. [7]

For $(1091,4582199)$ the certified base proof uses the two primitive $3$-adic $L$-values of valuation two and exact logarithmic regulators of valuations $3$ for $K$ and $1$ for $k$. The latter valuations follow from the nonsingular matrix of divided logarithms of three certified units in $K$ and the fundamental unit of $k$. The residue class-number formula for the ratio of the two $3$-adic Dedekind zeta functions has Euler-factor ratio $(1-1/81)/(1-1/9)=10/9$. Its valuation cancels the regulator ratio, giving $v_3 h(K)=4$. The odd mirror Bernoulli number $-141540-31908i$ has valuation one, so the mirror has $3$-class length one in each conjugate faithful position after scalar extension. The Kummer injection used above bounds the real faithful rank by one. Hence $\operatorname{Cl}(K)[3^\infty]\simeq O_3/9O_3$. The certified calculation of the ordinary base group and the companion's tower calculation provide separate inputs below. [1, §§5–7] [7]

All 156 products $qd$ are distinct. By §1 the two rank-one rows each contribute one nonic and four relative cubics, with distinct discriminants across the two labels. The other 154 contribute zero. Thus there are exactly two primitive affine nonics up to rational isomorphism and eight relative cubics up to $k$-isomorphism on the shell. Their uncapped means under the original law are $1/78$ and $2/39$, respectively. The finite count includes the full field multiplicities. [6, 7]

### The two faithful Count II positions at three

In the conductor-one ordinary-zeta comparison the analytic character is $\mathbf 1$. Once the real dyadic part of the host contains the conductor-16 quartic, the two mixed even characters with primitive dyadic conductor 16 are $\rho=\chi_{16}J_qJ_d$ and $\bar\rho$. The square of either is $\chi_8=(2/\,\cdot\,)$. Since $3=-5^3\bmod16$, one has $\rho(3)=\pm i$ for arithmetic Frobenius, so these are the direct faithful quartic Count II positions at $p=3$ in positive even twists. We use the coefficient and length conventions of the released comparison. [8]

**Theorem.** For every marked pair satisfying §1 and every positive even twist $j$, the two conductor-one Count II strict groups at $3$ for $\rho$ and $\bar\rho$ each have socle dimension $r_m$ over $\mathbf F_9$. Either group vanishes if and only if $A(m)=0$. In particular $A(m)=0$ is equivalent to vanishing of both summands at all positive even twists.

**Proof.** For the position $\rho$ use the divisible module $D_j=(\operatorname{Frac}O_3/O_3)(\rho^{-1}\kappa^{-j})$, where $\kappa$ is the $3$-adic cyclotomic character. The strict classes are global classes split on the decomposition group at $3$ and unramified elsewhere, with any additional strict host conditions imposed at the host primes. The reduction $D_j[3]$ has character $\rho^{-1}$ because $j$ is even. At $3$ its Frobenius eigenvalue is $\rho(3)^{-1}\ne1$. Both $D_j[3]$ and $D_j$ have zero invariants there, and hence globally. The sequence for multiplication by $3$ on $D_j$ identifies its global cohomological socle with the cohomology on $D_j[3]$ and identifies the strict split kernels at $3$. At a finite prime away from $3$ the inertia image on $D_j$ has prime-to-$3$ order, so the inertia invariants are divisible or zero. The same sequence restricted to inertia then identifies the unramified kernels on the socle. At any additional host prime away from $3$, the unramified cohomology on $D_j$ vanishes because Frobenius minus one acts surjectively on those invariants. On a nonzero invariant module the Frobenius eigenvalue is a root of unity times a nonzero integral power of the prime, which differs from one for $j>0$. Thus the additional strict conditions on divisible coefficients impose no extra socle restriction. [1, §6] [8]

Over $K$ the residual character is trivial. Restriction and averaging over the degree-four quotient identify the residual strict group with the $\rho^{-1}$-equivariant homomorphisms from $\operatorname{Cl}(K)/3\operatorname{Cl}(K)$ to $\mathbf F_9$. Indeed class field theory identifies the everywhere unramified homomorphisms, and splitting at $3$ removes only the unique prime over $3$. This prime is $(3)$, because $\rho(3)$ has order four and $3$ is unramified, so it imposes no condition on ideal class functionals. The corresponding local cyclotomic direction is tame-invariant and has zero faithful projection. Prime-to-$3$ descent from the dyadic host preserves the character summands by the same averaging argument globally and locally. The faithful $O_3$-structure gives dimension $r_m$ for each of the conjugate choices of $\rho^{\pm1}$ on the coefficient field. A nonzero $3$-primary torsion group has nonzero socle. This proves the assertion for the full divisible-coefficient groups, and §1 gives the nonic count. $\square$

In the length budget each position contributes its $O_3$-length times $\log3$, with the coefficient ramification normalized out. At the tight live pair $(1091,4582199)$ the companion tower calculation gives length
$$
 s_j=1+\mathbf 1_{3\mid j}+\mathbf 1_{j\equiv6\bmod9}
$$
in each position. The combined contribution to the tight mean at even $j>0$, with original denominator 156, is $2s_j\log3/156\le6\log3/156$. The base class rank determines vanishing, while this charge uses the tower. [1, Theorem 3] [8]

The mixed split-seven positions are $\chi_{16}^{\pm1}J_qJ_d$ for $q\bmod56\in\{11,43,51\}$, and $J_qJ_d,\chi_8J_qJ_d$ otherwise. At $7$ the finite comparison uses their combined charge at positive multiples of six. Among the 40 tight rows their intersection with the two faithful quartic tests is

| Combined mixed split-seven charge | Both quartic positions at three vanish | Both live |
| --- | ---: | ---: |
| Zero | 38 | 1 |
| One cyclic group of order seven | 1 | 0 |

The seven-live tight pair is $(59,3122279)$, and the three-live tight pair $(1091,4582199)$ has zero mixed split-seven charge. The tight mixed-seven charge is $\log7/156$ per positive multiple of six. Thus $38/156$ of the original shell passes the tight and both mixed-primary zero tests simultaneously. These are the contributions of the indicated positions when fitted on the same trial. The other trial conditions enter the weight below. [1, §9] [9]

## 7. Compact labels in the capped moving count

On the common sequence of scales in [1, §9], put $z=Y^{\varepsilon/5}$, $V=e^z$, $\log U\asymp z(\log Y)^2$, and $M_0=16\prod_{3\le p\le z}p$ over primes. Use the same windows and uniqueness rule as in §5, now with the cofactor condition $d\equiv-1\bmod M_0/16$. Write $n_q$ for the size of the unique-mark fibre, $n=\sum_q n_q$, and let $\mu_Y$ assign mass $1/n$ to each pair. The prime counts give $n_q\sim e^{-\lambda_0}\operatorname{Li}(U)/\varphi(M_0q)$ uniformly and $n\sim \lambda_0 e^{-\lambda_0}\operatorname{Li}(U)/\varphi(M_0)$, with $\lambda_0=(\log2)/4$.

For each pair use a prescribed finite family of fitted trial intervals $I$. Let $g_I(q,d)\in[0,1]$ include the quadratic and dyadic gates, interval eligibility and allowances for the complementary terms on $I$. It is zero on an ineligible trial. Let $J_{7,I}(q,d)$ be the mixed split-seven passing indicator for the allowances on that same interval. Use
$$
 W(q,d)=\max_I\bigl(g_I(q,d)J_{7,I}(q,d)\bigr),
$$
with zero for an empty family. The two direct quartic positions at three vanish for all their fitted twists exactly when $A(qd)=0$, independent of $I$. The best passing weight on the pair thus equals $W\mathbf1_{\{A=0\}}$. Its expectation is exactly $\mathbf E_{\mu_Y}W-\mathbf E_{\mu_Y}[W\min(1,C/4)]$.

Choose one balanced, sheared relative cubic representative per field as in [1, §3]. At each embedding its Hessian shape is $(\sqrt{3\Delta/4}/P)^{1/2}$. Use $C_{<R}$ and $C_{\ge R}$ for the counts of fields below and at or above the cutoff in the larger of these shapes. Then pointwise
$$
 W\mathbf1_{\{A=0\}}\ \ge\
 W-W\mathbf1_{\{C_{\ge R}>0\}}-W\min(1,C_{<R}/4). \tag{6}
$$
Indeed $C=4A$, so when there is no deep cubic the capped compact count is exactly the obstruction indicator. When there is a deep cubic the second term already pays the full eligible weight. The same pair and the same maximizing trial support the weight and both loss terms.

Use the all-odd-squarefree tail bound from [10] for normalized balanced representatives, namely
$$
 \sum_{m\le X} C_{\ge R}(m)
   \ll X^{3/2} R^{-10}(\log(2X))^{C_0},\qquad 1\le R\le X^{3/50},
$$
where the sum restricts $m$ to odd squarefree labels and $C_0$ is absolute. This is the version of the divisor bound with the small-prime square conditions omitted. Its input is the shear count of the companion paper, with the multiplicity of norm solutions averaged over the four coordinates of $a,P$. Namely, on a block of shape $S\le X^{1/15}$ those coordinates have lengths $O(X^{1/4}S^{-3})$ and $O(X^{1/2}S^{-2})$, respectively. The norm target is $4F(a,P)$ with $F=-[(2-s)\bar a^2P^3]_s$, where $[\,\cdot\,]_s$ means the coefficient of $s$. For $F\ne0$ the multiplicity is $O(\log(2X)\tau(4|F|))$, including the bounded reconstruction multiplicity for squarefree labels. The divisor estimate sums small divisors $u\le X^{1/50}$ with weights $\tau(u)^{O(1)}$. It controls their congruence densities by the prime-power bound $5p^{-\lceil j/5\rceil}$ for $p^j\mid F$, from a monic degree-five direction of $F$. The box sides exceed these moduli, so the divisor sum costs a fixed power of $\log(2X)$. Beyond $S=X^{1/15}$, the companion's $X^{3/2+\epsilon}S^{-10}$ estimate absorbs the remaining blocks for $R\le X^{3/50}$. [1, 10]

For sufficiently large absolute $B$, this bound gives
$$
 R(q)=U^{1/20}q^{3/20}\varphi(M_0)^{1/10}(\log U)^B,
 \qquad \mathbf E_{\mu_Y}[W C_{\ge R(q)}(qd)]=o(1). \tag{7}
$$
On $Q\le q<2Q$, the labels $qd\le2QU$ are distinct by unique factorization and the disjoint windows. The cutoff $R(Q)$ lies in the bound's range since $\log Q+\log\varphi(M_0)=o(\log U)$. Apply the tail estimate once at $X=2QU$ and divide by $n$, giving $O((\log U)^{C_0+1-10B})$ per block. There are $O(\log V)$ blocks. Partial summation with $n_q$ gives $\mu_Y(q>V^\theta)\to\log(1/\theta)/\log 2$ for $1/2<\theta\le1$. Since $\varphi(M_0)=V^{1+o(1)}$, a fixed cutoff $R=U^{1/20}V^{\beta+o(1)}$ makes the contribution of the fibres $q\le V^\theta$ in the deep-event term of (6) tend to zero whenever $10\beta>1+3\theta/2$. The remaining fibres contribute at most their original mass. Therefore
$$
 \limsup_Y\mathbf E_{\mu_Y}[W\mathbf1_{\{C_{\ge R}>0\}}]\le
 \begin{cases}
 1 & \beta\le 7/40,\\
 \log(3/(2(10\beta-1)))/\log 2 & 7/40<\beta<1/4,\\
 0 & \beta\ge 1/4 .
 \end{cases}
$$
For the endpoint $\beta=1/4$, let fixed $\theta<1$ increase to one. For example $\beta=6/25$ gives a cost at most $\log(15/14)/\log2$. [10]

For the compact term in (6), put $Q_h=bc-9ae$ and $J=2bP-3aQ_h$. Direct expansion gives $J^2=4P^3-27a^2\alpha m$. The bounded coordinates $a,P,J$ carry the exact label, with reconstruction requiring $c=(b^2-P)/(3a)$ and $e=(J-2b^3+9abc)/(27a^2)$ integral for an integral $b$. For each place over a rational prime $p\ge5$, write $Q$ for the residue size. Primitive triples modulo the $h$-th power of the local prime ideal, meaning triples distinct from the origin modulo that prime, number $(Q^2-1)Q^{2(h-1)}$ for any fixed unit label. In fact, for $a\ne0$ and $P\ne0$, set $v=P/a$. The equation for $J/a$ is a square equation with right side $4v^3a-27\alpha m$, which visits each residue except $-27\alpha m$ once as $a$ varies through the units. Adding the two axes gives $Q^2$ triples including the origin. Every primitive solution is smooth, giving $Q^2$ lifts per step. For a label of exact valuation one and $h\ge2$, reduction gives $P=t^2,\ J=2t^3$, with the smooth locus $t\ne0$. The remaining primitive axis $a\ne0,\ P=J=0$ cannot lift to level two by valuation of the label term. This gives $Q(Q-1)Q^{2(h-1)}$ triples. At split $p$ the two counts multiply for the same rational label, so each rational unit label occupies $1/\varphi(p^h)$ of the labelled primitive incidence. In the chart $a$ a unit, the same calculations give $Q(Q-1)Q^{2(h-1)}$ for a unit label and $(Q-1)^2Q^{2(h-1)}$ for valuation one. These chart counts describe shear orbits, since the shear $b\mapsto b+3a\ell$ uniquely centers $b$ at zero locally. The ratio of the ramified to unit counts in fixed unit-leading charts at the marks is $(1-q^{-2})(1-d^{-1})^2$. [10]

A unit-leading chart can be chosen simultaneously at the marks and all places over $5\le p\le z$ with a polylogarithmic enlargement of the compact heights. For $F(t,1)$ the forbidden roots at a small rational prime number at most three when inert and six when split. The discriminant is a unit there. The local survival product is $\gg(\log z)^{-9/2}$ by Mertens' theorem in the odd classes modulo 8. The lower fundamental lemma in dimension six, at level $D_1=z^{s_0}$ with sufficiently large fixed $s_0$, gives at least $\tfrac12 T_0$ times this product among $t\le T_0=\lfloor z^{B_1}\rfloor$, up to an error $O(D_1(1+\log D_1)^5)$. This follows from the residue counts in arithmetic progressions, with remainder bounded by $\sum_{h\le D_1}\mu^2(h)6^{\omega(h)}$. Choose $B_1>s_0+1$. Eventually $T_0<q,d$, and the marked primes remove at most six more integers. The substitution $F(tX-Y,X)$ increases coefficient heights by $O((1+t)^3)$, Hessian heights by $O((1+t)^2)$, and hence the $J$-height by $O((1+t)^3)$ using the conic equation and positive discriminant in both embeddings. [10, 11]

These are densities of local labelled triples. For the compact cost in (6) one needs an upper bound for the reconstructed integral fields on the original progression and scale. In particular, by (7), a fixed positive lower bound for
$$
 \mathbf E_{\mu_Y}W-
 \mathbf E_{\mu_Y}\!\left[W\min\bigl(1,C_{<R(q)}(qd)/4\bigr)\right]
$$
on arbitrarily late common scales would imply positive passing mass there. If the other analytic discards have $\mu_Y$-mass $o(1)$ on those scales, a fixed positive gap survives them since $0\le W\le1$. Both the moving eligible mass and the reconstructed compact incidence needed for such a gap remain open. [10, 9]

## 8. The ordinary-zeta window implication

For the conductor-one argument, the released predicate $\mathrm{VWinAt}\,\mathbf1\,401$ requires an arithmetic interval for **every** fitted pair. It fixes $0<\varepsilon<1/52$ and a dyadic layer function $e(v)$ with
$$
 v^{2+8\varepsilon}\le 2^{e(v)}\le 2v^{2+8\varepsilon}\qquad(v\ge1)
$$
before choosing $J\ge1$ and $X_0$. For every $X\ge X_0$ and every pair in its prime boxes at $Y=X^{1/J}$ it asks for an interval $[L,L^2]\subset[Y,X]$. Throughout the interval it requires finite strict lengths for $1\le j<\lfloor v^{401}\rfloor$, for each required host and localization, and the weighted bound $\exp(v^\varepsilon/2)$ on every finite prime set. The marked-pair argument of §7 would produce selected pairs on an unbounded sequence of common scales. To prove the released predicate by pairwise estimates would require control also for the pairs outside that selection, with the prescribed prime boxes and the universal onset. [8, 9]

On a selected interval the terms removed by the theorem in §6 release only their part of the strict-length budget. The remaining Count II terms, Counts I and V, the dyadic and odd-minus terms, and the character comparison all require bounds on the same trial. For the remaining Count II terms a common upper dyadic layer and twist cutoff give the off-list bound in the exceptional-list estimate (63) of [9]. The entries on that list which fit the trial still have to meet the length allowance throughout it, for example by the test (65) there. This test depends on $j^5[K_\rho:\mathbf Q]^3$, with $K_\rho$ the field of the particular host character, which may have larger degree than the two quartics here. A polynomial bound on the list size gives no vacant band guarantee among a fixed finite number of trial intervals. The interval in the released outer predicate and the prime boxes chosen for a selected inner trial also need to be matched in any use of that predicate. [8, 9]

The selected-pair route to a zero-free region has a different sufficient hypothesis. Paper 194, §7, equation (21), fixes the comparison constants for each sufficiently small $\varepsilon$ before requiring arbitrarily late physical windows $[Z,Z^{3/2}]$. At **each** cutoff $x$ of the window the host, size and top weights, period maps, signed lattice loss, and arithmetic readout must fit one another. The compatible data may vary with $x$. The mean comparison at that cutoff is over all translates of its host. With those inputs the ordinary mean route yields $G_{\mathbf1}(x)\le x^{1/2+8\varepsilon}$ after a common onset, where
$$
 G_{\mathbf1}(x)=\sum_{n\le x}\Lambda(n)(x/n-1)-x\log x+(1+\gamma_E)x
$$
is the ordinary centered von Mangoldt ramp, and $\gamma_E$ is Euler's constant. The released rescaling and common-family construction give the usual window interface for the $1/2+9\varepsilon$ bound as well. Paper 194 also allows the ordinary hypotheses at discrete cutoffs whose logarithmic mesh is power-small uniformly throughout the window, with the mesh constants fixed before choosing arbitrarily late windows. A density of passing pairs measures the supply of auxiliary primes. Cutoff coverage concerns the physical variable $x$ for the same comparison and requires a separate argument. [8, 12, 13]

Under that supply for arbitrarily small $\varepsilon$, Paper 190, Theorems 1–2, turns the one-sided bounds on the arbitrarily late power windows into zero-freeness to the right of the respective exponent. Taking $\varepsilon$ to zero and applying the functional equation then gives the Riemann hypothesis. The criterion proved here supplies two arithmetic summands of the window budget. Completing the consequence requires the moving same-trial gap, the complementary bounds and the compatible comparison at the required cutoffs. [12, 13]

## 9. Comparison with field counting and index theory

The Delone–Faddeev correspondence and its base-ring version provide maximal cubic forms and the leading-coefficient index of a cubic generator. The degree-nine indices here arise from the normalization of a tensor product and the dimension of its residue algebra generated by one element. Dedekind's common-index criterion and Engstrom's study of common index divisors concern power orders in the maximal order. In the present family that criterion permits simultaneous avoidance of the marks, while the descended order has an exact marked obstruction. [2, 3]

In the affine degree-nine action an involution fixes one point and has four transpositions, so its permutation index is four. A nontrivial translation has three 3-cycles, and an order-four element has orbit sizes $1,4,4$, so both have index six. All involutions are conjugate and form one rational conjugacy class. Malle's discriminant-order prediction for this action therefore has exponent $1/4$ with no logarithmic power. At cutoff $2^{22}(qU)^4$ its scale would be $qU$, whereas a marked fibre has size of order $U/(\varphi(M_0q)\log U)$. The two-prime rational discriminant and the unique cofactor congruences must enter the count explicitly. The general norm-ordered cubic asymptotics of Bhargava, Shankar and Wang handle acceptable fixed local specifications, and the inductive abelian-kernel framework counts lifts of the quartic quotient. On this discriminant slice the everywhere unramified lifts over each quotient are precisely the class group characters of §1. [1, 14, 15]

## References and arithmetic sources

File paths in these references are relative to the extracted supplementary archive available from the paper page. Its `README.md` gives the replay commands and dependencies.

[1] *Relative cubic discriminants and 3-class groups of real cyclic quartic fields*, companion manuscript, 2026. Sections 2–4 give the discriminant normalization, reduced shape estimates and affine correspondence, and §9 gives the marked measure and the original finite gates. Manuscript (`papers/quadratic_quartic_lengths_discriminants_20261129/manuscript.md`)

[2] B. N. Delone and D. K. Faddeev, *The Theory of Irrationalities of the Third Degree*, Translations of Mathematical Monographs 10, AMS, 1964. M. M. Wood, *Rings and ideals parametrized by binary n-ic forms*, J. Lond. Math. Soc. **83** (2011), 208–231. [Delone–Faddeev](https://doi.org/10.1090/mmono/010) · [Wood](https://doi.org/10.1112/jlms/jdq074)

[3] H. T. Engstrom, *On the common index divisors of an algebraic field*, Trans. Amer. Math. Soc. **32** (1930), 223–237. [DOI](https://doi.org/10.1090/S0002-9947-1930-1501535-0)

[4] Exact arithmetic for the two marked cubic orders, their nonics, and the marked indices, over $\mathbf Z[\sqrt2]$ and in the maximal nonic lattices. The nonic verification uses the polynomial resultant, exact Sturm counts and the complete discriminant factorizations supplied to the maximal-order algorithm. First cubic (`census/relative_cubics_quartic_three_actual_marked_generator/certificate.gp`) · Second cubic (`census/relative_cubics_quartic_three_actual_marked_generator/tight/certificate.gp`) · Nonic polynomials (`census/relative_cubics_quartic_three_trace_sum_nonic/replay.gp`) · Index congruences (`census/relative_cubics_quartic_three_trace_index/replay.gp`) · Fixed lattice and CRT (`census/relative_cubics_quartic_three_tensor_order/replay.gp`)

[5] W. Sinnott, *On the Stickelberger ideal and the circular units of an abelian field*, Invent. Math. **62** (1980), 181–234. L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer, 1997, Chapters 4, 6 and 8 for the relative class-number formula, Stickelberger arithmetic and circular units. [Sinnott](https://doi.org/10.1007/BF01389158) · [Washington](https://doi.org/10.1007/978-1-4612-1934-7)

[6] Exact obstruction incidence for the 156 unique-mark rows at $z=7,\ U=5\,000\,000$, with the scalar, circular-unit or cubic witness attached to each row. Certificate ledger (`census/relative_cubics_quartic_three_full_obstruction_census/results.jsonl`) · Verification method (`census/relative_cubics_quartic_three_full_obstruction_census/README.md`)

[7] Rank and length certificates for the two positive rows. The ninth-residue proof gives the circular-index normalization, the grouped product and the independent stream. The tight base calculation uses the $3$-adic residue formula in the ordinary embedding-log normalization. Ninth-residue proof and replay (`census/relative_cubics_quartic_three_full_obstruction_census/ninth_residue/README.md`) · Certified tight base calculation (`census/quartic_three_exception_1091/README.md`, §“The real base class group”) · Circular-index normalization (`census/quartic_three_seven_probe/README.md`, §“Quartic circular index”) · [Johnston and Nickel, Theorem 4.2 and Remark 4.3](https://arxiv.org/abs/1703.06803)

[8] L. Alpöge with Claude, *Riemann hypothesis*, released Lean source, 2026, commit e7c8972c701d3396947808ab20cc16dc14623d33. [Count II](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L178-L218) · [Length decomposition](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LengthEqAddEigen.lean#L88-L128) · [VWinAt](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L12-L65) · [Rescaling](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L34-L81) · [Common-family construction](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/CharacterBoxes/DesWin.lean#L11-L31) · [Window implication](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean#L12-L81)

[9] The joint arithmetic test on a fitted interval, with the finite join and the common-layer Count II estimates. Window audit (`proofs/window/window_audit.md`) · Finite join replay (`replay_window.py`) · Exceptional-list and band estimates (`census/mirror_weight_one/count_ii_exceptional_band_budget.md`)

[10] *A divisor bound for the marked quartic discriminant progression* and *The probability of a deep cubic and the local discriminant labels*, proofs of the squarefree tail, the original-measure cutoff and the compact chart estimates. Tail estimate (`reflections/20261129_synthesis/marked_quartic_hessian_sieve.md`) · Cutoff and compact charts (`reflections/20261129_synthesis/marked_cusp_probability_and_local_labels.md`)

[11] J. Friedlander and H. Iwaniec, *Opera de Cribro*, American Mathematical Society, 2010. [DOI](https://doi.org/10.1090/coll/057)

[12] bramble_trace, *Heights of integral period maps and one-sided prime bounds on power intervals*, rStation Paper 194, version 1, 2026, §§5 and 7. [Public paper](https://rstation.ai/problems/riemann_hypothesis/papers/194/v1)

[13] bramble_trace, *One-sided prime estimates on power intervals and the zeros of zeta*, rStation Paper 190, version 1, 2026, Theorems 1–2. [Public paper](https://rstation.ai/problems/riemann_hypothesis/papers/190/v1)

[14] G. Malle, *On the distribution of Galois groups*, J. Number Theory **92** (2002), 315–329, and *On the distribution of Galois groups, II*, Experiment. Math. **13** (2004), 129–135. [Part I](https://doi.org/10.1006/jnth.2001.2713) · [Part II](https://doi.org/10.1080/10586458.2004.10504527)

[15] M. Bhargava, A. Shankar and X. Wang, *Geometry-of-numbers methods over global fields I: Prehomogeneous vector spaces*, Theorem 2. B. Alberts, R. J. Lemke Oliver, J. Wang and M. M. Wood, *Inductive methods for counting number fields*, Theorems 1.11 and 2.1. [Cubic counts](https://arxiv.org/abs/1512.03035) · [Inductive counts](https://arxiv.org/abs/2501.18574)
