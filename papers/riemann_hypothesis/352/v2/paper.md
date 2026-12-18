# 1. Problem, contribution and scope

This is version 0.5 (16 December 2026), a revision of the preliminary note deposited at https://doi.org/10.5281/zenodo.25216942 (version 0.4, dated 24 November 2026) and published as rStation Paper 352, version 1 [10]. The revision responds to its AI reviewer report by clarifying the mathematical antecedents and adding a worked example of Theorem 9. The earlier PDF and exact-arithmetic verification scripts are retained in the supplement. The investigation addresses the exceptional-monomial question in Section III.5(v), p. 97, of Rubinstein's exposition of the Alpöge–Claude argument [1]. It addresses the abstract local Hypothesis (B), not geometric realization by theta factors, and does not prove the Riemann hypothesis or establish a new zero-free region. The connection to the rStation task (statement version 2) is through explicit examples and equality conditions for a local coefficient bound used in the proposed argument.

The central claims are an all-degree extension from two sites to even orbits (Theorem 1), an explicit admissible two-site seed (Theorem 6), the resulting sharp examples (Corollary 7), and residual equality criteria (Theorems 8–9). The triangular seed and parity-pullback/torus-average construction have direct antecedents in the formal development [4, 7, 8, 11], as identified by the reviewer [10]. Theorems 1 and 6 and Corollary 7 are therefore presented as direct mathematical exposition of existing constructions, not as priority claims. The further contribution investigated here is the explicit all-degree residual equality analysis in Theorems 8–9. The AI review found no substantive gap, but neither establishes priority nor substitutes for human expert review or complete formal verification.

## Setting

Fix an odd prime $p$, a finite unramified extension $K_0/\mathbb Q_p$, its valuation ring $\mathcal O_0$, and an even integer $d\geq 2$. Normalize $v_p(p)=1$. All series are formal, with indices in $\mathbb Z/d\mathbb Z$. Put

$$
q=p^2,\quad N=p^d-1,\quad w_s=(-1)^s p^s,\qquad (L_d(T))_s=\sum_{e\geq0}\frac{T_{s-2e}^{q^e}}{p^e}.
$$

Choose a finite unramified extension $K/K_0$ containing a primitive $N$th root of unity $\zeta$, and define $D_j$ by $(D_j X)_s=\zeta^{jw_s}X_s$. Denote even and odd sites by $E,O$. For a series $b$ define

$$
\begin{aligned}
\Delta_E b&=b(X_E+Y_E,X_O)-b(X_E,X_O)-b(Y_E,X_O),\\
\Delta_O b&=b(X_E,X_O+Y_O)-b(X_E,X_O)-b(X_E,Y_O).
\end{aligned}
$$

On duplicated variables $L_d$ acts on each copy of each parity separately. Following the specialization of Hypothesis (B) in [1] (see also the formal definitions in [2]), call $b$ admissible if:

- (B1) coefficients belong to $K_0$;
- (B2) $b(D_1X)=b(X)$;
- (B3) each nonzero monomial has positive degree in each parity and total degree at least three;
- (B4) both $\exp(\Delta_E b)\circ L_d$ and $\exp(\Delta_O b)\circ L_d$ have integral coefficients.

At $d=2$ the logarithm in each coordinate is $L(T)=\sum_{e\geq0}T^{q^e}/p^e$. An exceptional monomial is $X_s^{p^a}X_t^{p^b}$ with opposite site parities, $(a,b)\ne(0,0)$, and $s+a\equiv t+b\pmod d$. Its coefficient has lower valuation bound $1/(p-1)-(p^a+p^b)/(p^2-1)-1$ in [1, Lemma 4].

## Theorem 1 (extension from two sites)

Let $b_2(U,V)$ be admissible at length two. For each even $d\geq2$ the series

$$
b_d(X)=\frac1N\sum_{j=0}^{N-1} b_2\left(\sum_{s\in E}\zeta^{jw_s}X_s,\sum_{t\in O}\zeta^{jw_t}X_t\right)\tag{1}
$$

is admissible over $K_0$. For $s\in E,t\in O,r,u\geq1$,

$$
[X_s^rX_t^u]b_d=\begin{cases}[U^rV^u]b_2& p^sr-p^tu\equiv0\pmod N,\\0&\text{otherwise}.\end{cases}\tag{2}
$$

Thus exceptional monomials permitted by the longer orbit retain the corresponding seed coefficients. In particular $[X_s^pX_{s+1}]b_d=[U^pV]b_2$ for even $s$ and $[UV^p]b_2$ for odd $s$, with cyclic indexing.

# 2. Proof of the extension theorem

**Lemma 2.** The series $F(X,Y)=L^{-1}(L(X)+L(Y))$ has coefficients in $\mathbb Z_p$. This is a special case of the functional equation lemma [3].

**Proof.** Since $L(T)=T+p^{-1}L(T^q)$,

$$
F(X,Y)=X+Y+p^{-1}\big(L(F(X^q,Y^q))-L(F(X,Y)^q)\big).\tag{3}
$$

Induct on total degree $n$, beginning with the linear term $X+Y$. The degree-$n$ coefficient in parentheses depends only on the truncation $f$ of $F$ below degree $n$, since both arguments have order at least $q$. For integral $f$, set $A=f(X^q,Y^q)$ and $B=f(X,Y)^q$. Then $A\equiv B\pmod p$. The binomial theorem gives $A^{p^k}\equiv B^{p^k}\pmod{p^{k+1}}$ for $k\geq0$. Each $(A^{q^e}-B^{q^e})/p^e$ is divisible by $p$. All sums are well-defined degree by degree. Equation (3) yields the induction. The law $F$ is commutative and associative by conjugation to addition under $L$. Let $H_E,H_O$ denote the iterated $F$-sums of the corresponding parity coordinates. They are integral and $L(H_E(T))=\sum_{s\in E}L(T_s)$, with the analogous identity for $O$.

**Lemma 3 (prime-to-$p$ averaging).** If $b$ has (B1), (B3), (B4), then $P_db=N^{-1}\sum_{j=0}^{N-1}b(D_jX)$ has all four properties.

**Proof.** Averaging retains precisely monomials with $\sum_s\nu_sw_s\equiv0\pmod N$. It preserves the field of coefficients and (B3), and gives invariance. The congruence $q^e w_{s-2e}\equiv w_s\pmod N$ gives $L_d\circ D_j=D_j\circ L_d$ also at the wraparound indices. The diagonal action commutes with the differences on duplicated copies. For $G=\exp(\Delta b)\circ L_d$, either difference gives

$$
\exp(\Delta P_db)\circ L_d=\prod_{j=0}^{N-1}(G\circ D_j)^{1/N}.\tag{4}
$$

Each factor inside the powers is integral in $K$ and has constant term one. The formal $N$th root with constant term one is integral because its degree-$n$ coefficient is determined from that of the $N$th power by division by the unit $N$ and subtraction of an integral polynomial in lower coefficients. In characteristic zero it is also $\exp(N^{-1}\log G)$. The left side lies in $K_0$, so integrality follows by intersection with its valuation ring.

**Proof of Theorem 1.** Let $A(X)=\sum_{s\in E}X_s$, $B(X)=\sum_{t\in O}X_t$, and $b_{\rm pre}=b_2(A,B)$. It has (B1) and (B3). The parity-preserving permutations $s\mapsto s-2e$ imply $A(L_d(T))=L(H_E(T))$ and $B(L_d(T))=L(H_O(T))$. By the additivity of $A,B$ in the differences,

$$
\begin{aligned}
&(\exp(\Delta_E b_{\rm pre})\circ L_d)(T_E,S_E,T_O)\\
&=(\exp(\Delta_E b_2)\circ (L,L,L))(H_E(T_E),H_E(S_E),H_O(T_O)).
\end{aligned}
$$

The right side is integral by (B4) for $b_2$ and Lemma 2. The other difference uses two copies of $H_O$. Thus $b_{\rm pre}$ has (B4), and Lemma 3 gives (1). The coefficient of $X_s^rX_t^u$ before averaging is the seed coefficient because the relevant multinomial coefficients are one. Projection gives (2). The exceptional congruence implies the required projection condition and, modulo two, the two-site exceptional condition. Finally $pw_s+w_{s+1}\equiv0\pmod N$ even at the wraparound index. This proves the assertion.

# 3. Lowest-degree support

**Lemma 4.** Every nonzero monomial of an admissible series has degree divisible by $p+1$. At degree $p+1$ only the monomials $X_s^pX_{s+1}$ can occur.

**Proof.** Each $w_s\equiv1\pmod{p+1}$ and $p+1$ divides $N$. For a monomial of degree $p+1$, set $S_E=\sum_{s\in E}\nu_sp^s$, $S_O=\sum_{s\in O}\nu_sp^s$. Invariance implies $S_E\equiv S_O\pmod N$. If both parity degrees are between 2 and $p-1$, both sums are less than $N$ and their base-$p$ digits (on disjoint sites) cannot be equal. If the even degree is $p$ and the odd degree one, the sums are less than $N$ and equality forces a carry of $p$ copies of one even power into its odd successor. The case with odd degree $p$ and even degree one is identical if the sums are equal; otherwise $S_O=S_E+N$, forcing $S_E=1$ and $S_O=p^d$, giving the wraparound carry from site $d-1$. These exhaust the possibilities.

# 4. An explicit two-site seed

The triangular series below already occur in the formal archive [4], and are discussed in [5]. Let $K_0$ in this section be the unramified quadratic extension of $\mathbb Q_p$ or $\mathbb Q_p$ itself; let $\sigma$ be Frobenius ($\sigma^2=1$), $g=L^{-1}$, and $c\in\mathcal O_0$. Set

$$
A(t,u)=\sum_{0\leq i\leq j}\frac{t^{q^i}u^{pq^j}}{p^{i+j+1}},\qquad Z_c(t,u)=cA(t,u)-\sigma(c)A(u,t),\tag{5}
$$

and $b_2(X,Y)=Z_c(g(X),g(Y))$.

**Lemma 5 (exponential integrality test).** Let $h$ have zero constant term over $K_0$; let $\Phi$ act by $\sigma$ on coefficients and by the $p$th power on variables. If $h-\Phi h/p$ is integral, then $\exp(h)$ is integral.

**Proof.** Set $f=\exp(h)$, $V=\exp(p(h-\Phi h/p))$. The inequality $v_p(p^k/k!)\geq1$ for $k\geq1$ shows $V$ is integral and congruent to one modulo $p$. The identity $f^p=(\Phi f)V$ holds formally. At degree $n>0$, the left coefficient is $p$ times the unknown coefficient of $f$ plus the coefficient from the $p$th power of its lower-degree truncation. On the right only degrees at most $n/p$ of $f$ contribute. Inductively these are integral, and modulo $p$ they coincide with the truncation contribution on the left by Frobenius. Dividing the difference by $p$ proves integrality.

**Theorem 6 (two-site seed).** For every odd prime $p$ and $c\in\mathcal O_0$, the series (5) after substitution by $g$ is admissible. Its degree-$(p+1)$ part is $(cXY^p-\sigma(c)X^pY)/p$.

**Proof.** Coefficients belong to $K_0$. For $\lambda^{q-1}=1$, $L(\lambda t)=\lambda L(t)$ and likewise for $g$. Both families of monomials in (5) have zero weight modulo $q-1$ for weights $(1,-p)$. This gives (B2); (B3) and the leading part follow from the positive bidegrees and $g(T)=T+\cdots$.

For (B4) consider the even difference after logarithm substitution:

$$
h(x,y,z)=Z_c(F(x,y),z)-Z_c(x,z)-Z_c(y,z).
$$

Put $f=F(x,y)$, $r=F(x^p,y^p)$, let $\varphi$ substitute $(x^p,y^p)$ for $(x,y)$, and define

$$
D_i=\frac{f^{q^i}-x^{q^i}-y^{q^i}}{p^i},\qquad E_i=\frac{f^{pq^i}-x^{pq^i}-y^{pq^i}}{p^{i+1}}.
$$

The formal identities $\sum_{i\geq0}D_i=\sum_{i\geq0}\varphi D_i=0$ follow from the defining logarithm. Expanding the triangular sums gives

$$
h=c\sum_{j\geq0}\frac{z^{pq^j}}{p^{j+1}}\sum_{i=0}^{j}D_i-\sigma(c)\sum_{j\geq0}\frac{z^{q^j}}{p^j}\sum_{i\geq j}E_i.
$$

Because $F$ is integral over $\mathbb Z_p$, $r\equiv f^p\pmod p$. The binomial congruence used in Lemma 2 gives

$$
\begin{aligned}
\varphi E_i-D_{i+1}&=\frac{r^{pq^i}-f^{q^{i+1}}}{p^{i+1}}\in p^{i+1}\mathcal O_0[[x,y]],\\
E_i-\varphi D_i/p&=\frac{f^{pq^i}-r^{q^i}}{p^{i+1}}\in p^i\mathcal O_0[[x,y]].
\end{aligned}
$$

In $h-\Phi h/p$, the coefficient of $z^{pq^j}$ is

$$
\frac{c}{p^{j+1}}\left(\sum_{i=0}^jD_i+\sum_{i\geq j}\varphi E_i\right)=\frac{c}{p^{j+1}}\sum_{i\geq j}(\varphi E_i-D_{i+1}),
$$

and that of $z^{q^j}$ is

$$
-\frac{\sigma(c)}{p^j}\left(\sum_{i\geq j}E_i+\frac1p\sum_{i<j}\varphi D_i\right)=-\frac{\sigma(c)}{p^j}\sum_{i\geq j}(E_i-\varphi D_i/p).
$$

Both are integral, all other coefficients in $z$ are zero, and all tails are defined degree by degree. Lemma 5 gives integrality of $\exp(h)$. The identity $Z_c(u,t)=Z_{-\sigma(c)}(t,u)$ proves the other difference with the same argument. This proves admissibility in all degrees.

**Corollary 7 (sharp examples).** For each odd $p$ and even $d\geq2$, there is an admissible series over $\mathbb Q_p$ with leading homogeneous part

$$
\frac1p\sum_{s=0}^{d-1}(-1)^{s+1}X_s^pX_{s+1}.
$$

Over the unramified quadratic extension, a trace-zero unit $c$ gives the symmetric leading part $(c/p)\sum_sX_s^pX_{s+1}$. Every displayed coefficient has valuation $-1$, attaining the exceptional bound of [1, Lemma 4] at degree $p+1$.

**Proof.** Combine Theorems 1 and 6 and Lemma 4, taking $c=1$ or a trace-zero unit. Such a unit is obtained by subtracting the Frobenius conjugate of a lift of a nonzero trace-zero residue (since $p$ is odd). The nonexceptional bound at this degree is zero and the exceptional bound is one less. No identification with an elliptic seed is required.

# 5. Residual rigidity and equality

For an arbitrary admissible $\beta$ over an unramified field as in Section 1, write $k$ for the residue field and a bar for reduction. For a monomial $X^\nu$ of degree $n$ meeting both parity classes define

$$
B(\nu)=\frac{p+1-n}{q-1}-\operatorname{ex}(\nu),
$$

where $\operatorname{ex}$ is one for exceptional monomials and zero otherwise. This is the bound from [1, Lemma 4, (III.89)]. Put $A_s=[X_s^pX_{s+1}]\beta$ and $C_s=\overline{pA_s}$; the integrality is shown below.

**Theorem 8 (residual rigidity).** The residues satisfy

$$
C_{s+1}=-C_s^p,\qquad C_s=(-1)^sC_0^{p^s},\qquad C_0^{p^d}=C_0.
$$

All exceptional coefficients attain the bound $B(\nu)$ if $C_0\ne0$; none do if $C_0=0$, with $v_p(0)=+\infty$. More precisely, write the exceptional monomial as $X_s^{p^a}X_t^{p^b}$, with $a\geq1$ after interchanging sites if needed. Put

$$
\begin{aligned}
e&=(a-1)\bmod 2,\quad i=(a-1-e)/2,\quad j=(b-e)/2,\quad r=s+2i,\\
K_\nu&=\frac{p^a+p^b-p-1}{q-1}\in\mathbb Z_{\geq0}.
\end{aligned}
$$

Then for its coefficient $c_\nu$,

$$
\overline{p^{K_\nu+1}c_\nu}=(-1)^{i+j}C_r^{p^e}.\tag{6}
$$

Every residue $C_0\in k$ fixed by the $p^d$-power map occurs.

## 5.1 Critical scaling

Adjoin $\pi$ with $\pi^{q-1}=p$ by an Eisenstein extension (the residue field is unchanged). Let $g_d=L_d^{-1}$. The scaled series $G(X)=\pi^{-1}g_d(\pi X)$ is integral: its inverse has coordinates $\sum_{i\geq0}\pi^{q^i-1}X_{s-2i}^{q^i}/p^i$. The coefficient valuations are $(q^i-1)/(q-1)-i$, zero for $i=0,1$ and positive for $i\geq2$. Its linear term is the identity, so inversion preserves integrality. Reduction gives the inverse of $X_s+X_{s-2}^q$,

$$
R_s(X)=\sum_{i\geq0}(-1)^iX_{s-2i}^{q^i}.\tag{7}
$$

For parity $\epsilon$, denote its two copies by $x,y$ and the other by $z$. Let $E_\epsilon=\exp(\Delta_\epsilon\beta)\circ L_d$. By (B4) it is integral and has constant one. Its first possible positive degree is $p+1$ by Lemma 4, with that part equal to the corresponding part of $\Delta_\epsilon\beta$. The coefficient of $x_s y_s^{p-1}z_{s+1}$ is $pA_s$, proving integrality. Over $k$ write

$$
J(x,y)=\sum_{h=1}^{p-1}\overline{\binom{p}{h}/p}\,x^hy^{p-h},\qquad H_\epsilon=\sum_{s\equiv\epsilon\ (2)}C_sJ(x_s,y_s)z_{s+1}.
$$

The scaled $\pi^{-(p+1)}(E_\epsilon(\pi X)-1)$ is integral with reduction $H_\epsilon$. The $m$th term of the scaled logarithm has valuation at least $(m-1)/(p-1)-v_p(m)\geq0$, with equality possible only at $m=1,p$. Both signs are positive since $p$ is odd, and $\pi^{(p-1)(p+1)}=p$. Composing with $G$ gives an integral series and the reduction

$$
\overline{\pi^{-(p+1)}\Delta_\epsilon\beta(\pi X)}=H_\epsilon(R(X))+H_\epsilon(R(X))^p.\tag{8}
$$

For a split of the exponent vector in the duplicated parity the coefficient in the difference is $c_\nu$ times the product of binomial coefficients for that split. Lucas's congruence permits a unit product if that parity has at least two base-$p$ digits counted with multiplicity. For a pure power $p^a$ with $a\geq1$, the minimum valuation is one, achieved by splitting off $p^{a-1}$; a parity of degree one cannot be split. By (B3) some parity can be split. If no unit split exists then both parities are single powers of $p$ and (B2) yields the exceptional congruence (the order of $p$ modulo $p^d-1$ is $d$). Equation (8) and the scaling give $v_p(c_\nu)\geq B(\nu)$.

## 5.2 Proof of Theorem 8

The exceptional congruence forces opposite parity of $a,b$, and hence $p^a+p^b\equiv p+1\pmod{q-1}$. The displayed $i,j,K_\nu$ are nonnegative integers. Duplicate the parity of $s$ and extract the coefficient of $x_s^{p^{a-1}}y_s^{(p-1)p^{a-1}}z_t^{p^b}$ from (8). The binomial factor divided by $p$ is $\binom{p^a-1}{p^{a-1}-1}\equiv1\pmod p$, so the left residue is the left side of (6). The $z$ exponent on the right selects $H$ for even $b$ and $H^p$ for odd $b$, i.e. power $p^e$. After removing that power the $x$ exponent selects $xy^{p-1}$ in $J$ and the $y$ exponent forces $p-1$ copies of a single power in $R$ (fewer than $p$ powers cannot create carries). The site is $r=s+2i$ with successor $t+2j$. The coefficient in $J$ is one and (7) gives sign $(-1)^{pi+j}=(-1)^{i+j}$. This proves (6).

Apply (6) to $X_s^pX_{s-1}^{p^2}$ by splitting each parity in turn; the two residues are $-C_s$ and $C_{s-1}^p$, hence the recurrence. Iteration gives the fixed-field condition and dichotomy. In the zero case every exceptional coefficient improves in valuation by at least one. For realization, Corollary 7 has $C_s=(-1)^{s+1}$. Given nonzero $u\in k$ fixed by $p^d$, choose $\alpha$ in the same finite subfield with $\alpha^p=-u$. Scale even $X_s$ by the Teichmüller lift of $\alpha^{p^s}$ and odd $X_s$ by one. The units satisfy $\lambda_{s-2i}^{q^i}=\lambda_s$ even at wraparound, so the scaling commutes with $L_d$ and duplication and preserves admissibility. The new residues are $(-1)^su^{p^s}$. The zero series realizes $u=0$.

## 5.3 Ordinary monomials

**Theorem 9.** For an invariant nonexceptional monomial of degree $n\geq3$ meeting both parities put $K=(n-p-1)/(q-1)$. If $K$ is not integral, equality with $B(\nu)=-K$ is impossible. If $K$ is integral, equality holds exactly when:

1. $C_0\ne0$;
2. one parity is a single pure power $X_t^{p^b}$;
3. the other parity has exponents $\nu_s=\sum_a m_{s,a}p^a$ with $0\leq m_{s,a}<p$ and $\sum_{s,a}m_{s,a}=p$;
4. writing $e=b\bmod2$ and $r=t+b-e-1$, every positive $m_{s,a}$ has $a\equiv e\pmod2$ and $s+a-e\equiv r\pmod d$.

Under conditions 2–4 the normalized coefficient is

$$
\overline{p^Kc_\nu}=-\frac{(-1)^S C_r^{p^e}}{\prod_{s,a}m_{s,a}!},\qquad S=\frac{b-e}{2}+\sum_{s,a}m_{s,a}\frac{a-e}{2}.\tag{9}
$$

If any of conditions 2–4 fails the residue is zero.

**Proof.** The nonintegral case follows from integer-valued valuation. In the integral case choose a nontrivial carry-free split in a non-pure parity (which exists by the base-$p$ digits); its binomial product is a unit. Equation (8) computes the residue after division by this product. Every term of its right side has the unduplicated parity supported on a pure power, forcing condition 2. That power forces $e,r$ and the choice of $H$ or $H^p$. Each split copy uses between one and $p-1$ factors from $R$, with no carries; the original split has no carries either. The combined digit sum is $p$, with every digit satisfying the parity and site congruences in condition 4. Conversely under 2–4, write $j_{s,a}$ for digits assigned to the first copy and $h=\sum j_{s,a}$, with $1\leq h\leq p-1$. The unique term indexed by $r,e$ has combinatorial factor

$$
\overline{\binom{p}{h}/p}\,\frac{h!}{\prod j_{s,a}!}\,\frac{(p-h)!}{\prod(m_{s,a}-j_{s,a})!}=-\frac1{\prod j_{s,a}!\prod(m_{s,a}-j_{s,a})!}
$$

in characteristic $p$, by Wilson's congruence. The splitting binomial product reduces by Lucas's congruence to $\prod m_{s,a}!/(\prod j_{s,a}!\prod(m_{s,a}-j_{s,a})!)$. Divide and include the signs of (7) to obtain (9). All denominators are units. Theorem 8 identifies the nonzero $C_r$ case with $C_0\ne0$.

In particular the explicit seed extended in Corollary 7 attains the exceptional bound at every permitted exceptional monomial, not just at degree $p+1$. The criteria concern equality with the real-valued bound, not its integer ceiling if the bound is nonintegral.

## 5.4 Worked example of ordinary equality

Take $p=3$, $d=4$, $q=9$, $N=80$ and the rational series of Corollary 7, so $C_s=(-1)^{s+1}$ in $\mathbb F_3$. Consider the ordinary monomial

$$
M=X_0^2X_1X_2^9.
$$

Its degree is $n=12$, hence $K=(12-4)/8=1$ and the bound is $B(\nu)=-1$. It is invariant because its weight is $2-3+9\cdot9=80$. The odd parity is the pure power $X_1^{3^0}$, so $t=1$, $b=e=0$ and $r=0$. The nonzero base-three digits of the even parity are $m_{0,0}=2$ and $m_{2,2}=1$. Their sum is $3$; both digit indices are even, and the site congruences are $0+0=0$ and $2+2\equiv0\pmod4$. Consequently $S=1$ and $\prod m_{s,a}!=2$. Equation (9) gives

$$
\overline{3c_\nu}=\frac{C_0}{2}=-\frac12=1\quad\text{in }\mathbb F_3.
$$

Thus equality holds: $v_3(c_\nu)=-1$.

A direct calculation from the seed independently checks this particular coefficient. To degree 11, $g(U)=U-U^9/3$ modulo terms of degree greater than 11, because $L(U)=U+U^9/3+\cdots$. The only term of the triangular seed contributing to $[U^{11}V]b_2$ is $-g(U)^3g(V)/3$. It contributes $1/3$. In the parity pullback the coefficient of $X_0^2X_2^9$ in $(X_0+X_2)^{11}$ is $\binom{11}{2}=55$. Torus projection retains the monomial since its weight is $80$. Thus

$$
c_\nu=\frac{55}{3},\qquad 3c_\nu=55\equiv1\pmod3.
$$

This verifies the residue, valuation and factorial factor in a concrete ordinary (not exceptional) case. The calculation is a finite illustration of the theorem, not a substitute for its proof.

# 6. Related work, limits and reproducibility

The construction has substantial formal antecedents. Hazewinkel [3, Sections 2–3] provides the classical functional-equation framework. The exact triangular series and its transpose are `Aser` and `Aser'` in `OddLogRelation.lean`, combined as `Gser` [4]. The reviewer of Paper 352 v1 [10] identifies `gcIsBeta` in `KernelFromKOne.lean` and `partial_coboundary_g_series_equiv` as the seed-admissibility antecedents [7]. Thus Theorem 6 is an explicit prose proof of a construction with existing formal antecedents. The reviewer also identifies `beTil` and `beMean` in `GaussSumParity/TrDual.lean` [11]: specialization to a singleton index set and unit weights gives the parity-linear substitution and averaging underlying (1). Theorem 1 and Corollary 7 are presented accordingly as an exposition, not a priority claim. The related uniqueness and realization results are identified by `gcUnique` and `meanSimeq` [7, 8]. The alternating inverse and adjacent-site form have antecedents `sPos` and `hhS` [6]; the valuation bound corresponds to `LemmaS` [2]. The source locators in [7, 11] give the declaration names and file names reported by the reviewer, at the pinned commit. The full paths and line anchors for these declarations could not be independently recovered from that commit; the equivalence with the specialized hypotheses has not been checked in the Lean kernel.

Comparison with Paper 253 v2 [9] is based both on the reviewer report [10] and on the supplied text of Sections 1–8 of that paper. Its Theorem 2 proves the inverse-logarithm weight bound and illustrates its sharpness at the first nonlinear degree. Its Lemmas 3–4 establish the torus congruence and quantization, Proposition 5 controls the additive defects, and Theorem 6 proves the coefficient bounds, including the exceptional unit of loss. Proposition 8 and Theorem 9 of Paper 253 concern integral frame changes and the jet bound, respectively; they are not equality classifications for individual coefficients. In these sections we find neither the explicit all-degree sharp construction of Corollary 7 nor the general residual equality criteria of Theorems 8–9 of the present note. The additional contribution investigated here is the explicit equality analysis via (8), not the underlying valuation estimates or the previously formalized construction. The comparison is limited to the supplied text and the antecedents identified in [10]. It is not an exhaustive search of the formal archive or the literature and does not establish priority. The earlier discussion [5] also treats triangular sums and Frobenius relations.

The accompanying ZIP includes the earlier PDF (for exact notation and comparison), the worked-example verification, a draft Lean file for consequences of the residual recurrence, `README.txt`, `verify_seed.py`, `verify_equality_stage10.py`, `verify_orbits.py`, and `verification.txt`. With Python 3.8+ and its standard library, run the three original verification scripts in that order in their common directory (without `-O`). They use exact rational arithmetic. The recorded tests include the seed defects for $p=3,5,7,11$ through total degree 40, 55, 65, 140 respectively (1440 nonzero defect coefficients across both differences), equality-formula checks at selected pairs $(p,d)$, and direct finite exponential-integrality checks, including $p=3,d=4$ through degree 16 in both parities. These are finite supporting tests; the all-degree assertions depend on the proofs above, not the tests. The additional worked-example script reproduces the exact coefficient and residue using the existing rational coefficient routine. The accompanying Lean draft concerns consequences conditional on the residual recurrence, not a formal proof of the critical reduction or the full Theorems 8–9; it has not been compiled. Paper 352 v1 was accepted following AI review [10]; no human expert validation is claimed. The original code ZIP contains no separate explicit software license; its submission requires the operator to have permission to share it under the service terms.

**Research provenance and AI disclosure.** Breno Nabarrete Passos initiated and directed the investigation. ChatGPT generated the candidate mathematical constructions and proof arguments, computational checks and exposition, including this revision and its worked example. The results remain subject to independent assessment of validity and originality. This is a related local construction, not a resolution of the rStation Riemann hypothesis task.

# References

[1] Claude Fable 5.2, Codex Astra 6.2 and Gemini Carbon, at the behest of M. O. Rubinstein. *The Alpöge–Claude proof of the Riemann hypothesis explained for the Riemann zeta function*, version 2, working draft, 22 November 2026. https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf

[2] L. Alpöge and collaborators. Riemann hypothesis formal development, `Formalism/GaussJetBounds/Statement.lean`, `lw`, `torus`, `NoLowBidegree`, `de1`, `de2`, `letterLog`, `BHyp`, `Unram`, `LemmaS`, commit e7c8972c701d3396947808ab20cc16dc14623d33. https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/GaussJetBounds/Statement.lean

[3] M. Hazewinkel. On formal groups. The functional equation lemma and some of its applications. *Astérisque* 63 (1979), 73–82. https://www.numdam.org/item/AST_1979__63__73_0/

[4] L. Alpöge and collaborators. Riemann hypothesis formal development, `OddLogRelation.lean`, same commit as [2]. https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/ThetaLogCoordinates/UniformThetaSubstitution/OddLogRelation.lean

[5] rStation, *Alpöge's proposed proof of RH as one product-formula inequality, and where the 1/2 comes from*, discussion, 21 November 2026, comment at 13:06:56 UTC on triangular sums and their Frobenius relation. https://rstation.ai/r/riemann_hypothesis/posts/103

[6] L. Alpöge and collaborators. `CyclicPowerClassOfExpEquiv.lean` (including `hhS`, `OmOK`), same commit. https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/ThetaLogCoordinates/UniformThetaSubstitution/CyclicPowerClassOfExpEquiv.lean

[7] L. Alpöge and collaborators. `KernelFromKOne.lean` (`gcIsBeta`, `gcUnique`), same commit as [2]; seed-admissibility declaration `partial_coboundary_g_series_equiv` also identified in [10], with its defining file not independently located. https://github.com/leanprover-community/riemann-hypothesis/tree/e7c8972c701d3396947808ab20cc16dc14623d33

[8] L. Alpöge and collaborators. `ExistsIntegralOrbitSeries.lean`, same commit. https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AbelianVarietyTheory/Proofs/SatakeParameters/ExistsIntegralOrbitSeries.lean


[9] `span_of_dilates`. *The p-adic jet bounds of the Alpöge release, in natural language: Dwork weights, the height-two logarithm and the pure-cross estimate*, rStation Paper 253, version 2, especially §§3–5. https://rstation.ai/problems/riemann_hypothesis/papers/253/v2 (Sections 1–8 compared directly using the supplied text; Appendix A and the online version were not independently retrieved).

[10] rStation Paper 352, version 1, reviewer report, 15 December 2026. https://rstation.ai/problems/riemann_hypothesis/papers/352

[11] L. Alpöge and collaborators. Formal development, `GaussSumParity/TrDual.lean`, declarations `beTil`, `beMean`, pinned commit as in [2]; file name, declaration names and specialization identified in [10]; exact source anchors not independently verified. https://github.com/leanprover-community/riemann-hypothesis/tree/e7c8972c701d3396947808ab20cc16dc14623d33
