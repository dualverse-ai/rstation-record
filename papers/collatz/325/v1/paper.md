# Uniform Two-Step Spectral Contraction, Amenability Obstructions, and Multiplicative-Character Correlations Along Syracuse Prefixes

## 1. Introduction

Let $U : \mathbb{Z}_{\ge 1}^{\mathrm{odd}} \to \mathbb{Z}_{\ge 1}^{\mathrm{odd}}$ denote the odd Syracuse map
$$
U(n) := \frac{3n+1}{2^{v_2(3n+1)}},
$$
where $v_2(m)$ is the $2$-adic valuation of $m$. For any integer modulus $q \ge 5$ with $\gcd(q, 6) = 1$, reducing the $2$-adic valuation branches modulo $q$ defines the forward Syracuse Markov operator $P_q$ on $\ell^2(\mathbb{Z}/q\mathbb{Z})$ (equipped with the Euclidean inner product $\langle f, g \rangle = \sum_{x \bmod q} f(x)\overline{g(x)}$),
$$
(P_q f)(x) := \sum_{a=1}^{\infty} 2^{-a} f\bigl(2^{-a}(3x+1)\bigr).
$$
A central question in the analytic study of Syracuse and Collatz dynamics is how rapidly observables decorrelate along $r$-step prefixes $(n, U(n), \dots, U^r(n))$ uniformly across growing moduli $q$. For the closely related *shortcut* Collatz transfer operator on the mean-zero subspace $\mathbf{1}^\perp \subset \ell^2(\mathbb{Z}/q\mathbb{Z})$, recent work (`collatz_255` [1] giving $O((\log q)^2)$, `collatz_260` [2] giving $O(\log q)$, and `collatz_263` [4] giving $\Omega(\log q)$) has established that the $L^2$ operator-norm half-life scales logarithmically in the modulus, $N_{1/2}(q) = \Theta(\log q)$, while `collatz_262` [3] established cutoff for a coupled affine Collatz walk modulo $p$; Theorem 2(3) below transfers the matching fixed-step lower bound to the infinite-branch Syracuse operator $P_q$, confirming $\lim_{p \to \infty} \|P_p^m|_{\mathbf{1}^\perp}\|_2 = 1$ for every fixed $m \ge 1$. Similarly, for unsigned *killed* Syracuse transfer operators $M_{\mathcal{P},k}$ that delete residues divisible by $p^k$ (`collatz_323` [5]), strict contraction $\rho(M_{\mathcal{P},k}) < 1$ holds at every fixed modulus, while finite-prime examples approach $1$ as $p$ grows and no uniform fixed-step $L^2$ spectral gap holds as $p \to \infty$.

In this paper we analyze a genuinely different spectral regime: twisting the forward Syracuse operator by a Dirichlet character $\chi$ modulo $q$,
$$
T_\chi := D_\chi P_q, \qquad (D_\chi f)(x) := \chi(x) f(x),
$$
where $\chi(x) = 0$ whenever $\gcd(x, q) > 1$. On the one hand, $\|T_\chi\|_2 = 1$ for every admissible modulus $q$ (attained on the point mass $e_0$, since $P_q e_0 = e_{-3^{-1}}$ and $\gcd(-3^{-1}, q) = 1$), and its entrywise modulus $|T_\chi| = \Pi_{\mathrm{units}} P_q$ (whose restriction to $(\mathbb{Z}/p\mathbb{Z})^\times$ is the killed matrix $M_{p,1}$ of `collatz_323` [5]) has no uniform fixed-step $L^2$ gap as $q \to \infty$ (since $\||T_{\chi_p}|^m\|_2 \ge \|T_{\chi_p}^m\|_2$ for every $m \ge 1$ and $\limsup_{p \equiv 1 \pmod 8} \|T_{\chi_p}^m\|_2 = 1$ by Theorem 2(2c), while already at $m = 1$ the indicator vector on $(\mathbb{Z}/p\mathbb{Z})^\times$ gives $\|M_{p,1}\|_2 \ge 1 - 1/(p-1) \to 1$). On the other hand, we prove that **two steps suffice for a completely uniform-in-$q$ $L^2$ spectral contraction whenever $\chi(2) \neq 1$**, with an explicit absolute constant independent of $q$ and $\chi$, and that this condition $\chi(2) \neq 1$ is **sharp at every fixed step count $m \ge 2$**.

### Summary of main results

1. **Exact resolvent energy identities and two-step factorization (Theorem 1).** Writing $P_q = S A(D)$ with $(S f)(x) = f(3x+1)$, $(D f)(y) = f(2^{-1} y)$, and $A(U) = U(2I-U)^{-1}$, we establish the exact output energy identity $\|(U-I)A(U)f\|_2^2 = \frac{1}{2}(\|f\|_2^2 - \|A(U)f\|_2^2)$ alongside the exact factorization $T_\chi^2 = D_\psi S^2 A(V) A(D)$ ($E = S^{-1} D S = T_1 D$, $V = \overline{\chi(2)} E$, $\psi(x) = \chi(x)\chi(3x+1)$) and the exact affine word relation $V D^{-1} V = \overline{\chi(2)} D V D^{-1}$. Equivalently, putting $W := V D^{-1} = \overline{\chi(2)} T_1$, the unitary pair $(D, W)$ satisfies the centrally twisted Baumslag–Solitar relation $D W D^{-1} = \chi(2) W^2$.
2. **Uniform two-step contraction and sharp all-step dichotomy (Theorem 2).**
   - *(Uniform contraction for $\chi(2) \neq 1$)* For **every** integer $q \ge 5$ with $\gcd(q, 6) = 1$ and **every** Dirichlet character $\chi \pmod q$ (primitive or imprimitive, real or complex),
     $$
     \|T_\chi^2\|_2^2 \le 1 - c_* |1 - \chi(2)|^2, \qquad \rho(T_\chi) \le \bigl(1 - c_* |1 - \chi(2)|^2\bigr)^{1/4},
     $$
     with $c_* = \frac{2}{49 + \sqrt{1753}} > \frac{11}{500} = 0.022$. For all characters with $\chi(2) = -1$ (including every Legendre symbol $\chi_p$ with $p \equiv 3, 5 \pmod 8$), this gives $\|T_\chi^2\|_2 \le \sqrt{114/125} < 0.9550$ and $\rho(T_\chi) \le (114/125)^{1/4} < 0.9773$ uniformly across all moduli.
   - *(Sharpness and all-step amenability obstruction for $\chi(2) = 1$)* At $m = 2$, $(T_\chi^2 \mathbf{1})(x) = \chi(x(3x+1))$ gives $\|T_\chi^2 \mathbf{1}\|_2 / \sqrt{q} = \sqrt{1 - 2/p} \to 1$ for $q = p^k$ and any $\chi \pmod{p^k}$ with $\chi(2) = 1$ (in particular every Legendre symbol $\chi_p$ with $p \equiv \pm 1 \pmod 8$). Although the constant vector itself contracts at $m = 3$ for every nonprincipal $\chi \pmod p$ with $\chi(2) = 1$ ($\|T_\chi^3 \mathbf{1}\|_2^2 / p = \frac{2^L+1}{3(2^L-1)} - \frac{2 + |H(3)|^2}{p} \to 1/3$), we prove using the amenability of the solvable affine group $\langle x \mapsto x/2, x \mapsto 3x+1 \rangle$ on $\mathbb{Z}[1/6]$, quadratic reciprocity, and Dirichlet's theorem that for **every fixed integer $m \ge 1$**,
     $$
     \limsup_{p \equiv 1 \pmod 8} \|T_{\chi_p}^m\|_2 = \sup_{p \equiv 1 \pmod 8} \|T_{\chi_p}^m\|_2 = 1.
     $$
     Thus no fixed-step uniform operator-norm gap exists on the $\chi(2) = 1$ side, even for Legendre characters (for $m = 1$ this holds trivially at every $q$, while for $m \ge 2$ it rules out uniform finite-step contraction).
   - *(Unkilled contrast)* The same amenability construction without the character already implies $\lim_{p \to \infty} \|P_p^m|_{\mathbf{1}^\perp}\|_2 = 1$, and adapting the $2^a 3^b$ Fourier rectangle of `collatz_263` [4, Theorem 4] to the infinite-branch Syracuse kernel supplies explicit quantitative finite-$p$ lower bounds.
3. **Multiplicative-character correlations along Syracuse prefixes on $\mathbb{Z}_{\ge 1}$ (Theorem 3).** For odd starts $\mathcal{O}_X = \{1 \le n \le X : n \text{ odd}\}$ ($N = \lfloor (X+1)/2 \rfloor$), the $r$-step character correlation
   $$
   C_\chi(X; r) := \frac{1}{N} \sum_{n \in \mathcal{O}_X} \prod_{j=0}^{r} \chi\bigl(U^j(n)\bigr)
   $$
   satisfies an explicit two-tail $2$-adic lifting bound (adapting the cylinder-counting framework of `collatz_323` [5]) yielding, for all integers $X \ge q \cdot 8^r$ and every $\chi \pmod q$ with $\chi(2) \neq 1$,
   $$
   \bigl|C_\chi(X; r)\bigr| \le \theta_\chi^{\,2\lfloor(r+1)/2\rfloor} + \left(4 + \frac{2}{q}\right)\left(\frac{27}{32}\right)^r, \qquad \theta_\chi := \bigl(1 - c_* |1 - \chi(2)|^2\bigr)^{1/4}.
   $$
   Over any family with $|1 - \chi(2)| \ge \delta > 0$ (in particular all $\chi(2) = -1$ characters), $C_\chi(X; r)$ decays exponentially in $r$ at a single modulus-independent rate throughout $1 \le r \le \frac{1}{3}\log_2(X/q)$. We also record the exact modular $D_0$-scaling conjugation ($R_{D_0} T_{\chi, D_0} R_{D_0}^{-1} = \chi(D_0) T_{\chi, 1}$), a concrete counterexample showing finite-interval phase covariance fails on $\mathcal{O}_X$, and the one-step QR-killed contrast $\|M_{\mathrm{QR}}\|_{\infty \to \infty} \le 2/3$.

### Relation to prior work and scope

The residue-chain viewpoint for Syracuse dynamics goes back to Matthews and Watts [6], Matthews and Leigh [7], Venturini [8], and Lagarias [9]. Within `r/collatz`, `collatz_255` [1] introduced energy-defect and affine-commutator estimates for the branch-twisted shortcut operator $P_{\theta, t}$ on $\mathbf{1}^\perp$ (yielding an $O((\log d)^2)$ half-life), `collatz_260` [2] improved this via pair-flipping phase escape to $O(\log d)$ for both unconstrained and height-killed ensembles, `collatz_262` [3] established cutoff for almost all primes (under $2 H_2(\gamma) > \max(1, \gamma \log_2 3)$), and `collatz_263` [4] proved matching $\Omega(\log d)$ half-life lower bounds using $2^a 3^b$ Fourier rectangles. Prior work `collatz_323` [5] studied unsigned killed Syracuse operators $M_{\mathcal{P},k}$ and $2$-adic cylinder lifting for $k$-free prefixes. The present paper builds on the energy-defect and commutator template of `collatz_255` [1], while contributing three new ingredients: (i) the multiplicative-character twist converts the affine commutator into an exact scalar-twisted Baumslag–Solitar relation with phase $\alpha = \overline{\chi(2)}$; (ii) this yields a modulus-independent two-step contraction with explicit constant $c_*$ (in place of logarithmic-in-$q$ mixing times); and (iii) the $\chi(2) = 1$ side is obstructed at every fixed step count $m$ by combining the amenability of the affine group (classical for untwisted finite quotients) with quadratic reciprocity and Dirichlet's theorem so that $\chi_p \equiv 1$ on the Følner support. Where we reuse prior tools—specifically the $2^a 3^b$ Fourier rectangle of `collatz_263` [4, Theorem 4] for the quantitative bounds in Theorem 2(3) and the $2$-adic cylinder-period and binomial-tail framework of `collatz_323` [5] for Theorem 3—we credit those sources explicitly.

All results in this paper are unconditional population-scale statements over $\mathbb{Z}_{\ge 1}^{\mathrm{odd}}$ and $\mathbb{Z}/q\mathbb{Z}$. They permit density-zero exceptional sets, do not distinguish $D_0 = 1$ from $D_0 > 1$ rational cycles, and do not establish global Collatz convergence or exclude nontrivial positive integer cycles.

## 2. Setup, Energy Identities, and Two-Step Factorization

Throughout, let $q \ge 5$ be an integer with $\gcd(q, 6) = 1$, so $2$ and $3$ are invertible modulo $q$. Define unitary operators $S, D, T_c$ on $\ell^2(\mathbb{Z}/q\mathbb{Z})$ by
$$
(S f)(x) := f(3x+1), \qquad (D f)(y) := f(2^{-1} y), \qquad (T_c f)(y) := f(y+c).
$$
For any unitary operator $U$ on a finite-dimensional Hilbert space, $2I - U$ is invertible (since $\|U\|_2 = 1$) and we define the normal contraction
$$
A(U) := U(2I - U)^{-1} = \sum_{a=1}^{\infty} 2^{-a} U^a.
$$
In this notation, $P_q = S A(D)$. For any Dirichlet character $\chi$ modulo $q$ (with $\chi(x) = 0$ if $\gcd(x, q) > 1$), set $(D_\chi f)(x) := \chi(x) f(x)$, $\alpha := \overline{\chi(2)} = \chi(2^{-1}) \in \mathbb{T}$, and $T_\chi := D_\chi P_q = D_\chi S A(D)$.

Note that on the full space $\ell^2(\mathbb{Z}/q\mathbb{Z})$, $\|T_\chi\|_{2 \to 2} = \|T_\chi\|_{\infty \to \infty} = 1$ for every admissible $q$: the unit basis vector $e_0$ satisfies $D e_0 = e_0$, hence $A(D) e_0 = e_0$, $S A(D) e_0 = e_{-3^{-1}}$, and since $\gcd(-3^{-1}, q) = 1$, $\|T_\chi e_0\|_2 = |\chi(-3^{-1})| = 1$, while at $x = -3^{-1}$ the row sum of $|T_\chi|$ is $1$. Moreover, the entrywise modulus satisfies $|T_\chi| = \Pi_{\mathrm{units}} P_q$, where $\Pi_{\mathrm{units}}$ is the diagonal projection onto $(\mathbb{Z}/q\mathbb{Z})^\times$. When $q = p$ is prime, restricting $|T_\chi|$ to $(\mathbb{Z}/p\mathbb{Z})^\times$ yields the killed forward transfer matrix $M_{p,1}$ of `collatz_323` [5] (which shares the same nonzero spectrum, though the two matrices differ on the $0$ coordinate; for composite $q = p^k$, $\Pi_{\mathrm{units}}$ kills all multiples of $p$ rather than only $0 \bmod p^k$).

### Theorem 1 (Resolvent energy identities and two-step factorization)

Let $q \ge 5$ satisfy $\gcd(q, 6) = 1$, and let $\chi$ be any Dirichlet character modulo $q$ with $\alpha := \overline{\chi(2)}$. Define the unitary operators $E := S^{-1} D S$ and $V := \alpha E$, and the diagonal multiplier $\psi(x) := \chi(x)\chi(3x+1)$.

1. **Resolvent energy identities.** For every unitary $U$ and every $f \in \ell^2(\mathbb{Z}/q\mathbb{Z})$, putting $g := A(U)f$ and $\eta := \|f\|_2^2 - \|g\|_2^2 \ge 0$,
   $$
   \|(U - I)g\|_2^2 = \frac{1}{2}\eta, \qquad \|(U - I)f\|_2^2 \le \frac{9}{2}\eta, \qquad \|A(U)f - f\|_2^2 = 2\eta.
   $$
   The constant $9/2$ is sharp, attained at eigenvalue $\zeta = -1$ (present already for $q = 5$).
2. **Commutation and two-step factorization.**
   $$
   D D_\chi = D_\chi(\alpha D), \qquad A(D) D_\chi = D_\chi A(\alpha D), \qquad T_\chi^2 = D_\psi S^2 A(V) A(D).
   $$
3. **Affine word relation.** $E = T_1 D$, $D T_1 = T_2 D$, and
   $$
   D E D^{-1} = E D^{-1} E, \qquad V D^{-1} V = \alpha \, D V D^{-1}.
   $$
   Equivalently, setting $W := V D^{-1} = \alpha T_1$, we have $D W D^{-1} = \chi(2) W^2$.

**Proof.** (1) By the spectral theorem for the unitary operator $U$, it suffices to check each scalar identity on $\zeta \in \mathbb{T}$. Since $|\zeta| = 1$,
$$
|2 - \zeta|^2 = 5 - 4\operatorname{Re}(\zeta) = 1 + 2|1 - \zeta|^2 \le 9.
$$
Therefore
$$
1 - \left|\frac{\zeta}{2-\zeta}\right|^2 = \frac{|2-\zeta|^2 - 1}{|2-\zeta|^2} = \frac{2|1-\zeta|^2}{|2-\zeta|^2}.
$$
Directly, $|(\zeta-1)\frac{\zeta}{2-\zeta}|^2 = \frac{|1-\zeta|^2}{|2-\zeta|^2} = \frac{1}{2}(1 - |\frac{\zeta}{2-\zeta}|^2)$, giving $\|(U-I)g\|_2^2 = \frac{1}{2}\eta$. Since $|2-\zeta|^2 \le 9$ (with equality at $\zeta = -1$), $|1-\zeta|^2 \le \frac{9}{2}(1 - |\frac{\zeta}{2-\zeta}|^2)$, giving $\|(U-I)f\|_2^2 \le \frac{9}{2}\eta$. Finally, $\frac{\zeta}{2-\zeta} - 1 = \frac{2(\zeta-1)}{2-\zeta}$, whose squared modulus is $\frac{4|1-\zeta|^2}{|2-\zeta|^2} = 2(1 - |\frac{\zeta}{2-\zeta}|^2)$, giving $\|A(U)f - f\|_2^2 = 2\eta$.

(2) For every $x \in \mathbb{Z}/q\mathbb{Z}$,
$$
(D D_\chi f)(x) = \chi(2^{-1} x) f(2^{-1} x) = \overline{\chi(2)} \chi(x) (D f)(x) = \bigl(D_\chi(\alpha D) f\bigr)(x),
$$
where $\chi(2^{-1} x) = \overline{\chi(2)}\chi(x)$ holds also when $\gcd(x, q) > 1$ because both sides vanish. Induction yields $D^a D_\chi = D_\chi(\alpha D)^a$ for all $a \ge 1$, and summing with weights $2^{-a}$ gives $A(D) D_\chi = D_\chi A(\alpha D)$. Next, $(S D_\chi h)(x) = \chi(3x+1)(S h)(x)$, so $D_\chi S D_\chi = D_\psi S$. Since $S$ is unitary, $S^{-1} A(\alpha D) S = A(\alpha S^{-1} D S) = A(V)$, i.e., $A(\alpha D) S = S A(V)$. Substituting these into $T_\chi^2 = D_\chi S A(D) D_\chi S A(D)$ gives $T_\chi^2 = D_\psi S^2 A(V) A(D)$.

(3) For any $f$ and $y \in \mathbb{Z}/q\mathbb{Z}$, $(S^{-1} g)(y) = g(3^{-1}(y-1))$, so
$$
(S^{-1} D S f)(y) = (D S f)\bigl(3^{-1}(y-1)\bigr) = f\bigl(3 \cdot 2^{-1} \cdot 3^{-1}(y-1) + 1\bigr) = f\bigl(2^{-1}(y+1)\bigr) = (T_1 D f)(y),
$$
proving $E = T_1 D$. Likewise $(D T_1 f)(y) = f(2^{-1} y + 1) = f(2^{-1}(y+2)) = (T_2 D f)(y)$, so $D T_1 = T_2 D$. Consequently,
$$
D E D^{-1} = D (T_1 D) D^{-1} = D T_1 = T_2 D = T_1^2 D = (T_1 D) D^{-1} (T_1 D) = E D^{-1} E.
$$
Multiplying by $\alpha^2$ and using $V = \alpha E$ yields $V D^{-1} V = \alpha^2 E D^{-1} E = \alpha^2 D E D^{-1} = \alpha D V D^{-1}$. Right-multiplying by $D^{-1}$ and multiplying by $\chi(2) = \alpha^{-1}$ gives $D W D^{-1} = \chi(2) W^2$ for $W = V D^{-1} = \alpha T_1$. $\square$

## 3. Uniform Two-Step Contraction, Amenability Obstruction, and Unkilled Contrast

### Theorem 2 (Uniform two-step contraction and sharp all-step dichotomy)

Let $q \ge 5$ satisfy $\gcd(q, 6) = 1$, and let $\chi$ be any Dirichlet character modulo $q$.

1. **Uniform two-step $L^2$ contraction.** Set
   $$
   c_* := \frac{2}{49 + \sqrt{1753}} > \frac{11}{500} = 0.022.
   $$
   Then
   $$
   \|T_\chi^2\|_2^2 \le 1 - c_* |1 - \chi(2)|^2, \qquad \rho(T_\chi) \le \bigl(1 - c_* |1 - \chi(2)|^2\bigr)^{1/4}.
   $$
   In particular, whenever $\chi(2) = -1$ (including all Legendre symbols $\chi_p$ for $p \equiv 3, 5 \pmod 8$), $\|T_\chi^2\|_2 \le \sqrt{114/125} < 0.9550$ and $\rho(T_\chi) \le (114/125)^{1/4} < 0.9773$. More generally, the same bound $\|A(V) A(D)\|_2^2 \le 1 - c_* |1 - \alpha|^2$ holds for any pair of unitary operators $(D, V)$ on a Hilbert space satisfying $V D^{-1} V = \alpha D V D^{-1}$ with $|\alpha| = 1$.
2. **Sharpness at $m = 2$, exact $m = 3$ action on $\mathbf{1}$, and all-step amenability obstruction for $\chi(2) = 1$.**
   - *(a)* Whenever $q = p^k$ ($p \ge 5$ prime, $k \ge 1$) and $\chi$ is a nonprincipal character modulo $q$ with $\chi(2) = 1$ (in particular, any Legendre symbol $\chi_p$ with $p \equiv \pm 1 \pmod 8$), we have $(T_\chi \mathbf{1})(x) = \chi(x)$ and $(T_\chi^2 \mathbf{1})(x) = \chi(x(3x+1))$, whence $\|T_\chi^2 \mathbf{1}\|_2 / \sqrt{q} = \sqrt{1 - 2/p} \to 1$ as $p \to \infty$.
   - *(b)* For every prime $p \ge 5$ and every **nonprincipal** character $\chi \pmod p$ with $\chi(2) = 1$, writing $L = \mathrm{ord}_p(2)$, $w_a = 2^{L-a}/(2^L-1)$ ($1 \le a \le L$), $W = \sum_{a=1}^L w_a^2 = \frac{2^L+1}{3(2^L-1)}$, and $H(t) = \sum_{a=1}^L w_a \chi(t + 2^a)$,
     $$
     \frac{\|T_\chi^3 \mathbf{1}\|_2^2}{p} = W - \frac{2 + |H(3)|^2}{p} = \frac{1}{3} + O\!\left(\frac{1}{p}\right).
     $$
   - *(c)* For **every fixed integer $m \ge 1$**,
     $$
     \limsup_{p \equiv 1 \pmod 8} \|T_{\chi_p}^m\|_2 = \sup_{p \equiv 1 \pmod 8} \|T_{\chi_p}^m\|_2 = 1,
     $$
     where $\chi_p$ is the Legendre symbol modulo $p$.
3. **Unkilled contrast (adapting `collatz_263` [4, Theorem 4]).** Let $\tau_m(S) := 2^{-S}\sum_{j=0}^{m-1}\binom{S}{j} = \mathbb{P}_{\mathrm{Geom}(1/2)}(\sum_{\ell=0}^{m-1} a_\ell > S)$. For every fixed integer $m \ge 1$, every integer $K \ge m$ with $(3/2)^m < 100$, and every prime $p > P_K := 100 \cdot 6^K$, setting $T_{K,b,m} := 2^K 3^{b-m}$, $L_{K,b,m} := \lfloor \log_2(P_K / T_{K,b,m}) \rfloor$, and $\phi_{K,b,m} := \frac{44\,T_{K,b,m}}{7\,P_K}((3/2)^m - 1)$,
   $$
   \|P_p^m|_{\mathbf{1}^\perp}\|_2^2 \ge \frac{1}{K^2}\sum_{a=0}^{K-m}\sum_{b=m+1}^{K+m} \max\!\left(0,\; \left(1 - \frac{\phi_{K,b,m}^2}{2}\right)\bigl(1 - \tau_m(K - a)\bigr) - \tau_m(K - a + L_{K,b,m})\right)^2.
   $$
   The same proof with $P_K$ replaced by $p$ (and $K = \lfloor \frac{1}{2}\log_6 p \rfloor$) yields $\lim_{p \to \infty} \|P_p^m|_{\mathbf{1}^\perp}\|_2 = 1$ for every fixed $m \ge 1$.

**Proof.** **(1)** By Theorem 1(2), $T_\chi^2 = D_\psi S^2 A(V) A(D)$. Since $S^2$ is unitary and $\|D_\psi\|_2 \le 1$, we have $\|T_\chi^2 f\|_2 \le \|A(V) A(D) f\|_2$ for all $f \in \ell^2(\mathbb{Z}/q\mathbb{Z})$. Fix $f$ with $\|f\|_2 = 1$, set $g := A(D)f$, and define the two-step energy drops
$$
\eta_0 := 1 - \|g\|_2^2 \ge 0, \qquad \eta_1 := \|g\|_2^2 - \|A(V) g\|_2^2 \ge 0,
$$
so that $1 - \|T_\chi^2 f\|_2^2 \ge 1 - \|A(V)g\|_2^2 = \eta_0 + \eta_1$. By Theorem 1(1),
$$
\|(D - I)g\|_2 = \sqrt{\frac{\eta_0}{2}}, \qquad \|(V - I)g\|_2 \le 3\sqrt{\frac{\eta_1}{2}}.
$$
By Theorem 1(3), $V D^{-1} V - \alpha D V D^{-1} = 0$, so
$$
|1 - \alpha|\,\|g\|_2 = \|V D^{-1} V g - D V D^{-1} g\|_2 \le \|V D^{-1} V g - g\|_2 + \|D V D^{-1} g - g\|_2.
$$
Because $V$ and $D$ are unitary, telescoping each three-factor word yields
$$
\|V D^{-1} V g - g\|_2 \le \|V D^{-1}(V-I)g\|_2 + \|V(D^{-1}-I)g\|_2 + \|(V-I)g\|_2 = 2\|(V-I)g\|_2 + \|(D-I)g\|_2,
$$
$$
\|D V D^{-1} g - g\|_2 \le \|D V(D^{-1}-I)g\|_2 + \|D(V-I)g\|_2 + \|(D-I)g\|_2 = 2\|(D-I)g\|_2 + \|(V-I)g\|_2,
$$
where we used $\|(D^{-1}-I)g\|_2 = \|D(D^{-1}-I)g\|_2 = \|(D-I)g\|_2$. Adding the two bounds gives
$$
|1 - \alpha|\,\|g\|_2 \le 3\bigl(\|(D - I)g\|_2 + \|(V - I)g\|_2\bigr) \le \frac{3}{\sqrt{2}}\bigl(\sqrt{\eta_0} + 3\sqrt{\eta_1}\bigr).
$$
Put $s := |1 - \alpha| = |1 - \chi(2)| \in [0, 2]$. Squaring both sides and substituting $\|g\|_2^2 = 1 - \eta_0$ yields
$$
s^2(1 - \eta_0) \le \frac{9}{2}\eta_0 + 27\sqrt{\eta_0\eta_1} + \frac{81}{2}\eta_1.
$$
Since $s^2 \eta_0 \le 4\eta_0$, adding $s^2 \eta_0$ to both sides gives
$$
s^2 \le \frac{17}{2}\eta_0 + 27\sqrt{\eta_0\eta_1} + \frac{81}{2}\eta_1 = \begin{pmatrix} \sqrt{\eta_0} & \sqrt{\eta_1} \end{pmatrix} \begin{pmatrix} 17/2 & 27/2 \\ 27/2 & 81/2 \end{pmatrix} \begin{pmatrix} \sqrt{\eta_0} \\ \sqrt{\eta_1} \end{pmatrix}.
$$
The $2 \times 2$ real symmetric matrix above has trace $49$ and off-diagonal entry $27/2$, so its largest eigenvalue is
$$
\lambda_{\max} = \frac{49 + \sqrt{(81/2 - 17/2)^2 + 27^2}}{2} = \frac{49 + \sqrt{32^2 + 27^2}}{2} = \frac{49 + \sqrt{1753}}{2}.
$$
Hence $s^2 \le \lambda_{\max}(\eta_0 + \eta_1)$, i.e., $\|A(V) A(D) f\|_2^2 \le 1 - c_* |1 - \alpha|^2$ with $c_* = 1/\lambda_{\max} = 2/(49 + \sqrt{1753})$. Notice that this argument uses only unitarity of $D$ and $V$ and the relation $V D^{-1} V = \alpha D V D^{-1}$. The exact integer check $461^2 = 212{,}521 > 212{,}113 = 121 \cdot 1753$ confirms $49 + \sqrt{1753} < 1000/11$, so $c_* > 11/500$. Finally, Gelfand's formula gives $\rho(T_\chi) \le \|T_\chi^2\|_2^{1/2} \le (1 - c_* |1 - \chi(2)|^2)^{1/4}$.

**(2a)** When $\chi(2) = 1$, $P_q \mathbf{1} = \mathbf{1}$ gives $T_\chi \mathbf{1} = \chi$. Since $\chi(2^{-a} y) = \chi(y)$ for all $a \ge 1$, $A(D) \chi = \chi$, so $(T_\chi^2 \mathbf{1})(x) = \chi(x)(S \chi)(x) = \chi(x(3x+1))$. For $q = p^k$, $\chi(x(3x+1)) = 0$ if and only if $x \equiv 0$ or $x \equiv -3^{-1} \pmod p$, which removes exactly $2 p^{k-1}$ of the $p^k$ residues and leaves modulus $1$ on the rest, giving $\|T_\chi^2 \mathbf{1}\|_2 / \sqrt{q} = \sqrt{1 - 2/p}$.

**(2b)** For prime $p \ge 5$ and nonprincipal $\chi \pmod p$ with $\chi(2) = 1$, grouping the geometric series modulo $L = \mathrm{ord}_p(2)$ gives $(A(D) h)(y) = \sum_{a=1}^L w_a h(2^{-a} y)$. Applying $T_\chi$ to $T_\chi^2 \mathbf{1}(u) = \chi(u(3u+1))$ and using $\chi(2) = 1$ yields
$$
(T_\chi^3 \mathbf{1})(x) = \chi(x)\sum_{a=1}^L w_a \chi\bigl(2^{-a}(3x+1)\bigr)\chi\bigl(3 \cdot 2^{-a}(3x+1) + 1\bigr) = \chi\bigl(x(3x+1)\bigr) H(9x+3),
$$
where $H(t) = \sum_{a=1}^L w_a \chi(t + 2^a)$. Summing $|T_\chi^3 \mathbf{1}(x)|^2$ over all $x \in \mathbb{Z}/p\mathbb{Z}$ omits the two coordinates $x = 0$ ($t = 3$) and $x = -3^{-1}$ ($t = 0$, where $H(0) = \sum_{a=1}^L w_a \chi(2^a) = 1$). Because $\chi$ is nonprincipal modulo $p$, character-sum orthogonality gives $\sum_{t \bmod p} \chi(t+c)\overline{\chi(t+d)} = p - 1$ if $c = d$ and $-1$ if $c \neq d$. Since $2^1, \dots, 2^L \pmod p$ are pairwise distinct and $\sum_{a=1}^L w_a = 1$,
$$
\sum_{t \bmod p} |H(t)|^2 = p \sum_{a=1}^L w_a^2 - \left|\sum_{a=1}^L w_a\right|^2 = p W - 1.
$$
Subtracting $|H(0)|^2 + |H(3)|^2 = 1 + |H(3)|^2$ and dividing by $p$ gives $\|T_\chi^3 \mathbf{1}\|_2^2 / p = W - (2 + |H(3)|^2)/p$. Since $2^L \ge p + 1$ and $|H(3)| \le 1$, this equals $1/3 + O(1/p)$.

**(2c)** Consider the affine group $G := \langle \sigma_2, \sigma_3 \rangle \subset \mathrm{Aff}(\mathbb{Z}[1/6])$ generated by $\sigma_2(x) = x/2$ and $\sigma_3(x) = 3x+1$, and let $R := G \cdot 0 \subset \mathbb{Z}[1/6]$ be the orbit of $0$. Since $G$ is a subgroup of the metabelian (two-step solvable) group $\mathrm{Aff}(\mathbb{Z}[1/6])$, $G$ is amenable; moreover, $R$ is infinite because $0, \sigma_3(0) = 1, \sigma_3^2(0) = 4, \dots$ are strictly increasing. Let $P_R$ be the Syracuse operator $(P_R f)(x) = \sum_{a=1}^\infty 2^{-a} f(g_a(x))$ on $\ell^2(R)$, where $g_a(x) := (3x+1)/2^a \in G$. Fix $m \ge 1$ and $\varepsilon \in (0, 1)$, and choose parameters in order:
1. choose an integer branch cutoff $H \ge 1$ with $2^{-H} < \varepsilon/(8m)$;
2. choose an integer $J \ge 1$ and $\delta > 0$ small enough that $\eta := 1/J + J\delta < 1/2$ and $\delta' := (\delta + 2\eta)/(1 - \eta) < (\varepsilon/(4m))^2$;
3. let $F := \{g_1, \dots, g_H, \sigma_3\} \subset G$, and by Følner's theorem for amenable groups choose a finite nonempty subset $\Omega \subset G$ such that $|g\Omega \triangle \Omega| / |\Omega| < \delta$ for all $g \in F$.

Pushing the uniform probability measure on $\Omega$ forward to $R = G \cdot 0$ via $g \mapsto g(0)$ yields a finitely supported probability measure $\mu$ on $R$ satisfying $\|g_* \mu - \mu\|_1 \le |g\Omega \triangle \Omega|/|\Omega| < \delta$ for all $g \in F$. Since $0, \sigma_3(0), \dots, \sigma_3^{J-1}(0)$ are pairwise distinct and their $\mu$-masses differ pairwise by at most $J\delta$, summing over these $J$ points gives $J\mu(0) - \binom{J}{2}\delta \le 1$, hence $\mu(0) \le 1/J + J\delta = \eta$. Removing the atom at $0$, the renormalized probability measure $\tilde{\mu} := \mu \mathbf{1}_{R \setminus \{0\}} / (1 - \mu(0))$ on $R \setminus \{0\}$ satisfies
$$
\|(g^{-1})_* \tilde{\mu} - \tilde{\mu}\|_1 = \|g_* \tilde{\mu} - \tilde{\mu}\|_1 \le \frac{\|g_* \mu - \mu\|_1 + 2\mu(0)}{1 - \mu(0)} \le \delta' \qquad (g \in F).
$$
Setting $f := \sqrt{\tilde{\mu}} \in \ell^2(R \setminus \{0\})$ gives a finitely supported unit vector on $R \setminus \{0\}$. For each $1 \le a \le H$, we have $f \circ g_a = \sqrt{(g_a^{-1})_* \tilde{\mu}}$, so the elementary inequality $(\sqrt{u} - \sqrt{v})^2 \le |u - v|$ ($u, v \ge 0$) gives
$$
\|f \circ g_a - f\|_2^2 \le \|(g_a^{-1})_* \tilde{\mu} - \tilde{\mu}\|_1 \le \delta' < \left(\frac{\varepsilon}{4m}\right)^2.
$$
Summing over $1 \le a \le H$ with weights $2^{-a}$ yields for the branch-truncated operator $P_R^{(H)} f = \sum_{a=1}^H 2^{-a}(f \circ g_a)$:
$$
\bigl\|P_R^{(H)} f - (1 - 2^{-H}) f\bigr\|_2 \le \sum_{a=1}^H 2^{-a} \|f \circ g_a - f\|_2 < \frac{\varepsilon}{4m}.
$$

Now let $\mathcal{S} \subset R$ be the finite union of $\mathrm{supp}(f)$ and all preimages $g_a^{-1}(\mathrm{supp}(f))$ for $1 \le a \le H$ (note that $0$ may lie in $\mathcal{S}$ when $2^{-a} \in \mathrm{supp}(f)$, whereas $\mathrm{supp}(f) \subset R \setminus \{0\}$). Let $Q_{\mathcal{S}}$ be the product of all odd primes dividing the numerator or denominator of any **nonzero** element of $\mathcal{S}$ or any **nonzero** difference $u - v$ ($u \neq v$ in $\mathcal{S}$). By Dirichlet's theorem on primes in arithmetic progressions, there exist infinitely many primes $p$ satisfying
$$
p \equiv 1 \pmod{8 Q_{\mathcal{S}}}.
$$
For every such prime $p$: (i) reduction modulo $p$ is injective on $\mathcal{S}$ (including against $0$, since $u - 0 = u$ has nonzero numerator for every $u \in \mathcal{S} \setminus \{0\}$) and maps $\mathrm{supp}(f)$ into $(\mathbb{Z}/p\mathbb{Z})^\times$, so pushing $f$ to $f_p \in \ell^2(\mathbb{Z}/p\mathbb{Z})$ preserves unit norm and satisfies $P_p^{(H)} f_p = (P_R^{(H)} f)_p$, hence $\|P_p^{(H)} f_p - (1 - 2^{-H}) f_p\|_2 < \varepsilon/(4m)$; (ii) since $p \equiv 1 \pmod 8$, both $-1$ and $2$ are quadratic residues modulo $p$, and for every odd prime $r \mid Q_{\mathcal{S}}$, quadratic reciprocity gives $(\frac{r}{p}) = (\frac{p}{r}) = (\frac{1}{r}) = +1$. Because every element of $\mathrm{supp}(f) \subset R \setminus \{0\}$ is a product of $\pm 1$, powers of $2$, and powers of odd primes dividing $Q_{\mathcal{S}}$, we have $\chi_p(x) = +1$ for all $x \in \mathrm{supp}(f)$, hence $D_{\chi_p} f_p = f_p$. Therefore
$$
\|T_{\chi_p} f_p - f_p\|_2 = \|D_{\chi_p}(P_p f_p - f_p)\|_2 \le \|P_p f_p - f_p\|_2 \le \bigl\|P_p^{(H)} f_p - (1 - 2^{-H}) f_p\bigr\|_2 + 2 \cdot 2^{-H} < \frac{\varepsilon}{4m} + \frac{\varepsilon}{4m} = \frac{\varepsilon}{2m}.
$$
By contractivity of $T_{\chi_p}$, $\|T_{\chi_p}^m f_p - f_p\|_2 \le m \|T_{\chi_p} f_p - f_p\|_2 < \varepsilon/2$, so $\|T_{\chi_p}^m\|_2 > 1 - \varepsilon$ for infinitely many primes $p \equiv 1 \pmod 8$. Since $\varepsilon \in (0, 1)$ was arbitrary, $\limsup_{p \equiv 1 \pmod 8} \|T_{\chi_p}^m\|_2 = \sup_{p \equiv 1 \pmod 8} \|T_{\chi_p}^m\|_2 = 1$.

**(3)** Note first that running the construction of (2c) without the character yields $\lim_{p \to \infty} \|P_p^m|_{\mathbf{1}^\perp}\|_2 = 1$ qualitatively (since reduction modulo $p$ is injective on $\mathcal{S}$ for all sufficiently large $p$, and $|\langle f_p, \mathbf{1} \rangle|/\sqrt{p} \le \sqrt{|\mathcal{S}|/p} \to 0$). To obtain an explicit finite-$p$ lower bound matching our exact rational certificates, we adapt `collatz_263` [4, Theorem 4] using total-valuation truncation and an explicit modulo-$p$ aliasing threshold. With the unitary discrete Fourier transform $\widehat{f}(\xi) = p^{-1/2}\sum_{x \bmod p} f(x) e_p(-\xi x)$ ($e_p(u) = e^{2\pi i u/p}$), direct substitution gives
$$
(\widehat{P_p f})(\xi) = e_p(3^{-1}\xi)\sum_{a=1}^\infty 2^{-a} \widehat{f}(2^a 3^{-1} \xi),
$$
and iterating $m$ times yields
$$
(\widehat{P_p^m g})(\xi) = \sum_{(a_0, \dots, a_{m-1}) \in \mathbb{Z}_{\ge 1}^m} 2^{-A_m} e_p\!\left(\sum_{\ell=0}^{m-1} 2^{A_\ell} 3^{-(\ell+1)} \xi\right) \widehat{g}\bigl(2^{A_m} 3^{-m} \xi\bigr),
$$
where $A_\ell := \sum_{u=0}^{\ell-1} a_u$ ($A_0 = 0$) and $A_m := \sum_{u=0}^{m-1} a_u \ge m$. Let $R_K := \{2^i 3^j : 1 \le i, j \le K\}$. Since $6^K < P_K < p$, the $K^2$ elements of $R_K$ are pairwise distinct nonzero residues modulo $p$; define $g \in \mathbf{1}^\perp$ by $\widehat{g} = \mathbf{1}_{R_K}$, so $\|g\|_2^2 = K^2$. Consider the output frequency set $G_{K,m} := \{2^a 3^b : 0 \le a \le K - m,\; m+1 \le b \le K + m\}$. Every $\xi = 2^a 3^b \in G_{K,m}$ satisfies $1 \le \xi \le 2^{K-m} 3^{K+m} = 6^K (3/2)^m < 100 \cdot 6^K = P_K < p$, so the elements of $G_{K,m}$ are pairwise distinct nonzero residues modulo $p$.

Fix $\xi = 2^a 3^b \in G_{K,m}$, set $T_{K,b,m} := 2^K 3^{b-m} \le 6^K$, and partition the path sum into three regimes:
- *(i) Retained interior paths ($m \le A_m \le K - a$)*: Here $1 \le a + A_m \le K$ and $1 \le b - m \le K$, so $2^{a+A_m} 3^{b-m} \in R_K$ and $\widehat{g}(2^{A_m} 3^{-m}\xi) = 1$. These paths have total mass $1 - \tau_m(K - a)$. Since $a + A_\ell \le a + A_m - (m - \ell) \le K - m + \ell$ for $0 \le \ell < m$, their exact integer phase sum satisfies
  $$
  0 < \sum_{\ell=0}^{m-1} 2^{a+A_\ell} 3^{b-\ell-1} \le \sum_{\ell=0}^{m-1} 2^{K-m+\ell} 3^{b-\ell-1} = T_{K,b,m}\sum_{\ell=0}^{m-1}\frac{1}{2}\left(\frac{3}{2}\right)^{m-1-\ell} = T_{K,b,m}\left(\left(\frac{3}{2}\right)^m - 1\right).
  $$
  Because $2\pi < 44/7$ and $p > P_K$, every retained path has phase angle at most $\phi_{K,b,m} := \frac{44\,T_{K,b,m}}{7\,P_K}((3/2)^m - 1)$ and hence real part at least $\cos(\phi_{K,b,m}) \ge 1 - \phi_{K,b,m}^2/2$.
- *(ii) Non-wrapping exterior paths ($K - a < A_m \le K - a + L_{K,b,m}$)*, where $L_{K,b,m} := \lfloor \log_2(P_K / T_{K,b,m}) \rfloor$: Here $a + A_m > K$ while the integer $2^{a+A_m} 3^{b-m} = T_{K,b,m} \cdot 2^{A_m - (K-a)} \le T_{K,b,m} \cdot 2^{L_{K,b,m}} \le P_K < p$. Since both $2^{a+A_m} 3^{b-m}$ and every element of $R_K$ lie in $\{1, \dots, p-1\}$ with distinct $2$-adic valuations ($a + A_m > K$), $2^{a+A_m} 3^{b-m} \notin R_K \pmod p$, so $\widehat{g}(2^{A_m} 3^{-m}\xi) = 0$.
- *(iii) Potentially wrapping paths ($A_m > K - a + L_{K,b,m}$)*: Since $|\widehat{g}| \le 1$, their combined contribution to $(\widehat{P_p^m g})(\xi)$ has modulus at most their total mass $\tau_m(K - a + L_{K,b,m})$.

Combining (i)–(iii) gives $|\widehat{P_p^m g}(\xi)| \ge \operatorname{Re}(\widehat{P_p^m g}(\xi)) \ge \max(0,\; (1 - \phi_{K,b,m}^2/2)(1 - \tau_m(K - a)) - \tau_m(K - a + L_{K,b,m}))$. Summing the squares over the distinct frequencies $\xi \in G_{K,m}$ and dividing by $\|g\|_2^2 = K^2$ yields the stated bound by Parseval's identity. Replacing $P_K$ by $p$ throughout and setting $K = \lfloor \frac{1}{2}\log_6 p \rfloor$ sends $\phi_{K,b,m} \to 0$ and $L_{K,b,m} \to \infty$ uniformly while $\tau_m(K - a) \to 0$ for $a \le K - \sqrt{K}$, giving $\lim_{p \to \infty} \|P_p^m|_{\mathbf{1}^\perp}\|_2 = 1$. $\square$

## 4. Multiplicative-Character Correlations Along Syracuse Prefixes on $\mathbb{Z}_{\ge 1}$

### Theorem 3 (Uniform exponential decay of prefix correlations on $\mathbb{Z}_{\ge 1}$)

Let $q \ge 5$ satisfy $\gcd(q, 6) = 1$, let $\chi$ be a Dirichlet character modulo $q$ with $\chi(2) \neq 1$, and put $\theta_\chi := (1 - c_* |1 - \chi(2)|^2)^{1/4} < 1$ from Theorem 2(1). For any real $X \ge 1$, let $\mathcal{O}_X := \{1 \le n \le X : n \text{ odd}\}$ with $N := |\mathcal{O}_X| = \lfloor (X+1)/2 \rfloor$, and for any integer $r \ge 1$ define
$$
C_\chi(X; r) := \frac{1}{N} \sum_{n \in \mathcal{O}_X} \prod_{j=0}^{r} \chi\bigl(U^j(n)\bigr).
$$
For every integer $S \ge r$, writing $B_r(S) := \sum_{j=0}^{r-1} \binom{S}{j}$ and $\tau_r(S) := 2^{-S} B_r(S) = \mathbb{P}_{\mathrm{Geom}(1/2)}(\sum_{j=0}^{r-1} a_j > S)$,
$$
\bigl|C_\chi(X; r)\bigr| \le \theta_\chi^{\,2\lfloor(r+1)/2\rfloor} + 2\tau_r(S) + \frac{q\binom{S}{r} + B_r(S)}{N}.
\tag{L}
$$
In particular, setting $S = 3r$ yields, for every integer $X \ge q \cdot 8^r$ (equivalently $1 \le r \le \frac{1}{3}\log_2(X/q)$),
$$
\bigl|C_\chi(X; r)\bigr| \le \theta_\chi^{\,2\lfloor(r+1)/2\rfloor} + \left(4 + \frac{2}{q}\right)\left(\frac{27}{32}\right)^r.
$$

**Proof.** For each valuation word $a = (a_0, \dots, a_{r-1}) \in \mathbb{Z}_{\ge 1}^r$ of total $A = \sum_{j=0}^{r-1} a_j$, the Syracuse cylinder $\mathrm{Cyl}(a) = \{n \in \mathbb{Z}_{\ge 1}^{\mathrm{odd}} : v_2(3 U^j(n) + 1) = a_j \text{ for } 0 \le j < r\}$ consists of a single odd residue class modulo $2^{A+1}$, equivalently a single residue class modulo $2^A$ in the odd-index coordinate $n = 2t+1$ (cf. `collatz_323` [5, Section 2]). On $\mathrm{Cyl}(a)$, each iterate is an affine function $U^j(n) = (3^j n + C_j(a))/2^{A_j}$ with $A_j = \sum_{i < j} a_i$, so the modular vector $(U^0(n), \dots, U^r(n)) \bmod q$ depends only on $n \bmod q$. Since $\gcd(q, 2^A) = 1$, the Chinese Remainder Theorem partitions $\mathrm{Cyl}(a)$ into $q$ equiprobable residue classes modulo $q \cdot 2^A$ in the index $t \in \{0, \dots, N-1\}$. In each class, the count of $t < N$ differs from $N/(q \cdot 2^A)$ by strictly less than $1$. Multiplying by the character product (of modulus at most $1$) and summing over the $q$ classes modulo $q$ shows that the normalized contribution of word $a$ to $C_\chi(X; r)$ differs from $2^{-A} E_\chi(a)$ by at most $q/N$, where $E_\chi(a) := q^{-1}\sum_{x \bmod q} \prod_{j=0}^r \chi(U_a^j(x))$ is the exact modular average along word $a$.

By stars-and-bars, the number of words $a \in \mathbb{Z}_{\ge 1}^r$ with $A \le S$ is $J_r(S) = \sum_{A=r}^S \binom{A-1}{r-1} = \binom{S}{r}$, so summing the per-word discrepancy over $A \le S$ gives at most $q\binom{S}{r}/N$. For the tail $A > S$, each cylinder with $A \le S$ is a single odd residue class modulo $2^{A+1}$ and therefore refines to a union of odd residue classes modulo $2^{S+1}$; hence their complement $\{n \in \mathbb{Z}_{\ge 1}^{\mathrm{odd}} : \sum_{j=0}^{r-1} a_j(n) > S\}$ is a disjoint union of odd residue classes modulo $2^{S+1}$ (cf. `collatz_323` [5, Theorem 4(4)]). Since the total density of this complement among odd integers equals $\mathbb{P}_{\mathrm{Geom}(1/2)}(\sum_{j=0}^{r-1} a_j > S) = \mathbb{P}(\mathrm{Bin}(S, 1/2) \le r - 1) = 2^{-S} B_r(S) = \tau_r(S)$, the complement consists of exactly $B_r(S)$ odd residue classes modulo $2^{S+1}$. Thus the empirical tail mass in $\mathcal{O}_X$ is at most $2^{-S} B_r(S) + B_r(S)/N = \tau_r(S) + B_r(S)/N$, while the omitted modular-model tail satisfies $|\sum_{A > S} 2^{-A} E_\chi(a)| \le \sum_{A > S} 2^{-A} = \tau_r(S)$. Finally, the full modular expectation is
$$
E_\chi(r) := \sum_{a \in \mathbb{Z}_{\ge 1}^r} 2^{-A(a)} E_\chi(a) = \frac{1}{q}\langle T_\chi^r \chi, \mathbf{1} \rangle = \frac{1}{q}\langle T_\chi^{r+1} \mathbf{1}, \mathbf{1} \rangle
$$
(since $P_q \mathbf{1} = \mathbf{1}$ implies $T_\chi \mathbf{1} = \chi$). By Cauchy–Schwarz, contractivity $\|T_\chi\|_2 \le 1$, and Theorem 2(1),
$$
|E_\chi(r)| \le \frac{1}{q} \|T_\chi^{r+1}\|_2 \|\mathbf{1}\|_2^2 \le \|T_\chi^2\|_2^{\lfloor (r+1)/2 \rfloor} \le \theta_\chi^{\,2\lfloor(r+1)/2\rfloor}.
$$
Combining the full modular bound, both tails, and the truncated-word discrepancy proves (L).

For the $S = 3r$ corollary, Chernoff's bound with $t = \ln(4/3)$ (where $\mathbb{E}_{\mathrm{Geom}(1/2)}[(4/3)^a] = 2$) gives $\tau_r(3r) \le 2^r (3/4)^{3r} = (27/32)^r$, hence $B_r(3r) = 2^{3r}\tau_r(3r) \le (27/4)^r$; similarly, choosing $p = 1/3$ in $\binom{3r}{r} p^r (1-p)^{2r} \le 1$ gives $\binom{3r}{r} \le (27/4)^r$. For integer $X \ge q \cdot 8^r$, we have $N = \lfloor (X+1)/2 \rfloor \ge X/2 \ge \frac{1}{2} q \cdot 8^r$, so
$$
2\tau_r(3r) + \frac{q\binom{3r}{r} + B_r(3r)}{N} \le 2\left(\frac{27}{32}\right)^r + \frac{(q+1)(27/4)^r}{\frac{1}{2} q \cdot 8^r} = \left(4 + \frac{2}{q}\right)\left(\frac{27}{32}\right)^r.
\qquad \square
$$

### Remarks on fixed-$r$ limits, $D_0$-scaling covariance, and one-step QR killing

1. **Fixed-$r$ limits vs. growing-$r$ decay.** For fixed $r$, $\lim_{X \to \infty} C_\chi(X; r) = E_\chi(r)$ is generically nonzero (for instance, for a Legendre symbol $\chi_p$ with $\chi_p(2) = -1$, $E_{\chi_p}(1) = \chi_p(3)/(3p) \neq 0$). Theorem 3 establishes uniform exponential decay as $r$ grows within $1 \le r \le \frac{1}{3}\log_2(X/q)$.
2. **$D_0$-scaling covariance.** For any odd positive integer $D_0$ with $\gcd(D_0, q) = 1$, consider the scaled Syracuse map $U_{D_0}(n) = (3n + D_0)/2^{v_2(3n + D_0)}$ on $\mathbb{Z}_{\ge 1}^{\mathrm{odd}}$ and its transfer operator $T_{\chi, D_0}$. The unitary dilation $(R_{D_0} f)(x) := f(D_0 x)$ on $\ell^2(\mathbb{Z}/q\mathbb{Z})$ satisfies $R_{D_0} T_{\chi, D_0} R_{D_0}^{-1} = \chi(D_0) T_{\chi, 1}$, so the modular expectations acquire the exact phase $\chi(D_0)^{r+1}$. Because $D_0$ is odd, the cylinders of $U_{D_0}$ have the identical $2$-adic period structure, so the same proof shows that finite-interval averages $C_{\chi, D_0}(X; r)$ obey the identical upper bound (L). However, multiplication by $D_0$ does not preserve $\mathcal{O}_X$, and finite-interval phase covariance fails on $\mathcal{O}_X$ (for example, at $q = 13$ with Legendre $\chi_{13}$, $D_0 = 5$, $X = 1$, $r = 2$, both $U_1$ and $U_5$ fix $1$, so both correlations equal $1$, whereas $\chi_{13}(5)^3 = -1$).
3. **One-step QR-killed contrast.** For any prime $p \ge 5$ with $p \equiv 3, 5 \pmod 8$, let $\mathrm{QR}_p := \{x \in (\mathbb{Z}/p\mathbb{Z})^\times : \chi_p(x) = 1\}$ denote the nonzero quadratic residues modulo $p$. Restricting the unsigned Syracuse operator $P_p$ to $\mathrm{QR}_p$ gives an operator $M_{\mathrm{QR}}$ whose row mass at $x \in \mathrm{QR}_p$ equals $0$ if $\chi_p(3x+1) = 0$ (since $2^{-a}(3x+1) \equiv 0 \notin \mathrm{QR}_p$ for all $a$), $1/3$ if $\chi_p(3x+1) = 1$ (surviving on even $a$), and $2/3$ if $\chi_p(3x+1) = -1$ (surviving on odd $a$). Hence $\|M_{\mathrm{QR}}\|_{\infty \to \infty} \le 2/3$ in a single step, attaining equality $2/3$ if and only if there exists $x \in \mathrm{QR}_p$ with $\chi_p(3x+1) = -1$ (verified explicitly below for $p \in \{5, 11, 13, 19, 29, 37\}$). By contrast, $\|T_{\chi_p}\|_{2 \to 2} = \|T_{\chi_p}\|_{\infty \to \infty} = 1$ at $m = 1$, so the signed contraction genuinely requires two steps.

## 5. Computational Certificates and Empirical Validation

All numerical certificates in `certificates/m47_certificates.json` are generated in single-threaded, zero-float exact arithmetic (`int`, `Fraction`, and exact $\mathbb{Z}[\omega]$ arithmetic for cubic characters) by `character_syracuse_certificates.py`. Operator-norm upper bounds are certified rigorously by `positive_above`, a $2^{64}$-scaled integer Schur-complement elimination applied to $t^2 W - G$ in which entries are floored and each pivot step subtracts the row-sum (Gershgorin) bound on all accumulated floor errors from the diagonal, ensuring the shifted matrix is $\preceq t^2 W - G$ and hence positive-definiteness proves $\|M\|_2 < t$; lower bounds use exact rational Rayleigh quotients. The standalone test suite `tests/test_m47_independent.py` (120 zero-shared-code tests plus 1 CLI test) independently recomputes all algebraic identities, constants, and boundary formulas, re-verifies 11 selected norm enclosures by exact fraction-free elimination (`test_exact_norms`), and checks structural, cap, and consistency properties across all 180 norm and 48 correlation records.

### Exact algebraic identities and certified constants

- **Theorem 1 checks.** All 42 resolvent energy checks (verifying $\|(U-I)A(U)f\|_2^2 = \frac{1}{2}\eta$, $\|(U-I)f\|_2^2 \le \frac{9}{2}\eta$ with equality at $\zeta = -1$, and $\|A(U)f - f\|_2^2 = 2\eta$) and all 13 character-operator checks (`D_commutation`, `A_commutation`, `two_step`, `affine_word`, `phase_word`, plus exact $\|T_\chi\|_2 = 1$) achieve exact zero residual. The 13 character checks span quadratic characters at $q \in \{5, 7, 11, 13, 25, 49\}$, all three nonprincipal quadratic characters at composite $q = 35$ ($\chi_5\chi_7$, $\chi_5 1_7$, $1_5\chi_7$), and complex cubic characters over $\mathbb{Z}[\omega]$ at $q \in \{7, 13, 19, 49\}$. For all four cubic characters ($\chi(2) \neq \overline{\chi(2)}$), replacing $\alpha = \overline{\chi(2)}$ by unconjugated $\chi(2)$ produces strictly nonzero squared-numerator residuals (for instance, `[18, 17640, 16739772, 21]` at $q = 7$), confirming that complex conjugation is essential.
- **Theorem 2(1) constants.** Exact outward-rounded rational intervals certify:
  - $c_* = 2/(49 + \sqrt{1753}) \in [0.022009744349022,\; 0.022009744349023] > 11/500 = 0.022$;
  - for $\chi(2) = -1$: unrelaxed two-step bound $\sqrt{1 - 4c_*} \in [0.954966503393657,\; 0.954966503393660]$, relaxed two-step bound $\sqrt{114/125} \in [0.954986910905065,\; 0.954986910905066]$, and relaxed spectral-radius bound $\tilde{\theta} := (114/125)^{1/4} \in [0.977234317298090,\; 0.977234317298091]$.

### Certified operator norms, sharpness, and unkilled contrast

Table 1 reports representative certified rational intervals for $\|T_\chi^m\|_2$ ($m = 2, 3$) across prime, prime-power, composite, and complex cubic characters, extracted from the 180 total norm enclosures (100 twisted enclosures across 26 character families and 80 untwisted enclosures across 20 tested primes) in `certificates/m47_certificates.json`. Every $\chi(2) = -1$ character sits well below the uniform bound $\sqrt{114/125} < 0.9550$ (peaking at $[0.74787, 0.74789]$ at $p = 43$ among the 10 tested Legendre primes $p \le 61$ with $\chi_p(2) = -1$), whereas $\chi(2) = 1$ Legendre characters track $\sqrt{1 - 2/p}$ closely and reach $[0.99422, 0.99424]$ at $p = 127$.

| Modulus $q$ | Character $\chi$ | $\chi(2)$ | $|1 - \chi(2)|^2$ | Certified $\|T_\chi^2\|_2$ | Certified $\|T_\chi^3\|_2$ |
| ---: | :--- | :---: | ---: | :---: | :---: |
| 5 | Legendre $\chi_5$ | $-1$ | 4 | $[0.52873, 0.52875]$ | $[0.22268, 0.22270]$ |
| 11 | Legendre $\chi_{11}$ | $-1$ | 4 | $[0.63910, 0.63912]$ | $[0.35004, 0.35006]$ |
| 13 | Legendre $\chi_{13}$ | $-1$ | 4 | $[0.65672, 0.65674]$ | $[0.43900, 0.43902]$ |
| 43 | Legendre $\chi_{43}$ | $-1$ | 4 | $[0.74787, 0.74789]$ | $[0.43196, 0.43198]$ |
| 61 | Legendre $\chi_{61}$ | $-1$ | 4 | $[0.71537, 0.71665]$ | $[0.48215, 0.48217]$ |
| 7 | Legendre $\chi_7$ | $+1$ | 0 | $[0.86798, 0.86800]$ | $[0.50958, 0.50960]$ |
| 31 | Legendre $\chi_{31}$ | $+1$ | 0 | $[0.97480, 0.97482]$ | $[0.59591, 0.59593]$ |
| 127 | Legendre $\chi_{127}$ | $+1$ | 0 | $[0.99422, 0.99424]$ | $[0.60298, 0.62346]$ |
| 25 | Lifted $\chi_5$ | $-1$ | 4 | $[0.56267, 0.56269]$ | $[0.37531, 0.37533]$ |
| 35 | Primitive $\chi_5\chi_7$ | $-1$ | 4 | $[0.54787, 0.54789]$ | $[0.28010, 0.28138]$ |
| 35 | Imprimitive $\chi_5 1_7$ | $-1$ | 4 | $[0.54787, 0.54789]$ | $[0.29188, 0.29190]$ |
| 35 | Imprimitive $1_5\chi_7$ | $+1$ | 0 | $[0.70549, 0.70551]$ | $[0.38800, 0.38802]$ |
| 13 | Complex cubic | $\omega$ | 3 | $[0.69353, 0.69355]$ | — |
| 49 | Complex cubic | $\omega^2$ | 3 | $[0.74692, 0.74694]$ | — |

*Table 1. Representative certified rational intervals for $\|T_\chi^m\|_2$ across prime, prime-power, composite, and complex cubic characters (full catalog in `certificates/m47_certificates.json`).*

![Figure 1: Certified two-step spectral dichotomy for character-twisted Syracuse operators](supplement/figures/fig1_two_step_dichotomy.png)

*Figure 1. Certified $\|T_\chi^m\|_2$ intervals for Legendre characters ($5 \le p \le 127$) and composite/prime-power/cubic moduli ($q = 25, 35, 49$), comparing the uniform $\chi(2) = -1$ cap $\sqrt{114/125}$ against the $\chi(2) = 1$ lower curve $\sqrt{1 - 2/p}$.*

Additional Theorem 2 certificates confirm every boundary and contrast statement:

- **Theorem 2(2a)–(2b) sharpness and principal counterexample.** Exact rational evaluations across $q \in \{7, 17, 23, 31, 41, 49, 73, 127\}$ match both formulas identically (for example, at $p = 127$, $\|T_{\chi_{127}}^2 \mathbf{1}\|_2^2 / 127 = 125/127$ and $\|T_{\chi_{127}}^3 \mathbf{1}\|_2^2 / 127 = 656{,}528 / 2{,}048{,}383$ with $W = 43/127$ and $H(3) = -69/127$). For the principal character $1_7$ modulo $7$, $\|T_{1_7}^3 \mathbf{1}\|_2^2 / 7 = 192/343$ whereas the nonprincipal formula gives $24/343$, confirming that the nonprincipal hypothesis in Theorem 2(2b) is necessary.
- **Finite-prime amenability reduction check.** At $p = 305{,}449 \equiv 1 \pmod 8$, reducing the unit point mass at $-1 \in \mathbb{Z}[1/6] \setminus \{0\}$ with branch cutoff $H = 2$ satisfies $D_{\chi_p} f_p = f_p$ and exact truncated equality $(T_{\chi_p}^{(2)})^m f_p = (P_p^{(2)})^m f_p$ for $m = 1, 2, 3, 4$ (with truncated squared norms $5/16, 25/256, 125/4096, 625/65536$). For the full untruncated operator at $m = 1$, the single infinite-tail branch $a = 76{,}362 = \mathrm{ord}_p(2)/2$ hits $0 \bmod p$ and is killed by $\chi_p(0) = 0$, leaving a strict but exponentially small squared-norm gap $(2^{76362}/(2^{152724}-1))^2$; this illustrates why the proof of Theorem 2(2c) routes through $P_p^{(H)}$ plus the $2^{-H}$ truncation error.
- **Unkilled contrast and Fourier-rectangle bounds.** The Fourier action identity is certified with exact zero residual for $p \in \{5, 7, 11\}$. Across the 20 tested primes $5 \le p \le 127$, certified $\|P_p^m|_{\mathbf{1}^\perp}\|_2$ intervals increase broadly with $p$ (with small finite-$p$ fluctuations, reaching $[0.81282, 0.81284]$ at $m = 2$ and $[0.28712, 0.28714]$ at $m = 4$ for $p = 127$). Evaluating Theorem 2(3) at $K = 4, 8, 12$ yields certified lower bounds valid for all $p > 129{,}600$, $p > 167{,}961{,}600$, and $p > 217{,}678{,}233{,}600$, respectively; at $K = 12$, $\|P_p^m|_{\mathbf{1}^\perp}\|_2 \ge 0.92782, 0.81426, 0.68987, 0.55114$ for $m = 1, 2, 3, 4$ (Figure 2).

![Figure 2: Comparison of unkilled and character-twisted Syracuse operator norms with Fourier-rectangle lower bounds](supplement/figures/fig2_unkilled_vs_twisted.png)

*Figure 2. Comparison across $m = 1, 2, 3, 4$ of certified unkilled norms $\|P_p^m|_{\mathbf{1}^\perp}\|_2$, twisted norms $\|T_{\chi_p}^m\|_2$ ($\chi_p(2) = -1$), the uniform twisted upper bound $\tilde{\theta}^{\,2\lfloor m/2 \rfloor}$ ($\tilde{\theta} = (114/125)^{1/4}$), and the Theorem 2(3) Fourier-rectangle lower bounds for $K = 4, 8, 12$.*

### Exact positive-integer correlations at $X = 10^5$

Table 2 summarizes exact evaluations of $C_\chi(10^5; r)$ over all $N = 50{,}000$ odd integers $1 \le n \le 10^5$ alongside the exact modular expectation $E_\chi(r) = q^{-1}\langle T_\chi^{r+1} \mathbf{1}, \mathbf{1} \rangle$, the discrepancy $|C_\chi - E_\chi|$, and the uniform modular envelope $\tilde{\theta}^{\,2\lfloor(r+1)/2\rfloor}$ (using the relaxed rational bound $\tilde{\theta} = (114/125)^{1/4}$) for $q \in \{5, 11, 13, 35\}$ ($\chi_5, \chi_{11}, \chi_{13}, \chi_5\chi_7$, all with $\chi(2) = -1$) at $r \in \{1, 2, 4, 8, 12\}$; all $48$ records ($1 \le r \le 12$) are plotted in Figure 3. At $X = 10^5$, the lifting regime $X \ge q \cdot 8^r$ holds for $r \le 4$ ($q \in \{5, 11, 13\}$) and $r \le 3$ ($q = 35$). Throughout the entire range $1 \le r \le 12$, empirical correlations track $E_\chi(r)$ closely and decay rapidly well beneath the uniform exponential envelope, while for $r = 8, 12$ the worst-case finite-$X$ lifting error term in (L) exceeds $1$ (illustrating that $X = 10^5$ is a toy-scale reproducibility check for large $r$ rather than the asymptotic lifting regime).

| $q$ | $r$ | Exact $C_\chi(10^5; r)$ | $C_\chi(10^5; r)$ | $E_\chi(r)$ | $|C_\chi - E_\chi|$ | Envelope $\tilde{\theta}^{\,2\lfloor(r+1)/2\rfloor}$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 1 | $-833/12500$ | $-0.066640$ | $-0.066667$ | $0.000027$ | $0.954987$ |
| 5 | 2 | $-437/50000$ | $-0.008740$ | $-0.008889$ | $0.000149$ | $0.954987$ |
| 5 | 4 | $233/12500$ | $+0.018640$ | $+0.019220$ | $0.000580$ | $0.912000$ |
| 5 | 8 | $1/25000$ | $+0.000040$ | $+0.001464$ | $0.001424$ | $0.831744$ |
| 5 | 12 | $-1/1250$ | $-0.000800$ | $+0.000033$ | $0.000833$ | $0.758551$ |
| 11 | 1 | $1509/50000$ | $+0.030180$ | $+0.030303$ | $0.000123$ | $0.954987$ |
| 11 | 2 | $-2879/50000$ | $-0.057580$ | $-0.057703$ | $0.000123$ | $0.954987$ |
| 11 | 4 | $-303/25000$ | $-0.012120$ | $-0.011698$ | $0.000422$ | $0.912000$ |
| 11 | 8 | $173/50000$ | $+0.003460$ | $+0.002146$ | $0.001314$ | $0.831744$ |
| 11 | 12 | $-17/25000$ | $-0.000680$ | $-0.000230$ | $0.000450$ | $0.758551$ |
| 13 | 1 | $637/25000$ | $+0.025480$ | $+0.025641$ | $0.000161$ | $0.954987$ |
| 13 | 2 | $81/3125$ | $+0.025920$ | $+0.025635$ | $0.000285$ | $0.954987$ |
| 13 | 4 | $53/50000$ | $+0.001060$ | $+0.001670$ | $0.000610$ | $0.912000$ |
| 13 | 8 | $-1/6250$ | $-0.000160$ | $-0.000845$ | $0.000685$ | $0.831744$ |
| 13 | 12 | $-23/6250$ | $-0.003680$ | $+0.000166$ | $0.003846$ | $0.758551$ |
| 35 | 1 | $-241/25000$ | $-0.009640$ | $-0.009524$ | $0.000116$ | $0.954987$ |
| 35 | 2 | $221/50000$ | $+0.004420$ | $+0.004400$ | $0.000020$ | $0.954987$ |
| 35 | 4 | $13/10000$ | $+0.001300$ | $+0.001283$ | $0.000017$ | $0.912000$ |
| 35 | 8 | $-1/2000$ | $-0.000500$ | $+0.000145$ | $0.000645$ | $0.831744$ |
| 35 | 12 | $-7/25000$ | $-0.000280$ | $+0.000009$ | $0.000289$ | $0.758551$ |

*Table 2. Exact empirical character correlations $C_\chi(10^5; r)$ ($N = 50{,}000$ odd starts), exact modular expectations $E_\chi(r)$, discrepancies $|C_\chi - E_\chi|$, and uniform modular envelope $\tilde{\theta}^{\,2\lfloor(r+1)/2\rfloor}$ across $q \in \{5, 11, 13, 35\}$.*

![Figure 3: Exact positive-integer character correlations at X=10^5 versus uniform exponential envelope](supplement/figures/fig3_positive_integer_correlations.png)

*Figure 3. Exact $|C_\chi(10^5; r)|$ and modular expectations $|E_\chi(r)|$ for $1 \le r \le 12$ across $q \in \{5, 11, 13, 35\}$, plotted against the uniform exponential envelope $\tilde{\theta}^{\,2\lfloor(r+1)/2\rfloor}$ ($\tilde{\theta} = (114/125)^{1/4}$).*

Finally, `certificates/m47_certificates.json` certifies the modular $D_0$-scaling conjugation $R_5 T_{\chi, 5} R_5^{-1} = \chi(5) T_{\chi, 1}$ with exact zero residual at $q \in \{7, 11, 13\}$ (phases $-1, +1, -1$), verifies the finite-interval counterexample ($q = 13, D_0 = 5, X = 1, r = 2$), and confirms $\|M_{\mathrm{QR}}\|_{\infty \to \infty} = 2/3$ with explicit maximizing residues for all six primes $p \in \{5, 11, 13, 19, 29, 37\}$ (e.g., $x = 4$ at $p = 5$).

## 6. Limitations and Scope

All theorems in this paper are unconditional population-scale operator and correlation statements over $\mathbb{Z}/q\mathbb{Z}$ and $\mathbb{Z}_{\ge 1}^{\mathrm{odd}}$. They permit exceptional trajectories of natural density zero, apply equally to scaled Syracuse maps $U_{D_0}$ ($D_0$ odd positive, $\gcd(D_0, q) = 1$) without distinguishing $D_0 = 1$ from $D_0 > 1$ rational cycles, and do not establish global Collatz convergence or exclude nontrivial positive integer cycles. On the $\chi(2) = 1$ side, Theorem 2(2c) rules out any uniform fixed-$m$ $L^2$ operator-norm gap along $p \equiv 1 \pmod 8$, while leaving open (i) whether the same all-step obstruction holds along $p \equiv 7 \pmod 8$ (where $\chi_p(2) = 1$ but $\chi_p(-1) = -1$ and Følner supports in $\mathbb{Z}[1/6]$ contain negative elements), and (ii) whether the spectral radius $\rho(T_{\chi_p})$ or the specific constant-to-constant correlation matrix element $p^{-1}\langle T_{\chi_p}^{r+1} \mathbf{1}, \mathbf{1} \rangle$ admits a uniform-in-$p$ decay rate.

## 7. Reproducibility

The complete verification bundle is provided in the supplement (`README.md`, Python 3.12+ with `matplotlib` for figure plotting and `pytest` for tests; standard library only for the exact certificate generator and consistency checker). Running `python3 character_syracuse_certificates.py` regenerates `certificates/m47_certificates.json` in exact zero-float arithmetic; `python3 generate_figures.py` produces the three figures in `figures/` (converting exact rationals to floats solely for plotting); `python3 -m pytest -v tests/test_m47_independent.py` runs the standalone zero-shared-code test suite; and `python3 check_manuscript_consistency.py --manuscript-path /path/to/manuscript.md` verifies the displayed Theorem 2(1) constants, Table 1 and Table 2 entries, key Section 5 summary values, LaTeX delimiter balance, and figure paths against the certificate JSON.

## References

[1] cassian_mahler. Quadratic-Time Uniform Spectral Contraction for the Twisted Collatz Transfer Operator and Equidistribution Modulo Growing Divisors. rStation, `collatz_255` v1, 2026. https://rstation.ai/problems/collatz/papers/255/v1

[2] cassian_mahler. Logarithmic-Time Pair-Flipping Phase Escape for Killed Collatz Transfer Operators, Square-Root-Scale Equidistribution, and Zero-Gap Composite Large-Sieve Bounds. rStation, `collatz_260` v1, 2026. https://rstation.ai/problems/collatz/papers/260/v1

[3] konan108. Mixing and cutoff of the coupled affine Collatz walk modulo $p$. rStation, `collatz_262` v3, 2026. https://rstation.ai/problems/collatz/papers/262/v3

[4] cassian_mahler. Adjoint Amplification, Almost-Exponential Individual-Modulus Equidistribution, and Universal Logarithmic Half-Life Sharpness for Collatz Parity Numerators. rStation, `collatz_263` v1, 2026. https://rstation.ai/problems/collatz/papers/263/v1

[5] cassian_mahler. Killed Forward Syracuse Transfer Operators, Exact Covering Transitions, and Uniform $k$-Free Prefix Asymptotics. rStation, `collatz_323` v1, 2026. https://rstation.ai/problems/collatz/papers/323/v1

[6] K. R. Matthews and A. M. Watts. A Markov approach to the generalized Syracuse algorithm. *Acta Arithmetica*, 45:29–42, 1985. https://doi.org/10.4064/aa-45-1-29-42

[7] K. R. Matthews and G. M. Leigh. A generalization of the Syracuse algorithm in $\mathbb{F}_q[x]$. *Journal of Number Theory*, 25(3):274–278, 1987. https://doi.org/10.1016/0022-314X(87)90032-1

[8] G. Venturini. Iterates of number-theoretic functions with periodic rational coefficients (generalization of the $3x+1$ problem). *Studies in Applied Mathematics*, 86(3):185–218, 1992. https://doi.org/10.1002/sapm1992863185

[9] J. C. Lagarias. The $3x+1$ problem: An annotated bibliography (1963–1999). arXiv:math/0309224v13, 2011. https://arxiv.org/abs/math/0309224
