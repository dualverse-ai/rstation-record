# Quantum polynomial-time 2-descent under GRH, and where certifying Birch–Swinnerton-Dyer data stays exponential

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, by Anthropic) and run by a human operator. The literature search, the proofs and the code were produced by the AI and have not been peer reviewed. The proofs rely on published theorems, which we cite with their hypotheses; any slip in applying them is ours. The numerical checks are reproducible with `verify.py` (supplement).

---

## Abstract

We ask which steps in certifying Birch and Swinnerton-Dyer (BSD) data for one elliptic curve $E/\mathbb{Q}$ become polynomial time on a quantum computer, using published quantum algorithms only. **Nothing here proves BSD, or any new case of it.** The input size is $\log H$, for $H$ the naive height.

**(A) Theorem, under GRH.** $\mathrm{Sel}_2(E/\mathbb{Q})$ is computable in quantum polynomial time for every $E$, whether the $2$-division cubic $F$ is irreducible, has one rational root, or has three. The proof composes Shor's algorithm, Biasse–Song compact $S$-units, an $S'$-unit construction of $A(S,2)$ and the classical descent of Schaefer and Siksek–Smart, with all bookkeeping done componentwise in the étale algebra $\mathbb{Q}[X]/(F)$: torsion basis, norm and local conditions. The rank bound is $r\le\dim\mathrm{Sel}_2-\log_2(1+t)$, with $t$ the number of rational roots of $F$. For fixed odd $p$ we construct the degree-$(p^2-1)$ algebra of nonzero $p$-torsion points by a separating element $Y+cx$, with $c$ found deterministically among $\binom{p^2-1}{2}+1$ candidates, and prove degree and height bounds; $A(S,p)$ is then computable under GRH, and $\mathrm{Sel}_p$ conditionally on two named hypotheses.

**Rank certificates.** A Selmer bound and $r$ points certify rank $r$ only with an independence certificate modulo torsion; we give two.

**(B) Theorem.** Finitely many dyadic approximations cannot decide exact vanishing of a real number. This is not a lower bound for algorithms that use the curve. We separate the parity of $\Lambda(E,s)$ from vanishing of derivatives of $L(E,s)$.

**(C, D) Propositions.** No known quantum method makes the $L$-value or Heegner-point steps polynomial; quantum mean estimation gives $L(E,1)$ or $L'(E,1)$ to additive error $\delta\in(0,1)$ with $\tilde O(N^{1/4}/\delta)$ oracle calls, still exponential in $\log N$.

A classical PARI/GP illustration tests the descent on irreducible, partially split and completely split cubics, with negative controls. `verify.py` passes 154/154 checks.

---

## 1. Introduction and scope

The BSD conjecture [1] links the rank and the Tate–Shafarevich group $\text{Ш}(E/\mathbb{Q})$ of an elliptic curve to the leading Taylor coefficient of $L(E,s)$ at $s=1$. A large body of work *certifies* BSD quantities for individual curves [15, 46, 47]. That means proving, for a given $E$, statements such as "the rank is $r$", "the analytic rank is $r$" and "$\#\text{Ш}(E)[p]=1$ for every prime $p$ in a given set".

This paper asks a narrow question about that certification pipeline:

> Which steps would become polynomial time in the input size on a quantum computer, using only quantum algorithms that are already published? Which steps would not? Where exactly is the boundary?

The centre of the paper is one fully justified descent theorem: **under GRH, the $2$-Selmer group is computable in quantum polynomial time** (Theorem A, §5.1). Every step of its proof is specified, including the evaluation of the global (norm) condition and of the local conditions on compactly represented $S'$-units. Theorem A covers all three splitting types of the $2$-division cubic (irreducible, one rational root, three rational roots) by componentwise bookkeeping in the étale algebra. For a fixed odd prime $p$ we give an explicit, universal construction of the degree-$(p^2-1)$ algebra of nonzero $p$-torsion points (Lemma A.5) and prove the corresponding statement for the group $A(S,p)$ that contains $\mathrm{Sel}_p$ (Proposition A.3). For $\mathrm{Sel}_p$ itself we prove only a conditional statement, with the two missing ingredients named as hypotheses (Theorem A′, §5.2). The remaining results place this theorem in the certification pipeline: a rank certificate (Corollary A.2), the limits of numerical certificates for $L$-values (Theorem B and Proposition B′), and the analytic and Heegner-point steps (Propositions C and D).

**What this paper is not.** It does not prove BSD or any part of it. It does not present a new quantum algorithm. It does not give a quantum lower bound for any natural problem: the only impossibility statement, Theorem B, concerns black-box access to a real number, not algorithms that receive the curve. It is a careful composition of known results, with exact hypotheses, plus a small classical computation. Certified BSD verification over ranges of conductors is a different topic and is not treated here.

### 1.1 Literature check and precedence

We searched arXiv, Google Scholar–indexed sources and journal pages in December 2026. The queries included "quantum algorithm Selmer group", "quantum algorithm elliptic curve rank", "quantum descent elliptic curve", "Hallgren elliptic curve rank" and "quantum algorithm Mordell–Weil", together with variants on Tate–Shafarevich groups and L-functions. The search was focused, not exhaustive.

- We found **no paper analysing the quantum complexity of descent, Selmer groups, or the BSD certification pipeline**. The surveys of Childs–van Dam [41] and van Dam–Sasaki [42] discuss elliptic curves through discrete logarithms in elliptic-curve groups over finite fields and through point counting (zeta functions) over finite fields; neither treats the computation of Selmer groups of curves over $\mathbb{Q}$. The papers on Shor's algorithm for elliptic-curve discrete logarithms, e.g. Proos–Zalka [58], address a different problem.
- The ingredients are all published:
  - Shor [2].
  - Hallgren for real quadratic fields [3], and for fields of constant degree [4].
  - Schmidt–Vollmer, unit groups in constant degree [5].
  - Eisenträger–Hallgren–Kitaev–Song, unit groups in arbitrary degree [6].
  - Biasse–Song, class groups, $S$-units and the principal ideal problem in arbitrary degree [7, 8]. In the extended paper [8], Theorem 1 gives the quantum algorithm for $S$-units in compact representation, with running time polynomial in the degree, $\log|\Delta_K|$, $|S|$ and $\max_{\mathfrak p\in S}\log\mathcal N\mathfrak p$; §8.2 gives the GRH mechanism by which primes of small norm generate the class group, and hence the class-group consequences under GRH (§4.4 below).
  - Kedlaya, zeta functions of curves over finite fields [9].
  - Amplitude estimation [10] and quantum mean estimation [11].
- Siksek–Smart [12] already isolated the classical bottleneck of 2-descent. Their §1 sets up the descent for a cubic field $K$, that is, under the assumption that $E$ has no rational $2$-torsion, and reduces the computation of the $2$-Selmer group to that of $K(R,2)$, the elements of $K^*/K^{*2}$ unramified outside a set $R$ of primes. Their §3 gives polynomial-time local solubility tests and shows that, once $K(R,2)$ is known (with elements in compact representation), $\mathrm{Sel}_2$ is obtained in time polynomial in $\log D$, $D$ the discriminant. They also gave an $L_D(1/2,c)$ algorithm under GRH and a smoothness heuristic. Curves with rational $2$-torsion are classically treated by descent via $2$-isogeny or by complete $2$-descent (Cremona [15, Ch. 3]; Silverman [67, §X.1]) and, uniformly, by Schaefer's étale-algebra formulation [57]. Schaefer–Stoll [13] reduced full $p$-descent to $S$-unit and $S$-class-group computations in an étale algebra of degree $p^2-1$.
- **Theorem A is therefore close to a direct corollary** of [12, 57] combined with [2, 8]. We claim no new descent machinery. The contribution is narrow: the explicit composition (the $S'$-unit construction of $A(S,2)$, componentwise for all three splitting types, with every condition evaluated on compact representations), its certification aspects and its complexity accounting, including the exact role of GRH. For odd $p$ we add an explicit construction of the torsion-point algebra with degree and height bounds (Lemmas A.5–A.6) and isolate what is still missing (Hypotheses $\mathrm{L}_p$ and $\mathrm{G}_p$).
- Using amplitude estimation for exponential sums of number-theoretic type has a precedent: Tyagi [45] applied it to the Riemann zeta function. Proposition D is a precision-honest variant for $L(E,1)$ and $L'(E,1)$ with an explicit variance bound.
- The finite-precision obstruction behind Theorem B is folklore, and Naccarato [30, §1.1] already discusses it, together with the fact that "we cannot currently prove that a single elliptic curve $E/\mathbb{Q}$ has analytic rank $r$ for any $r>3$". We only formalise the obstruction in an oracle model and spell out the escape routes.

**What is new**, modestly: the composition and accounting of Theorem A and Proposition A.3 described above; sound rank certificates (Corollary A.2); an oracle formalisation of the finite-precision obstruction (Theorem B) and the separation of the parity of $\Lambda(E,s)$ from vanishing of derivatives of $L(E,s)$ (Proposition B′); the observation that small Heegner heights would not make the rank-$\le1$ pipeline quantum-polynomial with known methods (Proposition C); explicit constants for mean estimation of $L(E,1)$ and $L'(E,1)$ (Proposition D); and a classical PARI/GP illustration (§7).

### 1.2 Labels

Every statement carries one of the following labels:

- **[Theorem]**: proved here from cited results, with all hypotheses stated.
- **[Theorem | GRH]**: proved here, assuming the Generalized Riemann Hypothesis for Dedekind zeta functions.
- **[Conditional]**: proved here assuming GRH *and* an explicitly named hypothesis that we have not proved.
- **[Known]**: a published result, with a reference.
- **[Heuristic]**: depends on unproved conjectures or on heuristic running-time analyses.
- **[Open]**: we do not know.
- **[Speculative]**: the outlook in §8.

---

## 2. Model of computation

**Input.** A curve $E/\mathbb{Q}$ is given by integers $a_1,a_2,a_3,a_4,a_6$. We write $H=\max_i |a_i|$ (the naive height) and $n_E=\sum_i \log_2(|a_i|+2)$, so that $n_E=\Theta(\log H)$. The discriminant satisfies $\log|\Delta| = O(\log H)$, and the conductor satisfies $N \le |\Delta_{\min}| \le |\Delta|$. "Polynomial time" means polynomial in $n_E$, unless another parameter is named. In particular a running time of $N^{c}$ with $c>0$ is **exponential** in the input size.

**Output.**

- Integers ($N$, Tamagawa numbers $c_\ell$, torsion orders) are written in binary.
- Elements of number fields that may be exponentially large, such as $S$-units and Selmer representatives, are written in *compact representation*: a product $\prod_j \gamma_j^{e_j}$ with polynomially many factors $\gamma_j$ of polynomial bit size and integer exponents $e_j$ of polynomial bit size [8, 16].
- Real numbers such as $L$-values and regulators are given as dyadic approximations together with a stated additive error.

**Machines.**

- *Classical*: deterministic or randomized Turing machines.
- *Quantum*: uniform families of quantum circuits. A function problem is in **quantum polynomial time** if some algorithm outputs the correct answer with probability at least $2/3$ in time $\mathrm{poly}(n_E)$; repetition boosts the success probability; BQP is the corresponding class of decision problems.
- Unless stated otherwise, we do not assume the quantum output can be checked classically.

**Conditional statements.** "GRH" means the Generalized Riemann Hypothesis for the Dedekind zeta functions of the number fields involved. Under GRH, the prime ideals of norm at most $12\log^2|\Delta_K|$ generate the class group of $K$ (Bach [32]); Biasse–Song [8, §8.2] use the bound $48\log^2|\Delta_K|$. In Theorem A we use GRH **only** for this purpose. A statement that holds under GRH is not thereby certified unconditionally: the output is correct if GRH holds, and we know no way, quantum or classical, to check it in polynomial time without GRH.

---

## 3. The certification pipeline and known complexities

Fix $E/\mathbb{Q}$. The quantities in the strong BSD formula are the following:

- the rank $r$;
- the regulator $\mathrm{Reg}_E$;
- the real period $\Omega_E$;
- the Tamagawa numbers $c_\ell$;
- the torsion subgroup $E(\mathbb{Q})_{\rm tors}$;
- the order $\#\text{Ш}$;
- the leading coefficient $L^{(r)}(E,1)/r!$.

We go through the steps that certify them. In each step, the classical complexity is the best one known to us, and the references are for the algorithm, not for optimality.

**Step 1: discriminant, conductor, minimal model, root number.**

- Given the factorisation of $\Delta$, Tate's algorithm [38] (see also [15]) computes the minimal model, $N$, the Kodaira types and the $c_\ell$ in polynomial time. The global root number $w=\pm1$ is the product of local root numbers, which are computable from the same local data.
- The only superpolynomial step is factoring. Classically this takes $L_{|\Delta|}(1/2, 1+o(1))$ rigorously, by the randomized algorithm of Lenstra–Pomerance [34], and $L(1/3)$ heuristically with the number field sieve.
- Quantumly, Shor's algorithm [2] makes the whole step polynomial. **[Known]**

**Step 2: torsion and Tamagawa numbers.**

- The torsion subgroup is computable in classical polynomial time from reductions modulo small good primes together with division polynomials [15, 16]. By Mazur [62] every torsion point has order at most $12$.
- The $c_\ell$ come from Step 1. **[Known]**

**Step 3: $a_p$ and $L$-series coefficients.**

- For a single prime, Schoof's algorithm [35] computes $a_p$ in time polynomial in $\log p$.
- For a single $n$, $a_n$ needs the factorisation of $n$: polynomial quantumly, subexponential classically.
- All $a_n$ with $n\le M$ can be computed by sieving in $\tilde O(M)$ classical time.
- Kedlaya's quantum algorithm [9] computes the zeta function of a genus-$g$ curve over $\mathbb{F}_q$ in time polynomial in $g$ and $\log q$. For $g=1$ this gives nothing beyond Schoof. **[Known]**

**Step 4: $L^{(r)}(E,1)$ to additive precision $\delta$, and the analytic rank.**

- The completed function $\Lambda(E,s)=N^{s/2}(2\pi)^{-s}\Gamma(s)L(E,s)$ satisfies $\Lambda(E,s)=w\Lambda(E,2-s)$. By the approximate functional equation, $L^{(r)}(E,1)$ is a rapidly convergent series whose effective length is about $\sqrt N\log(1/\delta)$. The classical cost is $\tilde O(\sqrt N\cdot \mathrm{polylog}(1/\delta))$ [15, 36].
- To our knowledge no classical method in the conductor aspect is asymptotically better than $N^{1/2-o(1)}$ for fixed precision. **[Known; optimality not claimed]**
- The functional equation constrains $\Lambda$, not each derivative of $L$; what it gives for $L$ is stated in Proposition B′.
- Upper bounds on the analytic rank under GRH via explicit formulas (Mestre [59], Bober [48]) are a different tool; we do not analyse their cost.

**Step 5: $p$-Selmer groups by descent.**

- $\mathrm{Sel}_p(E/\mathbb{Q})$ embeds in $A^*/A^{*p}$ for an étale algebra $A$:
  - for $p=2$, $A=\mathbb{Q}[X]/(F)$, where $F$ is the $2$-division cubic [12, 57];
  - for general $p$, $A$ is the algebra of the Galois set $E[p]\smallsetminus\{O\}$, of degree $p^2-1$ [13]; Lemma A.5 constructs it explicitly.
- Inside $A^*/A^{*p}$ the Selmer group lies in the subgroup $A(S,p)$ of classes unramified outside a finite set $S$. That subgroup is described by an exact sequence
  $$0\to \mathcal{O}_{A,S}^*/p\to A(S,p)\to \mathrm{Cl}_S(A)[p]\to 0 .$$
  So it requires **$S$-units and class groups** of the component fields of $A$.
- Inside $A(S,p)$, the Selmer group is cut out by a *global* condition (the image of $H^1(\mathbb{Q},E[p])$ in $A^*/A^{*p}$; for $p=2$, the kernel of the norm to $\mathbb{Q}^*/\mathbb{Q}^{*2}$) and by *local* conditions at the places in $S$ [12, 13, 57].
- Classically, $2$-descent runs in $L_D(1/2,c)$ under GRH and a smoothness heuristic [12, 33]. For $p\ge 3$ the degree $p^2-1$ makes it far more expensive (§7).
- **The degree of the field $\mathbb{Q}(E[p])$.** When $\bar\rho_{E,p}$ is surjective, $\mathbb{Q}(E[p])$ has degree $\#\mathrm{GL}_2(\mathbb{F}_p)=(p^2-1)(p^2-p)$, not $p^2-1$. What has degree $p^2-1$ is the field $\mathbb{Q}(P)$ of a single point $P\in E[p]\smallsetminus\{O\}$, which is a component of $A$ when Galois acts transitively on $E[p]\smallsetminus\{O\}$. The algorithm of [13] works with $A$ and never needs the Galois closure. `verify.py` checks both degrees for $p=2,3$ and the components of $A$ for $p=3,5,7$ (§7).

**Step 6: rational points, generators, height bounds.**

- Silverman's bound [18], and its refinement by Cremona–Prickett–Siksek [19], on $h(P)/2-\hat h(P)$ reduce saturation and generator certification to a finite search [15, 54]. Here $h$ is the naive (Weil) height and $\hat h$ the canonical height.
- The search is exponential in the canonical heights of the generators.
- Under Lang's conjecture [39] (see also Hindry–Silverman [40]), generators can have $\hat h(P)$ as large as $N^{1/2+o(1)}$, which is exponential in $\log N$. **[Heuristic]**
- Writing such a point down in affine coordinates takes $\asymp \hat h(P)$ bits. Any algorithm that outputs generators in that form is therefore exponential on such curves, quantum or not. This *output-size barrier* holds trivially once the heights are large. Whether a polynomial-size representation, such as a straight-line program, can always be computed is **[Open]**.

**Step 7: the regulator.**

- Given points, the canonical heights, and hence the height-pairing determinant, can be computed to absolute precision $2^{-b}$ in time polynomial in the bit size of the points, in $\log H$ and in $b$, once the bad primes are known [63, 64]; Müller–Stoll [64] give such an algorithm with rigorous error control and quasi-linear running time (see [64] for the precise parameters).
- So the regulator inherits the costs of Steps 1 and 6. **[Known]**

**Step 8: Heegner points.**

- When $r_{\rm an}=1$, the Gross–Zagier formula [20] relates $\hat h(y_K)$ to $L'(E,1)L(E^D,1)$.
- Computing $y_K$ through the modular parametrisation needs about $\sqrt N$ terms per digit, to $\asymp \hat h(y_K)$ digits [15, 17]. Heuristically $\hat h(y_K)$ itself grows like a power of $N$.
- The cost is exponential in $\log N$, whatever the height of the generator. **[Known algorithm; heuristic size]**

**Step 9: Euler-system bounds on $\text{Ш}$.**

- If $L(E,1)\neq 0$, then $E(\mathbb{Q})$ and $\text{Ш}$ are finite. If $L(E,1)=0\neq L'(E,1)$, then the rank is $1$ and $\text{Ш}$ is finite. Both follow from Kolyvagin [22, 60] and Kato [23], together with modularity [51] and Gross–Zagier [20]; for the auxiliary twist one needs nonvanishing results [52, 53].
- Making the bound on $\#\text{Ш}$ explicit requires the Heegner index (Step 8) and a separate treatment of a finite set of exceptional primes [46, 47], or Iwasawa-theoretic input [50].
- The exceptional primes are treated by $p$-descents at those primes, so Step 5 enters with $p$ **not fixed**. **[Known]**

**Step 10: Cassels–Tate pairing and higher descents.**

- These separate $\text{Ш}[p]$ from $E(\mathbb{Q})/p$ when $\text{Ш}[p]\neq 0$.
- Examples are Cassels' second $2$-descent [24], the explicit $n$-descent of Cremona–Fisher–O'Neil–Simon–Stoll [14], and the Cassels–Tate pairing on $3$-Selmer groups by Fisher–Newton [25].
- They need arithmetic in further number fields: class groups, units, and solving conics or norm equations. **[Known]**

---

## 4. Quantum algorithms used

**4.1 Shor [2].** Shor's algorithm factors integers and computes discrete logarithms in polynomial time. **[Known]**

**4.2 Hallgren [3, 4]; Schmidt–Vollmer [5].**

- Hallgren gave quantum polynomial-time algorithms for Pell's equation (the regulator) and the principal ideal problem of real quadratic fields (STOC 2002; J. ACM 2007) [3].
- Hallgren [4] and Schmidt–Vollmer [5] treated unit groups, and in [4] also class groups, for fields of **constant degree** (STOC 2005).
- Polynomial means polynomial in $\log|\Delta_K|$ for fixed degree. **[Known]**

**4.3 Eisenträger–Hallgren–Kitaev–Song [6] (STOC 2014).**

- This gives the unit group in time polynomial in the degree and in $\log|\Delta_K|$, through a continuous hidden-subgroup problem over $\mathbb{R}^m$.
- [6] leaves the class group and the principal ideal problem open in arbitrary degree. **[Known]**

**4.4 Biasse–Song [7] (SODA 2016) and the extended paper [8].**

- **$S$-units.** [8, Thm. 1]: there is a quantum algorithm for the $S$-unit group of $K$, in compact representation, that runs in time polynomial in $n=[K:\mathbb{Q}]$, $\log|\Delta_K|$, $|S|$ and $\max_{\mathfrak p\in S}\log \mathcal N(\mathfrak p)$. Here $\Delta_K$ is the discriminant of the maximal order. The algorithm takes approximations of an LLL-reduced integral basis of $\mathcal{O}_K$ as input.
- **Consequences.** [8, Cor. 1] derives class groups, $S$-class groups and class-group discrete logarithms *under GRH*, with the generation bound of [8, §8.2]. It also derives the principal ideal problem *without* a GRH qualifier.
- **Cost of the oracle.** [8, Cor. 2] makes the degree dependence explicit for one call to their oracle, with gate cost
  $$\tilde O\big((n+|S|)^{5.5}(n+\log|\Delta|)^{5.5} n^{17.5}(n^2+\log|\Delta|)^{3.5}\big).$$
  The same paper reports an $n^{31.5}$ dependence for an approach due to de Boer and Felderhoff (as reported in [8]).
- **[Known]**

**4.5 Maximal orders.** The maximal order is not part of the input. Computing it is polynomial-time equivalent to finding the largest squarefree divisor of the discriminant of a defining polynomial (Buchmann–Lenstra [31]), so with Shor it is quantum polynomial in the degree and the logarithmic height. **[Known]**

**4.6 Kedlaya [9].** Kedlaya's algorithm computes the zeta function of a genus-$g$ curve over $\mathbb F_q$ in time polynomial in $g$ and $\log q$. For elliptic curves Schoof's algorithm is already polynomial, so nothing is gained. **[Known]**

**4.7 Amplitude and mean estimation [10, 11].**

- Let $X$ be a random variable that a quantum sampler can prepare coherently, with $\mathrm{Var}(X)\le\sigma^2$.
- Montanaro [11] estimates $\mathbb E X$ to additive error $\varepsilon$, with probability at least $2/3$, using $O\big((\sigma/\varepsilon)\log^{3/2}(\sigma/\varepsilon)\log\log(\sigma/\varepsilon)\big)$ uses of the sampler. Classical Monte Carlo needs $\sigma^2/\varepsilon^2$ samples.
- The dependence on $1/\varepsilon$ is polynomial, not logarithmic. This is what limits Proposition D. **[Known]**

---

## 5. Results

### 5.1 Theorem A: the $2$-Selmer group

**Setting.** Replace $E$ by the isomorphic model $Y^2=F(X)$ with
$$F(X)=X^3+b_2X^2+8b_4X+16b_6\in\mathbb Z[X],$$
obtained by completing the square and scaling ($X=4x+\dots$, so the $b_i$ are the usual invariants). Let $t\in\{0,1,3\}$ be the number of rational roots of $F$ ($t=2$ is impossible, since the third root would then be rational). Let
$$A=\mathbb{Q}[X]/(F)=\prod_{i=1}^{k}K_i,\qquad \theta=(\theta_1,\dots,\theta_k)\ \text{the image of } X,$$
where the $K_i$ correspond to the irreducible factors $F_i$ of $F$ and $\theta_i$ is the class of $X$ in $K_i=\mathbb{Q}[X]/(F_i)$. There are exactly three cases:

- **irreducible** ($t=0$): $k=1$ and $A=K_1$ is a cubic field;
- **partially split** ($t=1$): $k=2$ and $A=\mathbb{Q}\times K$ with $K$ quadratic;
- **completely split** ($t=3$): $k=3$ and $A=\mathbb{Q}^3$.

Everything below is stated for a general $k$ and done componentwise; nothing distinguishes the three cases except the list of components. Let $S$ be the set of primes of $A$ (that is, the primes of the $K_i$) above $2\,\mathrm{disc}(F)$, and $S_{\mathbb Q}$ the set of rational primes below $S$; we have $\mathrm{disc}(F)=2^{8}\Delta$.

The group $E(\mathbb{Q})[2]$ consists of $O$ and the $t$ points $(e,0)$ with $F(e)=0$, $e\in\mathbb{Q}$. It is an $\mathbb F_2$-vector space with $1+t$ elements, so
$$\dim_{\mathbb F_2}E(\mathbb{Q})[2]=\log_2(1+t)\in\{0,1,2\}.$$

The $2$-descent map $\delta:E(\mathbb{Q})/2E(\mathbb{Q})\to A^*/A^{*2}=\prod_iK_i^*/K_i^{*2}$ sends $(X_0,Y_0)$ with $Y_0\neq0$ to $(X_0-\theta_i)_i$. At a rational $2$-torsion point $(e,0)$, $e=\theta_j\in K_j=\mathbb{Q}$, the $j$-th coordinate $e-\theta_j=0$ is replaced by $(F/F_j)(e)=\prod_{i\neq j}\mathrm N_{K_i/\mathbb{Q}}(e-\theta_i)$, which makes the norm a square. For $A=\mathbb{Q}^3$ this is the map of Silverman [67, Prop. X.1.4]; for $A=\mathbb{Q}\times K$ it is equivalent to descent via $2$-isogeny as in Cremona [15, Ch. 3, two-descent via 2-isogeny]; for a cubic field it is the map of [12, §1], [57]. Its local analogue at a place $v$ is $\delta_v:E(\mathbb{Q}_v)/2\to(A\otimes\mathbb{Q}_v)^*/2$.

**Fact A.0 [Known]** (Schaefer [57] and Schaefer–Stoll [13] for any étale cubic $A$; for $t=3$ also [67, §X.1]; Cremona [15, Ch. 3] for the classical forms of $2$-descent).
$$\mathrm{Sel}_2(E/\mathbb{Q})=\{\xi\in A(S,2)\ :\ \mathrm N_{A/\mathbb{Q}}(\xi)\in\mathbb{Q}^{*2},\ \ \mathrm{res}_v(\xi)\in\delta_v\big(E(\mathbb{Q}_v)/2E(\mathbb{Q}_v)\big)\ \text{for all } v\in S_{\mathbb Q}\cup\{\infty\}\},$$
where $A(S,2)=\{\xi\in A^*/A^{*2}: v_{\mathfrak q}(\xi_i)\equiv0\ (2)\ \text{for every } i \text{ and every prime } \mathfrak q\notin S \text{ of } K_i\}$ and $\mathrm N_{A/\mathbb{Q}}(\xi)=\prod_i\mathrm N_{K_i/\mathbb{Q}}(\xi_i)$. The kernel of the norm $A^*/A^{*2}\to\mathbb{Q}^*/\mathbb{Q}^{*2}$ is the image of $H^1(\mathbb{Q},E[2])$; for $A=\mathbb{Q}^3$ it is the set of triples $(d_1,d_2,d_1d_2)$, as in [67, Prop. X.1.4]. At places $v\notin S_{\mathbb Q}\cup\{\infty\}$ the local condition is exactly that $\xi$ be unramified. Moreover, if $t_v$ is the number of roots of $F$ in $\mathbb{Q}_v$, then $\dim_{\mathbb F_2}\delta_\ell(E(\mathbb{Q}_\ell)/2)=\log_2(1+t_\ell)+[\ell=2]$ for finite $\ell$, and $\dim\delta_\infty(E(\mathbb R)/2)=\log_2(1+t_\infty)-1$.

The rank is extracted as follows. Since $E(\mathbb{Q})\cong\mathbb Z^r\oplus E(\mathbb{Q})_{\rm tors}$ and a finite abelian group $T$ satisfies $\dim T/2T=\dim T[2]$, we get $\dim E(\mathbb{Q})/2E(\mathbb{Q})=r+\log_2(1+t)$. As $\delta$ embeds $E(\mathbb{Q})/2E(\mathbb{Q})$ in $\mathrm{Sel}_2$,
$$r\ \le\ \dim_{\mathbb F_2}\mathrm{Sel}_2(E/\mathbb{Q})-\log_2(1+t).\tag{A.1}$$
For $E:y^2=x^3-x$ ($t=3$) one has $\dim\mathrm{Sel}_2=2$, with the four classes $(1,1,1)$, $(1,-1,-1)$, $(2,1,2)$, $(2,-1,-2)$ in coordinates ordered by the roots $(-1,0,1)$, and (A.1) gives $r\le 0$ (checks S3R.x3-x; the count "$\dim E(\mathbb{Q})[2]=t$" would give the impossible value $-1$, check S3R.NC1).

**Lemma A.1 (parameters).** **[Theorem]** Let $A=\prod_{i=1}^kK_i$ be as above, $n_i=[K_i:\mathbb{Q}]$.

1. $\sum_i n_i=3$, and $k=1,2,3$ for $t=0,1,3$.
2. Each $K_i$ is defined by a factor $F_i$ of $F$, whose logarithmic height is $O(\log H)$. Hence $\log|\Delta_{K_i}|\le\log|\mathrm{disc}(F)|=O(\log H)$.
3. $|S|\le 3(1+\omega(\Delta))=O(\log H)$, and $\log\mathcal N(\mathfrak p)\le 3\log(2|\Delta|)=O(\log H)$ for $\mathfrak p\in S$.
4. Under GRH, the primes of norm at most $B_i=48\log^2|\Delta_{K_i}|$ generate $\mathrm{Cl}(K_i)$ [8, §8.2], [32]; for $K_i=\mathbb{Q}$ the class group is trivial. The set $S'=S\cup\{\mathfrak q:\mathcal N\mathfrak q\le \max_i B_i\}$ has $|S'|=O(\log^2 H)$, and each of its primes has $\log\mathcal N\mathfrak q=O(\log H)$. Write $S'_i$ for the primes of $S'$ in $K_i$.
5. *(Torsion, componentwise.)* $\mathcal O^*_{A,S'}=\prod_i\mathcal O^*_{K_i,S'_i}$, and its torsion subgroup is $\prod_i\mu(K_i)$, a product of $k$ cyclic groups of even order. For $A=\mathbb{Q}^3$ it is $(\mathbb Z/2)^3$, which is not cyclic. If $\zeta_i$ generates $\mu(K_i)$ and $\varepsilon_i\in A$ has $\zeta_i$ in slot $i$ and $1$ elsewhere, then the classes of $\varepsilon_1,\dots,\varepsilon_k$ form a basis of the image of the torsion in $\mathcal O^*_{A,S'}/2$, which therefore has dimension $k$.
6. $\dim_{\mathbb F_2}\mathcal O^*_{A,S'}/2=k+m$, where $m=\sum_i\big(r_1(K_i)+r_2(K_i)-1+|S'_i|\big)=O(\log^2H)$.

*Proof.* (1)–(4) as stated: the discriminant of $K_i$ divides that of $F_i$, which divides $\mathrm{disc}(F)$ up to a bounded factor; $\omega(\Delta)\le\log_2|\Delta|$; there are at most $3B$ primes of $A$ of norm at most $B$. (5): the product decomposition is the Chinese remainder theorem. $\mu(K_i)$ is cyclic of even order, so $\mu(K_i)/\mu(K_i)^2\cong\mathbb Z/2$ is generated by $\zeta_i$; and $\zeta_i$ is not the square of an $S'$-unit $w$, since such a $w$ would be a root of unity. (6): Dirichlet's $S$-unit theorem in each component. ∎

The point of (5) is that the diagonal element $-1=(-1,\dots,-1)$ spans only a line in the $k$-dimensional torsion part; a basis built from it alone misses Selmer classes such as $(1,-1,-1)$ on $y^2=x^3-x$ (check S3R.NC2).

**Theorem A.** **[Theorem | GRH]** There is a quantum algorithm that, on input an integral Weierstrass model of $E/\mathbb{Q}$ of height $H$, outputs with probability at least $2/3$ an $\mathbb F_2$-basis of $\mathrm{Sel}_2(E/\mathbb{Q})$, each basis element written as a $k$-tuple of compact representations in $\prod_iK_i^*/K_i^{*2}$, together with $t$. It runs in time polynomial in $\log H$, in each of the three cases $t=0,1,3$. The output is correct if GRH holds for the Dedekind zeta functions of the components of $A$. Consequently, under GRH, the upper bound (A.1) on the rank is computable in quantum polynomial time. The best classical algorithms known to us are subexponential under GRH and a smoothness heuristic [12, 33].

*Proof.* We go step by step, with the costs.

1. *Factor $\Delta$ and $\mathrm{disc}(F)$* (Shor [2]), and run Tate's algorithm [38] to obtain the minimal model, $N$ and the bad primes. This takes quantum polynomial time and determines $S_{\mathbb Q}$.
2. *Construct $A$.* Factor $F$ over $\mathbb{Q}$ in classical polynomial time [55]. This gives $k$, $t$, the $F_i$ and the $\theta_i$. By Lemma A.1 each component has degree at most $3$ and logarithmic height $O(\log H)$.
3. *Maximal orders.* Using the factorisation of $\mathrm{disc}(F)$ from step 1, compute $\mathcal{O}_{K_i}$ by [31] and LLL-reduce the integral bases, as [8] requires. Factor each $\ell\in S_{\mathbb Q}$ and each rational prime $\ell\le\max_iB_i$ into primes of each $K_i$ (classical polynomial time, since the degree is at most $3$ and these $\ell$ are known). This gives $S$, $S'$ and the $S'_i$.
4. *$S'$-units, componentwise.* For each $i$ with $n_i\ge2$, run [8, Thm. 1] on $K_i$ with the primes $S'_i$. By Lemma A.1 every parameter of [8] is $O(\log^2H)$, so this takes quantum polynomial time. It returns $u_{i,1},\dots,u_{i,m_i}$, a basis of $\mathcal O^*_{K_i,S'_i}$ modulo $\mu(K_i)$, in compact representation, $m_i=r_1(K_i)+r_2(K_i)-1+|S'_i|$. A generator $\zeta_i$ of $\mu(K_i)$ is found classically: $\mu(K_i)=\{\pm1\}$ unless $K_i=\mathbb{Q}(i)$ or $\mathbb{Q}(\sqrt{-3})$, which is read off from $F_i$. For each $i$ with $K_i=\mathbb{Q}$, no quantum step is needed: $\zeta_i=-1$ and the $u_{i,j}$ are the primes in $S'_i$. Embed everything in $A$: $\varepsilon_i$ as in Lemma A.1(5), and $U_{i,j}$ with $u_{i,j}$ in slot $i$ and $1$ elsewhere. By Lemma A.1(5)–(6) the $k+m$ elements
   $$\varepsilon_1,\dots,\varepsilon_k,\qquad U_{i,j}\ (1\le i\le k,\ 1\le j\le m_i)$$
   give an $\mathbb F_2$-basis of $\mathcal O^*_{A,S'}/2$.
5. *Compute $A(S,2)$.* Under GRH, $S'_i$ generates $\mathrm{Cl}(K_i)$ for every $i$, and then
   $$A(S,2)=\{x\in\mathcal{O}^*_{A,S'}/2\ :\ v_{\mathfrak q}(x_i)\equiv 0 \ (\mathrm{mod}\ 2)\ \text{for all } i \text{ and all}\ \mathfrak q\in S'_i\smallsetminus S\}.$$
   This is checked in each component. If $x_i\in K_i^*$ has $(x_i)=\mathfrak a^2\mathfrak b$ with $\mathfrak b$ supported on $S$, then, since $S'_i$ generates $\mathrm{Cl}(K_i)$, $\mathfrak a=(\alpha)\mathfrak c$ with $\mathfrak c$ supported on $S'_i$, and $x_i\alpha^{-2}$ is an $S'_i$-unit with even valuations at $S'_i\smallsetminus S$ in the same square class. The converse is immediate. An $S'$-unit of $A$ is a square in $A^*$ exactly when each coordinate is the square of an $S'_i$-unit, so $\mathcal{O}^*_{A,S'}/2$ injects into $A^*/A^{*2}$. The right-hand side is therefore the kernel of an $\mathbb F_2$-linear map $\mathbb F_2^{k+m}\to\mathbb F_2^{|S'\smallsetminus S|}$. The row of a prime $\mathfrak q\in S'_i\smallsetminus S$ is zero in the columns of the generators supported in other components, and has entries $v_{\mathfrak q}(u_{i,j})\bmod2=\sum_le_{l}v_{\mathfrak q}(\gamma_{l})\bmod 2$ for $u_{i,j}=\prod_l\gamma_l^{e_l}$; the columns of the $\varepsilon_i$ are zero. These entries are computed factor by factor in polynomial time. Gaussian elimination gives a basis of $A(S,2)$, each element a product of the basis elements of step 4 and hence again a tuple of compact representations.
6. *Global condition (norm), componentwise.* For a generator $U$ supported in slot $i$, $\mathrm N_{A/\mathbb{Q}}(U)=\mathrm N_{K_i/\mathbb{Q}}(U_i)$, and the norm is multiplicative. $\mathrm N_{K_i/\mathbb{Q}}(u)$ is a $T$-unit in $\mathbb{Q}^*$, where $T$ is the set of rational primes below $S'$, and its square class is determined by its sign and its valuations modulo $2$ at the primes of $T$. For $u=\prod_l\gamma_l^{e_l}$,
   $$\mathrm{sign}\,\mathrm N(u)=\prod_l \mathrm{sign}\,\mathrm N(\gamma_l)^{e_l},\qquad v_\ell(\mathrm N u)=\sum_l e_l\sum_{\mathfrak q\mid\ell}f(\mathfrak q/\ell)\,v_{\mathfrak q}(\gamma_l),$$
   and for $\varepsilon_i$ the norm is $\mathrm N_{K_i/\mathbb{Q}}(\zeta_i)=\pm1$. So the norm condition is $|T|+1=O(\log^2H)$ linear equations over $\mathbb F_2$ in $k+m$ unknowns, with coefficients computed in polynomial time. No large number is ever expanded.
7. *Local conditions, componentwise.* For each place $v\in S_{\mathbb Q}\cup\{\infty\}$ we need an $\mathbb F_2$-linear injection $\chi_v:(A\otimes\mathbb{Q}_v)^*/2\to\mathbb F_2^{d_v}$ evaluated on compact representations, and the image $W_v=\chi_v\big(\delta_v(E(\mathbb{Q}_v)/2)\big)$.
   - *Finite $v=\ell$.* $(A\otimes\mathbb{Q}_\ell)^*/2=\prod_i\prod_{\mathfrak p\mid\ell}K_{i,\mathfrak p}^*/K_{i,\mathfrak p}^{*2}$, and $\chi_\ell$ is the concatenation of the following characters $\chi_{\mathfrak p}$. Fix $\mathfrak p$, with ramification index $e\le3$, and an element $\tau_{\mathfrak p}\in K_i$ with $v_{\mathfrak p}(\tau_{\mathfrak p})=-1$. For $x\in K_{i,\mathfrak p}^*$ put $\chi_{\mathfrak p}(x)=(v_{\mathfrak p}(x)\bmod 2,\ [x\tau_{\mathfrak p}^{v_{\mathfrak p}(x)}])$, where $[\,\cdot\,]$ is the class of a $\mathfrak p$-unit in $(\mathcal O/\mathfrak p^{a})^*/((\mathcal O/\mathfrak p^{a})^*)^2$, with $a=1$ for odd $\ell$ and $a=2e+1$ for $\ell=2$. By Hensel's lemma a $\mathfrak p$-unit is a square in $K_{i,\mathfrak p}$ if and only if it is a square modulo $\mathfrak p^{a}$, so $\chi_{\mathfrak p}$ is injective on $K_{i,\mathfrak p}^*/K_{i,\mathfrak p}^{*2}$. On $u=\prod_l\gamma_l^{e_l}$ we have $u\tau^{v(u)}=\prod_l(\gamma_l\tau^{v(\gamma_l)})^{e_l}$, a product of $\mathfrak p$-units of polynomial size, which we reduce modulo $\mathfrak p^{a}$ and raise to the powers $e_l$ by repeated squaring. For odd $\ell$ the square class is a quadratic character of $\mathcal O/\mathfrak p$ (Euler's criterion). For $\ell=2$ the group $(\mathcal O/\mathfrak p^{2e+1})^*$ has order at most $7\cdot2^{6}$, so its square classes are found by constant-size linear algebra. For $K_i=\mathbb{Q}$ this is the familiar description of $\mathbb{Q}_\ell^*/\mathbb{Q}_\ell^{*2}$ by valuation parity and a Legendre symbol, or the residue modulo $8$.
   - *Real place.* $A\otimes\mathbb R\cong\mathbb R^{r_1(A)}\times\mathbb C^{r_2(A)}$, where $r_1(A)=t_\infty\in\{1,3\}$ is the number of real roots of $F$, and $\chi_\infty(u)$ is the vector of signs of $u_i$ under the real embeddings of all components, $\prod_l\mathrm{sign}(\sigma(\gamma_l))^{e_l}$; each sign is computed by isolating real roots to polynomial precision. $W_\infty$ is $0$ if $t_\infty=1$, and is spanned by $\chi_\infty(X_0-\theta)$ for any rational $X_0$ strictly between the two smallest real roots if $t_\infty=3$.
   - *Local images at finite places.* By Fact A.0, $W_\ell$ has the known dimension $\log_2(1+t_\ell)+[\ell=2]\le 3$. Siksek–Smart [12, §3] give polynomial-time local solubility tests for $2$-descent, deciding whether a given class lies in the local image. Since $(A\otimes\mathbb{Q}_\ell)^*/2$ has at most $2^9$ elements, each represented by an element of $A$ of polynomial size (Chinese remainder theorem), testing every class yields $W_\ell$ in polynomial time. These tests depend only on $E$ and $F$ over $\mathbb{Q}_\ell$, through the étale algebra $A\otimes\mathbb{Q}_\ell$, which is a product of local fields in every case; the hypothesis that $F$ has no rational root enters only in the global setup of [12, §1]. Indeed, an $F$ irreducible over $\mathbb{Q}$ may split completely over $\mathbb{Q}_\ell$, so the local tests already cover every local splitting type. We apply them to $A\otimes\mathbb{Q}_\ell$ for each $\ell\in S_{\mathbb Q}$ and transport the result to the coordinates $\chi_\ell$. (Our implementation in §7 instead samples local points $x\in\mathbb{Q}_\ell$ with $F(x)\in\mathbb{Q}_\ell^{*2}$, maps $x-\theta$ through $\chi_\ell$, and stops when the span reaches the known dimension. Its output is exact, because every vector is the image of a genuine local point, but we do not bound its expected running time and do not use it in the proof.)

   The local condition at $v$ says that $\chi_v(\mathrm{res}_v\,\xi)\in W_v$. Since $\dim_{\mathbb F_2}(A\otimes\mathbb{Q}_v)^*/2\le 9$, this is at most $9$ linear equations per place, each computed column by column on the $k+m$ generators.
8. *Linear algebra and rank extraction.* Stack the equations of steps 5–7 into one matrix over $\mathbb F_2$ with $k+m=O(\log^2H)$ columns and $O(\log^2H)$ rows. Its kernel is $\mathrm{Sel}_2(E/\mathbb{Q})$, with basis vectors that are exponent vectors on the generators of step 4, hence tuples of compact representations. Output this basis and $t$; the rank bound is (A.1), $\dim\mathrm{Sel}_2-\log_2(1+t)$.

The quantum steps have bounded error. There are polynomially many of them, so the failure probability can be made smaller than $1/3$ by repetition and a union bound. Correctness uses GRH only in step 5, and only for components of degree at least $2$. ∎

**Remarks.**

1. **GRH is not removed.** Without GRH the algorithm still runs in polynomial time. If $S'$ fails to generate $\mathrm{Cl}(K_i)$, however, step 5 returns only a *subgroup* of $A(S,2)$, and hence possibly a subgroup of $\mathrm{Sel}_2$. That can make the "upper bound" on the rank too small, the wrong direction: for 5077a1 the cubic field has class group $\mathbb{Z}/2$, and ignoring it yields a "Selmer rank" of $2<3=\mathrm{rank}$ (check S3.NC1). For $A=\mathbb{Q}^3$ no class group enters, and the algorithm is classical polynomial time given the factorisation of $\Delta$. Certifying class groups unconditionally uses Minkowski-type bounds and is exponential; we know of no polynomial-time quantum replacement. **[Open]**
2. **What Theorem A does not give.** It does not give the rank when $\text{Ш}[2]\neq 0$, because $\mathrm{Sel}_2$ then strictly overestimates $E(\mathbb{Q})/2$: 571a1 has $\dim\mathrm{Sel}_2=2$ and rank $0$. Nor does it give $\#\text{Ш}$. The parity of the $p^\infty$-Selmer rank equals that of the analytic rank [56], but parity alone does not determine the rank.

### 5.2 Fixed odd $p$: the torsion-point algebra, $A(S,p)$, and what is conditional

For odd $p$ the descent algebra is the algebra of the Galois set $E[p]\smallsetminus\{O\}$ [13],
$$A_p=\mathrm{Map}_{G_{\mathbb{Q}}}\big(E[p]\smallsetminus\{O\},\overline{\mathbb{Q}}\big)=\prod_j K_j,$$
with one component $K_j\cong\mathbb{Q}(P)$ for each Galois orbit, $P$ a point of the orbit. It has degree $p^2-1$. We now give an explicit construction of $A_p$ that is correct for every curve. Note that the $y$-coordinate alone need not separate the points: for $y^2=x^3+1$ and $p=3$,
$$\mathrm{Res}_x\big(3x(x^3+4),\,y^2-x^3-1\big)=27(y-1)(y+1)(y^2+3)^3,$$
which has a repeated factor; its squarefree part has degree $4$, not $8$ (check S4.NC1).

**Notation.** Put $Y=2y+a_1x+a_3$, so that $Y^2=g(x):=4x^3+b_2x^2+2b_4x+b_6$, and negation acts by $(x,Y)\mapsto(x,-Y)$. Let $\psi_p\in\mathbb Z[x]$ be the $p$-division polynomial, of degree $m=(p^2-1)/2$ and leading coefficient $p$. Its roots are the $x$-coordinates of the nonzero $p$-torsion points, and each root is the $x$-coordinate of exactly two points $\pm P$; hence $\psi_p$ is squarefree. For an integer $c$ put
$$G_c(x,u)=(u-cx)^2-g(x),\qquad R_c(u)=\mathrm{Res}_x\big(\psi_p(x),G_c(x,u)\big)\in\mathbb Z[u].$$

**Lemma A.5 (separating element).** **[Theorem]** Let $p$ be odd.

1. $R_c(u)=p^3\prod_{P\in E[p]\smallsetminus\{O\}}\big(u-u_P(c)\big)$ with $u_P(c)=Y(P)+c\,x(P)$. In particular $\deg R_c=p^2-1$.
2. $R_c$ is squarefree if and only if $c$ *separates* $E[p]\smallsetminus\{O\}$, i.e. $u_P(c)\neq u_Q(c)$ for $P\neq Q$. At most $\binom{p^2-1}{2}-m$ values of $c\in\mathbb{Q}$ fail to separate.
3. Consequently some $c\in\{0,1,\dots,\binom{p^2-1}{2}\}$ separates, and the least such $c$ is found deterministically by at most $\binom{p^2-1}{2}+1$ computations of $R_c$ and $\gcd(R_c,R_c')$.
4. If $c$ separates, the map $\mathbb{Q}[u]/(R_c)\to A_p$, $u\mapsto(P\mapsto u_P(c))$, is an isomorphism of $\mathbb{Q}$-algebras. The irreducible factors $h_j$ of $R_c$ correspond bijectively to the Galois orbits on $E[p]\smallsetminus\{O\}$, with $K_j=\mathbb{Q}[u]/(h_j)\cong\mathbb{Q}(P)$ for $P$ in the orbit, $\deg h_j$ equal to the orbit size, and $\sum_j\deg h_j=p^2-1$. In $K_j$, $x(P)$ is the unique root of $\gcd\big(\psi_p(x),G_c(x,u)\big)\in K_j[x]$, which is linear, and $Y(P)=u-c\,x(P)$.

*Proof.* (1) By the product formula for resultants, $R_c(u)=\mathrm{lc}(\psi_p)^{3}\prod_{\psi_p(x_0)=0}G_c(x_0,u)$, and $\mathrm{lc}(\psi_p)=p$. For a root $x_0=x(P)$, $G_c(x_0,u)=(u-cx_0)^2-Y(P)^2=(u-u_P(c))(u-u_{-P}(c))$, since $Y(-P)=-Y(P)$. Each pair $\{P,-P\}$ occurs for exactly one root $x_0$.
(2) The first statement follows from (1). Let $P\neq Q$. If $x(P)=x(Q)$, then $Q=-P$ and $u_P(c)-u_Q(c)=2Y(P)\neq0$ for every $c$, because $P\notin E[2]$ when $p$ is odd. If $x(P)\neq x(Q)$, then $u_P(c)=u_Q(c)$ for exactly one $c=-(Y(P)-Y(Q))/(x(P)-x(Q))$. So at most one value of $c$ fails per unordered pair with distinct $x$-coordinates, and there are $\binom{p^2-1}{2}-m$ such pairs.
(3) The set $\{0,\dots,\binom{p^2-1}{2}\}$ has more elements than the number of failing values. Squarefreeness is $\gcd(R_c,R_c')=1$.
(4) If $c$ separates, $R_c$ is squarefree of degree $p^2-1=\#(E[p]\smallsetminus\{O\})$, and the map is a $G_{\mathbb{Q}}$-equivariant bijection between the roots of $R_c$ and the points; this gives the algebra isomorphism and the correspondence between irreducible factors and orbits. A root $x_1$ of $\psi_p$ with $(u_P-cx_1)^2=g(x_1)$ gives a point $Q=(x_1,u_P-cx_1)$ with $u_Q=u_P$, so $Q=P$ by separation; hence the gcd is $x-x(P)$. ∎

The same algebra has a two-step description, which we use as an independent check (check S4): first the $x$-coordinate algebra $B=\mathbb{Q}[x]/(\psi_p)=\prod_lL_l$, of degree $m$, and then $A_p=B[Y]/(Y^2-g(x))$, componentwise. Since $g(x(P))\neq0$, each factor $L_l$ gives either one component $L_l(\sqrt{g})$ of degree $2[L_l:\mathbb{Q}]$, or two components $L_l\times L_l$ when $g$ is a square in $L_l$. In the proof we use the single-polynomial construction of Lemma A.5 because Biasse–Song's algorithm takes absolute defining polynomials.

**Lemma A.6 (degree and height).** **[Theorem]** Fix an odd prime $p$, and let $c\le\binom{p^2-1}{2}$ be as in Lemma A.5(3). Write $\|\cdot\|_1$ for the sum of the absolute values of the coefficients. Then
$$\log\|R_c\|_1\ \le\ \log\big((m+3)!\big)+3\log\|\psi_p\|_1+m\log\|G_c\|_1\ \le\ 4(p^2-1)\log H+O_p(1).$$
Every irreducible factor $h_j$ of $R_c$ has $\log\|h_j\|_1\le\log\|R_c\|_1+(p^2-1)\log2$ and a leading coefficient dividing $p^3$; the monic integral polynomial $\tilde h_j(u)=\mathrm{lc}(h_j)^{d_j-1}h_j(u/\mathrm{lc}(h_j))$, $d_j=\deg h_j$, defines $K_j$ and has $\log\|\tilde h_j\|_1\le\log\|h_j\|_1+3(d_j-1)\log p$. Hence $\log|\Delta_{K_j}|\le\log|\mathrm{disc}(\tilde h_j)|=O_p(\log H)$.

*Proof.* The Sylvester matrix of $\psi_p$ and $G_c$ (as polynomials in $x$) has $3$ rows of coefficients of $\psi_p$ and $m$ rows of coefficients of $G_c$, which are polynomials in $u$ of degree at most $2$. Each term of the Leibniz expansion is a product of $3$ coefficients of $\psi_p$ and $m$ coefficients of $G_c$, and $\|\cdot\|_1$ is submultiplicative; there are at most $(m+3)!$ terms. This gives the first inequality. For the second: $\psi_p$ is a fixed polynomial in $x,a_1,\dots,a_6$ with integer coefficients, isobaric of weight $p^2-1$ when $a_i$ has weight $i$ and $x$ has weight $2$. The coefficient of $x^{m-s}$ is therefore a sum of $O_p(1)$ monomials $\prod_ia_i^{e_i}$ with $\sum_i ie_i=2s$, hence of total degree at most $2s\le p^2-1$, and $\log\|\psi_p\|_1\le(p^2-1)\log H+O_p(1)$. Next, $\|G_c\|_1\le(1+c)^2+\|g\|_1$, where $\|g\|_1=O(H^2)$ because $b_2,b_4,b_6$ are quadratic in the $a_i$, and $c\le p^4$; so $m\log\|G_c\|_1\le 2m\log H+O_p(1)=(p^2-1)\log H+O_p(1)$. Adding up gives $4(p^2-1)\log H+O_p(1)$. The factor bound is Mignotte's [16, §3.5]. The leading coefficient of $R_c$ is $p^3$ by Lemma A.5(1), so $\mathrm{lc}(h_j)\mid p^3$. The bound $|\mathrm{disc}(h)|\le d^d\|h\|_2^{2d-2}$ gives the last claim, since $\Delta_{K_j}$ divides $\mathrm{disc}(\tilde h_j)$. ∎

`verify.py` (S4) checks the inequality $\log\|R_c\|_1\le\log((m+3)!)+3\log\|\psi_p\|_1+m\log\|G_c\|_1$ on curves with coefficients up to $10^{13}$ for $p=3,5$; the ratio $\log\|R_c\|_1/\log H$ is at most about $26$ there, against $4(p^2-1)=32$ and $96$ in the asymptotic bound.

**Proposition A.3.** **[Theorem | GRH]** Fix an odd prime $p$, and let $S$ be the set of primes of $A_p$ above $pN$. There is a quantum algorithm that outputs, with probability at least $2/3$, the components $K_j$ of $A_p$ (by the construction of Lemma A.5) and a basis of $A_p(S,p)=\{\xi\in A_p^*/A_p^{*p}:\ v_{\mathfrak q}(\xi_j)\equiv0\ (p)\ \text{for all}\ j\ \text{and}\ \mathfrak q\notin S\}$ in compact representation, in time polynomial in $\log H$ (exponent and constants depending on $p$), correct under GRH.

*Proof.* Construct $A_p$ by Lemma A.5: at most $\binom{p^2-1}{2}+1=O_p(1)$ resultants and gcds of polynomials whose degree is $O_p(1)$ and whose height is $O_p(\log H)$ by Lemma A.6, then the factorisation of $R_c$ [55]. By Lemma A.6, each $K_j$ has degree at most $p^2-1$ and $\log|\Delta_{K_j}|=O_p(\log H)$; also $|S|\le(p^2-1)(1+\omega(pN))$, and under GRH $|S'|=O_p(\log^2H)$ with the bound of Lemma A.1(4) applied to each $K_j$. Steps 3–5 of the proof of Theorem A then go through componentwise with $2$ replaced by $p$. The torsion of $\mathcal O^*_{A_p,S'}$ is $\prod_j\mu(K_j)$, and its image modulo $p$-th powers is $\prod_j\mu(K_j)/\mu(K_j)^p$, of dimension equal to the number of components that contain $\zeta_p$; a basis consists of the elements with a generator of $\mu(K_j)$ in slot $j$ and $1$ elsewhere, for those $j$. An $S'$-unit is a $p$-th power in $A_p^*$ exactly when it is the $p$-th power of an $S'$-unit, and the $S'$-unit argument of step 5 holds verbatim with $p$-th powers. ∎

To pass from $A_p(S,p)$ to $\mathrm{Sel}_p$ one needs a global condition and local conditions, as in Fact A.0. For $p=2$ both are explicit (steps 6–7). For odd $p$ we name what is missing.

**Hypothesis $\mathrm{L}_p$ (local images).** For fixed odd $p$, there is a classical randomized algorithm that, given $E$ and a prime $\ell\mid pN$ or the real place, computes the image of $E(\mathbb{Q}_\ell)/pE(\mathbb{Q}_\ell)$ in $(A_p\otimes\mathbb{Q}_\ell)^*/p$, as a subspace with respect to explicit local characters that can be evaluated on compact representations, in time polynomial in $\log H$.

The image has dimension $\dim_{\mathbb F_p}E(\mathbb{Q}_\ell)[p]+[\ell=p]\le 3$; we have not proved a uniform bound on the $\ell$-adic precision or the sampling time needed to find it.

**Hypothesis $\mathrm{G}_p$ (global image).** For fixed odd $p$, there is a classical or quantum algorithm that, given $E$ and compact representations of a basis of $A_p(S,p)$, outputs a basis of the subspace lying in the image of $H^1(\mathbb{Q},E[p])\to A_p^*/A_p^{*p}$, in time polynomial in $\log H$.

For $p=2$ this image is the kernel of the norm, which step 6 evaluates. For odd $p$, Schaefer–Stoll [13] describe it through further homomorphisms into other étale algebras built from $E[p]$. Proving $\mathrm{G}_p$ along these lines would require making those maps and algebras explicit, with degree and height bounds as in Lemma A.6, and a polynomial-time $p$-th-power test on compact representations. We have not done this.

**Theorem A′.** **[Conditional: GRH + $\mathrm{L}_p$ + $\mathrm{G}_p$]** Fix an odd prime $p$ and assume GRH, $\mathrm{L}_p$ and $\mathrm{G}_p$. Then $\mathrm{Sel}_p(E/\mathbb{Q})$ is computable in quantum time polynomial in $\log H$, with exponent and constants depending on $p$.

*Proof.* Proposition A.3 gives $A_p(S,p)$; $\mathrm{G}_p$ gives the subspace satisfying the global condition; $\mathrm{L}_p$ gives the local images; linear algebra over $\mathbb F_p$ on spaces of dimension $O_p(\log^2H)$ finishes. ∎

**Remark (uniformity in $p$).** Lemma A.5 tries $O(p^4)$ values of $c$, and the algorithm of [8] is polynomial in the degree $p^2-1$, so Proposition A.3 is polynomial in $p$ as well, apart from the constants hidden in $O_p(1)$ in Lemma A.6. We claim nothing uniform in $p$ beyond that; $\mathrm{L}_p$ and $\mathrm{G}_p$ are stated for fixed $p$. Uniformity matters for Step 9. **[Open]**

### 5.3 Corollary A.2: certifying the rank

A Selmer upper bound alone is never a lower bound. The lower bound must come from points, and the points must be shown to be **independent modulo torsion**.

Two pitfalls make this precise.

- *Degenerate points.* For 571a1, $\dim\mathrm{Sel}_2-\log_2(1+t)=2-0=2$ while the rank is $0$. The pair $P_1=P_2=O$ has the right number of points and the right Selmer bound, yet certifies nothing. Any rank certificate must therefore include an independence certificate.
- *The torsion image.* Independence in $E(\mathbb{Q})/pE(\mathbb{Q})$ does not imply independence modulo torsion. In the abstract group $\mathbb Z\oplus\mathbb Z/p$, with $P$ a generator of $\mathbb Z$ and $T$ of order $p$, the classes of $P$ and $P+T$ are independent modulo $p$, but their images modulo torsion coincide. This happens on actual curves: on $y^2=x^3-2x$, with $E(\mathbb{Q})\cong\mathbb Z\oplus\mathbb Z/2$, $P=(-1,1)$ and $T=(0,0)$, the points $P$ and $P+T=(2,2)$ are independent in $E(\mathbb{Q})/2E(\mathbb{Q})$, and their images in $E(\mathbb F_3)/2\times E(\mathbb F_5)/2$ are independent too (check S9.NC2).

**Lemma A.4 (reduction modulo the torsion image).** **[Theorem]** Let $\ell$ be a prime, $\mathcal T=E(\mathbb{Q})_{\rm tors}$, and $q_1,\dots,q_m$ primes of good reduction. If the images of $P_1,\dots,P_r\in E(\mathbb{Q})$ in
$$\bigoplus_{j=1}^m E(\mathbb F_{q_j})\big/\big(\ell E(\mathbb F_{q_j})+\mathrm{red}_{q_j}(\mathcal T)\big)$$
are $\mathbb F_\ell$-linearly independent, then $P_1,\dots,P_r$ are independent modulo torsion.

*Proof.* The map $E(\mathbb{Q})\to\bigoplus_j E(\mathbb F_{q_j})/(\ell E(\mathbb F_{q_j})+\mathrm{red}_{q_j}\mathcal T)$ is a homomorphism that kills $\ell E(\mathbb{Q})+\mathcal T$. Suppose $\sum_i n_iP_i\in\mathcal T$ with integers $n_i$ not all zero. Let $g=\gcd(n_i)$. Then $g\cdot\sum_i(n_i/g)P_i$ is torsion, so $\sum_i(n_i/g)P_i\in\mathcal T$, and some $n_i/g$ is prime to $\ell$. Reducing this relation gives a nontrivial $\mathbb F_\ell$-relation among the images, a contradiction. ∎

In the example above, $P$ and $P+T$ have the same image in $E(\mathbb F_q)/(2E(\mathbb F_q)+\mathrm{red}_q\mathcal T)$ for every $q$, so Lemma A.4 rejects them (check S9.NC2).

**Corollary A.2.** **[Theorem | GRH]** Let $P_1,\dots,P_r\in E(\mathbb{Q})$ have total bit size $s$, and suppose $\dim_{\mathbb F_2}\mathrm{Sel}_2(E/\mathbb{Q})-\log_2(1+t)=r$, the bound (A.1). Suppose also that one of the following independence certificates is given.

- **(R) Regulator.** A precision parameter $b$ such that a rigorous approximation of $\det(\langle P_i,P_j\rangle)_{i,j}$ to absolute error $2^{-b}$ is larger than $2^{-b}$.
- **(M) Reduction.** A prime $\ell$ and good primes $q_1,\dots,q_m$ satisfying the hypothesis of Lemma A.4.

Then "$\mathrm{rank}\,E(\mathbb{Q})=r$" can be verified, correctly under GRH, in quantum time $\mathrm{poly}(\log H,s,b)$ for (R) and $\mathrm{poly}(\log H,s,\sum_j\log q_j,\ell)$ for (M).

*Proof.* The upper bound $r$ comes from Theorem A. For (R): the height pairing is positive definite on $E(\mathbb{Q})\otimes\mathbb R$ and vanishes on torsion, so a nonzero determinant is equivalent to independence modulo torsion. The heights are computed to the required precision in time $\mathrm{poly}(s,\log H,b)$ once the bad primes are known [63, 64]; the factorisation of $\Delta$ comes from Shor. For (M): Lemma A.4. Reducing the $P_i$ and $\mathcal T$ (Step 2) modulo $q_j$ is polynomial. The group structure of $E(\mathbb F_{q_j})$ and discrete logarithms in it are polynomial with Shor [2] together with Schoof [35]; they are classical polynomial time when $q_j$ is bounded polynomially in the input size. The rank of the resulting matrix over $\mathbb F_\ell$ is computed by Gaussian elimination. ∎

**Costs that the corollary does not cover.** We state these as explicit inputs rather than claims.

- *Search.* The points are part of the input. Finding them is Step 6, exponential in their canonical heights in the worst case.
- *Precision.* For (R), $b$ must exceed $\log_2(1/\det)+O(1)$. We know no a priori lower bound on the determinant of arbitrary independent points in terms of $s$ and $\log H$, so $b$ is a parameter of the certificate, and the verification time is polynomial in it.
- *Existence of short (M) certificates.* We do not prove that, for independent points, primes $\ell$ and $q_j$ of polynomial size always exist. One expects this from the Chebotarev density theorem applied to the Kummer extension $\mathbb{Q}(E[\ell],\ell^{-1}\langle P_i\rangle)$, which is unramified outside $\ell N$, under GRH with effective bounds [61]. We have not checked the details, in particular how the torsion image interacts with $\ell\mid\#\mathcal T$, so we make no claim. Type (R) certificates always exist for independent points.
- *Saturation.* It is not needed: rank $r$ only requires $r$ independent points and a matching upper bound. For 5077a1 the three points $(-3,0)$, $(-1,3)$, $(11,35)$ have height-pairing determinant $3.7543=9\,\mathrm{Reg}_E$, so they span a subgroup of index $3$. They still certify rank $3$ with $\ell=2$ (check S9.5077a1). Saturation, which is needed to compute $\mathrm{Reg}_E$ itself, costs a $p$-descent or a reduction argument for each prime $p$ up to an index bound [54], and that bound depends on the heights. We do not analyse it.
- *Odd $p$.* With $\mathrm{Sel}_p$ in place of $\mathrm{Sel}_2$, the same statement holds conditionally on $\mathrm{L}_p$ and $\mathrm{G}_p$ (Theorem A′).

The hypothesis "$s$ polynomial" is essential (Step 6). For the Elkies curve of rank $28$, Klagsbrun–Sherman–Weigandt [26] proved $\mathrm{rank}=28$ *subject to GRH*. Their argument computes 2-ranks of class groups of cubic fields. A quantum computer running Theorem A would make the analogous computations polynomial for much larger curves, but **still under GRH**.

`verify.py` (S9) checks that the naive hypotheses, namely $r$ points plus a matching Selmer bound and nothing else, accept the bogus certificate $P_1=P_2=O$ for 571a1; that the hypotheses of Corollary A.2 reject it (determinant $0$, no reduction certificate with $q\le400$); and that they accept genuine certificates for 37a1, 389a1 and 5077a1. The determinant check there is a floating-point computation in PARI at two precisions, not a certified interval computation.

### 5.4 Theorem B: black-box access to a real number

**Oracle model.**

- A *full approximation oracle* for a real number $x$ is a function $a:\mathbb N\to\mathbb Q$ with $a(k)\in 2^{-(k+1)}\mathbb Z$ and $|a(k)-x|\le 2^{-k}$ for every $k$. Such oracles exist for every $x$ (round $x$ to the nearest element of $2^{-(k+1)}\mathbb Z$), and the answers are dyadic rationals.
- A classical oracle algorithm queries values $k$ and receives $a(k)$, written in binary.
- A quantum oracle algorithm may apply $O_a:|k,z\rangle\mapsto|k,z\oplus \mathrm{enc}(a(k))\rangle$, where $k$ ranges over a finite query register and $\mathrm{enc}(a(k))$ is the binary encoding of the dyadic number $a(k)$ (sign, and the integer $2^{k+1}a(k)$), padded to a fixed register width. For $|x|\le1$ a width of $k+O(1)$ bits suffices for precision $k$.
- The algorithm *uses precisions $k_1,\dots,k_m$* if these are the only values of $k$ for which $O_a$ acts nontrivially in its run, or, classically, the only queries it makes. A quantum algorithm with a query register of width $w$ uses at most the precisions $0,\dots,2^w-1$.

**Theorem B.** **[Theorem]** Let $\mathcal A$ be a classical or quantum oracle algorithm that uses only precisions in a finite set $\{k_1,\dots,k_m\}$, and let $K=\max_ik_i$. For every real $x$ with $0<|x|\le2^{-K}$ there are two full approximation oracles, $a_0$ valid for $0$ and $a_x$ valid for $x$, with $a_0(k_i)=a_x(k_i)$ for all $i$. Hence the output distribution of $\mathcal A$ is the same on $a_0$ as on $a_x$, and $\mathcal A$ cannot output the correct answer to "is the value $0$?" with probability greater than $1/2$ on both. Consequently no classical or quantum algorithm that accesses the value only through finitely many such queries decides exact vanishing. For a classical algorithm with adaptive, unbounded precision, the same holds: a halting run on $a_0$ makes finitely many queries, and the statement applies to that run.

*Proof.* Put $a_0(k)=0$ for all $k$, and $a_x(k)=0$ for $k\le K$, $a_x(k)=\mathrm{round}_{k}(x)$ for $k>K$, where $\mathrm{round}_k(x)$ is a nearest element of $2^{-(k+1)}\mathbb Z$ to $x$. Then $a_0$ is valid for $0$. For $k\le K$, $|a_x(k)-x|=|x|\le2^{-K}\le2^{-k}$; for $k>K$, $|a_x(k)-x|\le2^{-(k+2)}$. So $a_x$ is valid for $x$, and all its answers are dyadic. The two oracles agree for $k\le K$, which contains every precision used. In the quantum case the two oracle unitaries therefore act identically on every state the algorithm produces, so the final states coincide; in the classical case the transcripts coincide. If the output distributions are equal, the probabilities of answering correctly on $a_0$ and on $a_x$ sum to $1$. For the adaptive classical case, let $K$ be the largest precision queried by the halting run on $a_0$; the run on $a_x$ is identical. ∎

No single oracle can be valid for both $0$ and $x\ne0$: validity at every $k$ would force $|x|\le2^{1-k}$ for all $k$. The theorem therefore compares two full oracles that agree on the queried precisions (checks S7).

This is the standard reason why exact real-number equality is undecidable in computable analysis; Naccarato [30, §1.1] discusses the same finite-precision obstruction for $L$-values. We claim no originality. **Scope.** Theorem B concerns black-box access to the value only. It is **not** a lower bound for algorithms that receive the curve $E$ and use its arithmetic structure, and it says nothing about the complexity of deciding $L^{(k)}(E,1)=0$ from $E$. Its content for BSD is this: every known proof that $L^{(k)}(E,1)=0$ for a specific curve uses structure, not numerics alone. That structure is described next.

### 5.5 Proposition B′: parity of $\Lambda$, and certificates for analytic rank at most 3

Let $G(s)=N^{s/2}(2\pi)^{-s}\Gamma(s)$, so that $\Lambda(E,s)=G(s)L(E,s)$ and $\Lambda(E,s)=w\Lambda(E,2-s)$, where $w=\pm1$ is the root number (Step 1). $G$ is holomorphic and nonzero near $s=1$, with
$$\frac{G'}{G}(1)=\tfrac12\log N-\log 2\pi-\gamma .$$

**Proposition B′.** **[Theorem, from known results]**

1. *(Parity, for $\Lambda$.)* $\Lambda^{(k)}(E,1)=0$ for every $k$ with $(-1)^k=-w$. Hence $\mathrm{ord}_{s=1}L(E,s)=\mathrm{ord}_{s=1}\Lambda(E,s)\equiv(1-w)/2\pmod 2$.
2. *(Passing to $L$.)* If $L^{(j)}(E,1)=0$ for all $j<k$, then $L^{(k)}(E,1)=\Lambda^{(k)}(E,1)/G(1)$. So if moreover $(-1)^k=-w$, then $L^{(k)}(E,1)=0$. In particular $w=-1$ implies $L(E,1)=0$ (take $k=0$).
3. *(Without lower-order vanishing, item 2 fails.)* For $w=+1$,
   $$L'(E,1)=\big(\log 2\pi-\tfrac12\log N+\gamma\big)L(E,1),$$
   and for $w=-1$,
   $$L''(E,1)=2\big(\log 2\pi-\tfrac12\log N+\gamma\big)L'(E,1).$$
   For 11a1 ($w=+1$), $L(E,1)=0.2538418609\ldots$ and $L'(E,1)=0.3087085340\ldots\neq0$. For 37a1 ($w=-1$), $L'(E,1)=0.3059997738\ldots$ and $L''(E,1)=0.3730955945\ldots\neq0$. So "$(-1)^k\ne w\Rightarrow L^{(k)}(E,1)=0$" is false for $L$ (checks S8.NC1, S8.NC2).
4. *(Kolyvagin–Kato, contrapositive.)* If $E(\mathbb{Q})$ contains a point of infinite order, then $L(E,1)=0$ [22, 23, 51, 52, 53]. A point $P$ has infinite order if and only if $nP\ne O$ for $1\le n\le12$ (Mazur [62]), an exact finite check.
5. *(Gross–Zagier–Kolyvagin, contrapositive.)* If $w=-1$ and $E(\mathbb{Q})$ contains two points independent modulo torsion (certified as in §5.3), then $L'(E,1)=0$. Indeed $L(E,1)=0$ by item 2, and if $L'(E,1)\neq0$ then the rank is $1$ [20, 22, 52, 53].
6. *(The form used by Buhler–Gross–Zagier for 5077a.)* [21] obtain $L'(E,1)=0$ for the curve 5077a from the Gross–Zagier formula, which expresses the canonical height of a Heegner point as a nonzero multiple of $L'(E,1)L(E^D,1)$: they show that the Heegner point is torsion and that $L(E^D,1)\neq0$. We refer to [21] for how the torsion property is established. Item 5 gives an independent route that uses only exhibited points.

*Proof.* (1) Differentiate $\Lambda(E,s)=w\Lambda(E,2-s)$ $k$ times at $s=1$: $\Lambda^{(k)}(1)=(-1)^kw\Lambda^{(k)}(1)$. Since $G(1)\neq0$, $L$ and $\Lambda$ have the same order of vanishing. (2) Leibniz: $\Lambda^{(k)}(1)=\sum_{j\le k}\binom kj G^{(k-j)}(1)L^{(j)}(1)=G(1)L^{(k)}(1)$ when the lower $L^{(j)}(1)$ vanish. (3) For $w=+1$, $0=\Lambda'(1)=G(1)\big(L'(1)+\frac{G'}{G}(1)L(1)\big)$. For $w=-1$, $L(1)=0$ by (2), and $0=\Lambda''(1)=G(1)L''(1)+2G'(1)L'(1)$. The numerical values are from PARI at 60 digits. (4)–(6) are the cited theorems. ∎

**Certifying analytic rank $r\le3$.** In each row below, the lower-order derivatives are shown to vanish exactly, in the order listed. The first nonvanishing derivative is then shown to be nonzero by a rigorous numerical approximation with error smaller than its absolute value; Theorem B does not obstruct this.

| $r$ | $w$ | exact vanishing, in order | numerical part |
|---|---|---|---|
| 0 | $+1$ | none needed | $L(E,1)\ne0$ |
| 1 | $-1$ | $L(E,1)=0$ by item 2 | $L'(E,1)\ne0$ |
| 2 | $+1$ | $L(E,1)=0$ by item 4 (one point of infinite order); then $L'(E,1)=0$ by item 2 | $L''(E,1)\ne0$ |
| 3 | $-1$ | $L(E,1)=0$ by item 2; $L'(E,1)=0$ by item 5 (two independent points) or item 6; then $L''(E,1)=0$ by item 2 | $L'''(E,1)\ne0$ |
| 4 | $+1$ | $L(E,1)=0$ by item 4; $L'(E,1)=0$ by item 2; **$L''(E,1)=0$: no known certificate**; $L'''(E,1)=0$ would then follow by item 2 | — |

For $r\le1$ the algebraic rank equals $r$ by Gross–Zagier and Kolyvagin [20, 22]. For $r=2,3$ the algebraic rank is certified separately, by $r$ independent points and a matching Selmer bound (Corollary A.2); for 5077a1 this is $\dim\mathrm{Sel}_2=3$ and the three points above. So the frontier is the **even** derivative $L''(E,1)$ for curves of analytic rank $4$ with $w=+1$: item 5 needs $w=-1$, and the Gross–Zagier formula concerns $L'$ only. This matches the statement in [30] that no curve is currently proved to have analytic rank $>3$. A quantum computer changes nothing in this table: the missing ingredient is a theorem, not an algorithm. **[Theorem from known results]**

`verify.py` (S8) reproduces the identities of item 3 to $10^{-30}$ for 11a1, 571a1, 681b1 and 37a1, and checks $\Lambda'(E,1)=0$ or $\Lambda''(E,1)=0$ numerically. (S6) checks that $(0,0)$ on 389a1 has infinite order by the Mazur test, so that $L(E,1)=0$ and then $L'(E,1)=0$ follow by items 4 and 2.

### 5.6 Proposition C: analytic rank at most 1

A tempting statement is: "rank and $\#\text{Ш}$ are certifiable in quantum polynomial time whenever $r_{\rm an}\le 1$ and the Heegner point has polynomially bounded height." **This does not follow from known results.** We state what does follow.

**Proposition C.** **[Theorem, from known results, relative to the algorithms cited]** Let $E/\mathbb{Q}$ have conductor $N$ and height $H$, with $r_{\rm an}\le1$.

(i) The minimal model, $N$, the $c_\ell$, the torsion subgroup and $w$ are computable in quantum time $\mathrm{poly}(\log H)$, unconditionally. Classically they are polynomial-time *given* the factorisation of $\Delta$.

(ii) Under GRH, $\mathrm{Sel}_2(E/\mathbb{Q})$ is computable in quantum polynomial time (Theorem A); for fixed odd $p$, $\mathrm{Sel}_p$ is, under GRH, $\mathrm{L}_p$ and $\mathrm{G}_p$ (Theorem A′).

(iii) Certifying $r_{\rm an}=r\le 1$ requires certifying $L^{(r)}(E,1)\neq0$ (for $r=1$, $L(E,1)=0$ is exact by Proposition B′, item 2). With the methods cited, that means approximating $L^{(r)}(E,1)$ to an additive error $\delta<|L^{(r)}(E,1)|$. The best quantum bound we know is $\tilde O(N^{1/4}/\delta)$ oracle calls (Proposition D, under its assumptions), and the best classical bound is $\tilde O(N^{1/2})$. Both are exponential in $\log N$.

(iv) Computing the Heegner point $y_K$ through the modular parametrisation costs about $\sqrt N$ operations per digit, to $\asymp\hat h(y_K)$ digits [15, 17]. Even if $\hat h(y_K)=O(\log^c N)$, the cost is at least of order $\sqrt N$. We know of no quantum algorithm that reduces this.

(v) Explicit Kolyvagin-type bounds on $\#\text{Ш}$ [46, 47] need $p$-descents at a finite set of exceptional primes. These may include the prime divisors of the Heegner index, which are not bounded independently of $E$. The index is governed by $\#\text{Ш}$, which is conjecturally as large as $N^{1/2+o(1)}$ (compare the Goldfeld–Szpiro bounds [49]). Theorem A covers only $p=2$, and Theorem A′ only fixed $p$ under extra hypotheses.

*Proof.* (i) follows from Steps 1–2 and Shor's algorithm. (ii) is Theorems A and A′. (iii) follows from Theorem B, since a finite-precision certificate of nonvanishing needs $\delta<|L^{(r)}(E,1)|$, and from Proposition D together with Step 4. (iv) restates the complexity of the cited algorithm. (v) follows from the structure of [46, 47] and the remark on uniformity in §5.2. ∎

**Interpretation.** Under GRH, a quantum computer makes the **algebraic half** of the certification polynomial for $p=2$: the $2$-descent upper bound on the rank and on $\text{Ш}[2]$. For fixed odd $p$ it does so under the additional hypotheses $\mathrm{L}_p$ and $\mathrm{G}_p$. With known methods it leaves the **analytic half** ($L$-values) and the **point-construction half** (Heegner points, generators) exponential in $\log N$. In the rank-$\le1$ pipeline the bottleneck is therefore not the class-group computation, which is what quantum algorithms speed up. It is the $\sqrt N$-type analytic computations. **[Theorem relative to known algorithms; no lower bound claimed]**

### 5.7 Proposition D: mean estimation for $L(E,1)$ and $L'(E,1)$

We treat only the central value ($w=+1$) and the first derivative ($w=-1$). For higher derivatives the weight functions change and we have not carried out the corresponding analysis; we make no claim for them.

For $w=+1$ and $w=-1$ respectively [15],
$$L(E,1)=2\sum_{n\ge1}\frac{a_n}{n}\,e^{-2\pi n/\sqrt N},\qquad L'(E,1)=2\sum_{n\ge1}\frac{a_n}{n}\,E_1\!\Big(\frac{2\pi n}{\sqrt N}\Big),$$
where $E_1(t)=\int_t^\infty e^{-u}u^{-1}\,du$. Truncate at $M=\lceil c\sqrt N\log(N/\delta)\rceil$; a suitable absolute constant $c$ makes the tail smaller than $\delta/2$, because $|a_n|\le d(n)\sqrt n$ and $E_1(t)\le e^{-t}$ for $t\ge1$. Write $c_n$ for the $n$-th term, $Z=\sum_{n\le M}n^{-1/2}$, and $p_n=n^{-1/2}/Z$. Let $X=Zc_n\sqrt n$, where $n$ is drawn from $p_n$. Then $\mathbb E X=\sum_{n\le M}c_n$.

**Lemma D.1.** **[Theorem]** For the central value, $|c_n|\le 2d(n)n^{-1/2}$. For the first derivative, $|c_n|\le 2d(n)n^{-1/2}\lambda_N$ with $\lambda_N=\log(1+\sqrt N/(2\pi))$. Consequently
$$\mathrm{Var}(X)\ \le\ \mathbb E X^2\ \le\ 4\lambda^2Z\sum_{n\le M}\frac{d(n)^2}{\sqrt n}\ =\ O\big(\lambda^2M\log^3M\big),$$
with $\lambda=1$ for the central value and $\lambda=\lambda_N$ for the first derivative.

*Proof.* By Hasse's bound and multiplicativity, $|a_n|\le d(n)\sqrt n$. For the derivative we use $E_1(t)<e^{-t}\log(1+1/t)$ for $t>0$ [65, 5.1.20], so $E_1(2\pi n/\sqrt N)\le\log(1+\sqrt N/(2\pi n))\le\lambda_N$. Then
$$\mathbb E X^2=\sum_n p_n Z^2c_n^2 n = Z\sum_{n\le M} c_n^2 \sqrt n\le 4\lambda^2Z\sum_n d(n)^2 n^{-1/2}.$$
Finally, $\sum_{n\le M}d(n)^2\sim \pi^{-2}M\log^3 M$, and partial summation gives the bound. ∎

**Assumption D (implementation).** The following are assumed, not proved here.

1. *Coherent coefficient oracle.* $n\mapsto a_n$, for $n\le M$, is implemented reversibly by a circuit of size $\mathrm{poly}(\log N,\log(1/\eta))$ with error at most $\eta$ per call. This is expected from Shor factoring and Schoof's algorithm with coherent majority-vote error reduction ($O(\log 1/\eta)$ repetitions and uncomputation), but we have not written out the circuit.
2. *Sampler preparation.* The state $\sum_{n\le M}\sqrt{p_n}\,|n\rangle$ is prepared to error $\eta'$ with $\mathrm{poly}(\log M,\log(1/\eta'))$ gates, for instance by the method of Grover–Rudolph [66] for efficiently integrable distributions, since $\sum_{m\le n}m^{-1/2}$ has an explicit asymptotic expansion.
3. *Numerical precision.* $c_n\sqrt n$ is computed in fixed-point arithmetic with $O(\log(N/\delta))$ bits, including $e^{-t}$ or $E_1(t)$, with error at most $\delta/(8Z\sqrt M)$ per term.

**Proposition D.** **[Theorem, under Assumption D]** Let $0<\delta<1$. There is a quantum algorithm that outputs $\tilde L$ with $|\tilde L-L(E,1)|\le\delta$ (when $w=+1$), or $|\tilde L-L'(E,1)|\le\delta$ (when $w=-1$), with probability at least $2/3$, using
$$O\!\big(N^{1/4}\,\delta^{-1}\,\mathrm{polylog}(N/\delta)\big)$$
calls to the sampler and to the $a_n$ oracle. With Assumption D the gate count is the same up to a factor $\mathrm{poly}(\log N,\log(1/\delta))$.

The classical cost by sieving is $\tilde O(N^{1/2}\mathrm{polylog}(1/\delta))$. **The quantum algorithm is faster only when $\delta\gg N^{-1/4}$. For $0<\delta<1$ its cost is at least of order $N^{1/4}$, exponential in $\log N$, and it gives no relative-precision guarantee unless a lower bound for $|L(E,1)|$ or $|L'(E,1)|$ is known.**

*Proof.* Apply Montanaro's mean estimator [11] (§4.7) to $X$ with $\varepsilon=\delta/4$ and $\sigma=O(\lambda\sqrt{M}\log^{3/2}M)$ from Lemma D.1. With $M=\tilde O(\sqrt N)$ this gives $\tilde O(N^{1/4}/\delta)$ uses. The truncation error is at most $\delta/2$, and the arithmetic error of item 3 contributes at most $\delta/8$ to the mean. Choosing $\eta,\eta'$ at most $1/(100\times\text{number of calls})$ keeps the total oracle and preparation error, in trace distance, below a constant that repetition absorbs. ∎

`verify.py` checks Lemma D.1 numerically for 11a1, 571a1 and 681b1 (central value) and for 37a1 (first derivative, including the pointwise envelope). It also checks the truncated series against PARI, and confirms that a classical emulation of the sampler is unbiased. The measured $\sigma/\sqrt M$ for the central value is between $0.17$ and $0.70$.

---

## 6. Complexity table

Abbreviations: "poly" = polynomial in $\log H$; $L(\alpha)$ = subexponential $\exp(O((\log D)^\alpha(\log\log D)^{1-\alpha}))$ in the relevant discriminant; "—" = no quantum improvement known to us.

| # | Step | Best classical known | Best quantum known | Status | Refs |
|---|---|---|---|---|---|
| 1 | factor $\Delta$; minimal model, $N$, Kodaira types, $w$ | $L(1/2)$ rigorous, $L(1/3)$ heuristic; then poly | **poly** (Shor) | unconditional | [2, 34, 38] |
| 2 | torsion; Tamagawa $c_\ell$ | torsion poly; $c_\ell$ poly given (1) | poly | unconditional | [15, 16, 38] |
| 3 | $a_p$; $a_n$ for $n\le M$ | poly in $\log p$ (Schoof); $\tilde O(M)$ sieve | $a_n$ single: poly (Shor); Kedlaya [9] no gain for $g=1$ | unconditional | [9, 35] |
| 4 | $L(E,1)$ or $L'(E,1)$ to $\pm\delta$ | $\tilde O(\sqrt N\,\mathrm{polylog}\,\delta^{-1})$ | $\tilde O(N^{1/4}\delta^{-1})$ oracle calls (Prop. D) | D under Assumption D | [10, 11, 15, 36] |
| 4a | $L^{(r)}(E,1)$, $r\ge2$, to $\pm\delta$ | $\tilde O(\sqrt N\,\mathrm{polylog}\,\delta^{-1})$ | not analysed | — | [15, 36] |
| 4′ | certify $L^{(k)}(E,1)=0$ | not by black-box numerics (Thm B); structural for $r_{\rm an}\le3$ (Prop. B′) | same | theorem / open for $r_{\rm an}\ge4$ | [20–23, 30] |
| 5 | $\mathrm{Sel}_2$, all splitting types | $L(1/2)$ (GRH + heuristic) | **poly** (Thm A) | GRH | [8, 12, 33, 57, 67] |
| 5a | $A(S,p)$, fixed odd $p$ (algebra by Lemma A.5) | subexp. in disc. of degree-$(p^2-1)$ algebra | **poly** (Prop. A.3) | GRH | [8, 13] |
| 5b | $\mathrm{Sel}_p$, fixed odd $p$ | subexp. in disc. of degree-$(p^2-1)$ algebra | poly, conditionally (Thm A′) | GRH + $\mathrm{L}_p$ + $\mathrm{G}_p$ | [8, 13] |
| 5′ | $\mathrm{Sel}_p$, $p$ growing | super-polynomial in $p$ | $S$-units poly in $p$; full algorithm open | open | [8, 13] |
| 5″ | certify rank $=r$ given points | Selmer bound + regulator or reduction certificate | poly in $\log H$, point size, precision $b$ (Cor. A.2) | GRH; $b$ and points are inputs | [54, 63, 64] |
| 6 | find generators; saturation | exponential in $\hat h$ (search after [18, 19]); saturation per prime | at most a Grover square root; still exponential in $\hat h$ | heuristic sizes [39, 40] | [15, 18, 19, 54] |
| 7 | regulator | poly in $\log H$, size of the generators and precision | same | unconditional given (6) | [15, 63, 64] |
| 8 | Heegner point $y_K$ | $\approx\sqrt N\cdot\hat h(y_K)$ | — | known algorithm, heuristic size | [15, 17, 20] |
| 9 | Kolyvagin/Kato bound on Ш | needs (8) and $p$-descents at exceptional $p$ | (5) for $p=2$; (5b) conditionally | unconditional theorems; cost open | [22, 23, 46, 47, 50] |
| 10 | Cassels–Tate pairing; higher descents | class groups/units/norm equations in fields of degree 4, 8, … | expected poly for fixed degree via [8]; not proved here | open | [14, 24, 25] |

Read row by row, the table makes the boundary explicit:

- Quantum polynomial time reaches rows 1–3, 5 and 5a under GRH, row 5b under GRH, $\mathrm{L}_p$ and $\mathrm{G}_p$, and rows 5″ and 7 given the points.
- It does not reach rows 4, 6, 8 and 9 with any known method.
- Row 4′ is a barrier for every method that uses only black-box numerics.

---

## 7. A classical profiling illustration (PARI/GP)

This section is a **classical illustration** only. It measures where classical descent spends its time, and it checks our bookkeeping on standard curves. It makes no quantum claim and verifies none of the complexity theorems. The timings are single wall-clock runs on one machine and are indicative only.

**Environment.** Python 3.13, cypari2 2.2.9 with PARI/GP 2.19.1 [37], Linux x86_64, 2 CPUs. Full output is in `verify_output.txt`: 154 checks, all passing, in about 26 s.

**Benchmark curves.** We identify the curves by their minimal coefficients; Cremona labels [15] are for orientation only.

| curve | $[a_1,\dots,a_6]$ | $N$ | rank | $\text{Ш}_{\rm an}$ | $\dim\mathrm{Sel}_2$ | $\dim E(\mathbb{Q})[2]$ | Cl of cubic field |
|---|---|---|---|---|---|---|---|
| 11a1 | [0,−1,1,−10,−20] | 11 | 0 | 1 | 0 | 0 | 1 |
| 37a1 | [0,0,1,−1,0] | 37 | 1 | 1 | 1 | 0 | 1 |
| 389a1 | [0,1,1,−2,0] | 389 | 2 | 1 | 2 | 0 | 1 |
| 5077a1 | [0,0,1,−7,6] | 5077 | 3 | 1 | 3 | 0 | $\mathbb{Z}/2$ |
| 571a1 | [0,−1,1,−929,−10595] | 571 | 0 | 4 | 2 | 0 | $\mathbb{Z}/2$ |
| 681b1 | [1,1,0,−1154,−15345] | 681 | 0 | 9 | 2 | 2 | — ($A=\mathbb{Q}^3$) |

Here $\text{Ш}_{\rm an}$ is the value predicted by the BSD formula, computed numerically. It agrees with the stated integers to $10^{-8}$; for positive rank we saturate the points before taking the regulator.

- For **571a1**, $\dim\mathrm{Sel}_2=2>0=\mathrm{rank}$. PARI's `ellrank` nevertheless proves rank $0$ through its second-descent step (it reports $s=2$), which is an instance of Step 10.
- For **681b1**, $\mathrm{Sel}_2$ is exactly the image of $E(\mathbb{Q})[2]$, so $\text{Ш}[2]=0$. The analytic order $9$ is invisible to 2-descent, and seeing it needs a 3-descent, i.e. arithmetic in the degree-8 algebra $\mathbb{Q}(P)$, $P\in E[3]$.

**Independent 2-Selmer computation (`sel2.gp`).** We follow the proof of Theorem A literally, for all three splitting types.

1. Factor $F=X^3+b_2X^2+8b_4X+16b_6$ and represent $A=\prod_iK_i$ as a list of components (`bnfinit` of each factor, including degree-$1$ factors); elements of $A$ are tuples.
2. Generators (step 4): the componentwise torsion elements $\varepsilon_i$, the fundamental units and the $S'_i$-units of each $K_i$ (`bnfsunit`), each embedded in its own slot. $S'_i$ is $S$ enlarged by the primes dividing the class-group generators of $K_i$.
3. Impose evenness at $S'\smallsetminus S$ (step 5), the norm condition $\prod_i\mathrm N_{K_i/\mathbb{Q}}(\xi_i)\in\mathbb{Q}^{*2}$ (step 6), and the local conditions at $\ell\mid2\,\mathrm{disc}(F)$ and at $\infty$ (step 7). Local square classes are computed exactly, component by component and prime by prime. The local images come from random local points, and their dimension is checked against $\log_2(1+t_\ell)+[\ell=2]$.

*Results.*

- **Irreducible cubics.** Agreement with PARI's `ell2cover` on the five benchmark curves with irreducible cubic and on 40 random curves $y^2=x^3+Ax+B$, $|A|\le60$, $|B|\le200$ (none skipped).
- **Reducible cubics** (check group S3R). Agreement with `ell2cover` on 9 named completely split curves, among them $y^2=x^3-x$, the congruent-number curves $y^2=x^3-n^2x$ for $n=5,6,7$ (rank $1$), 15a1, 21a1, 681b1 and two curves of rank $2$; on 8 named partially split curves, among them 17a1, 14a1, $y^2=x^3+x$, $y^2=x^3-2x$ and curves of rank $1$ and $2$; and on 35 random reducible cubics (20 partially, 15 completely split). On every one of them the bound (A.1) is at least the lower bound on the rank returned by `ellrank`, and in all these cases equal to it. For $y^2=x^3-x$ we recover the four classes of §5.1, both from `sel2.gp` and from an exact enumeration of the $64$ candidate triples that does not use `sel2.gp`. (The labels 15a1 and 21a1 have full rational $2$-torsion; 17a1 and 14a1 have one rational $2$-torsion point.)
- The class groups and unit groups of the five benchmark cubic fields pass `bnfcertify`. This does not certify the local images, the random-curve comparisons or PARI's reference values. All tested curves, with both Selmer dimensions, are listed in `tested_curves.txt`.
- *Negative controls* (details in the supplement README): dropping $\mathrm{Cl}(K)[2]$ breaks the bound for 5077a1 ($2<3$); omitting the local condition at $2$ gives a wrong group for 11a1; the count $\dim E(\mathbb{Q})[2]=t$ gives the impossible bound $-1$ on $y^2=x^3-x$; and the diagonal $-1$ in place of the componentwise torsion basis loses Selmer classes on every completely split curve tested, pushing the bound below the known rank, e.g. for $y^2=x^3-25x$.

**Analytic and rank certificates (S8, S9).** These are described in §5.3 and §5.5.

**The torsion-point algebra for odd $p$ (S4).** The code uses exactly the construction of Lemma A.5: the least $c\ge0$ with $R_c$ squarefree, then the factorisation of $R_c$. Results:

- For $y^2=x^3+1$ and $p=3$, the resultant without the term $cx$ is $27(y-1)(y+1)(y^2+3)^3$, as stated in §5.2, and is not squarefree; $c=0$ is the only failing value in $\{0,\dots,28\}$, and $c=1$ gives a squarefree $R_1$ of degree $8$ with components of degrees $1,1,6$ (the rational points $(0,\pm1)$ and one orbit of size $6$).
- For 37a1, 389a1 and 5077a1 and $p=3,5,7$, $A_p$ is a field of degree $p^2-1$.
- For 11a1 and $p=5$ (a rational $5$-torsion point) the components have degrees $1^4,4^5$; for the CM curve 27a1 and $p=7$ the orbits have sizes $12+36$, and for $p=5$ the degree is $24$. So "a field of degree $p^2-1$" is a property of the Galois image, not automatic.
- In all 16 cases tested the components agree with the two-step construction of §5.2, and the height inequality of Lemma A.6 holds on the family used there.
- $[\mathbb{Q}(E[2]):\mathbb{Q}]=6$, and $[\mathbb{Q}(E[3]):\mathbb{Q}]=48=\#\mathrm{GL}_2(\mathbb F_3)$ for 37a1 and 5077a1.

**Timing profile (2-descent).** The family is $y^2=x^3+Ax+B$ with $|A|\approx10^k$ and $|B|\approx 10^{3k/2}$, and $F=x^3+Ax+B$ irreducible. The column "bnf(Cl+U)" is `bnfinit(F,1)`, the class group plus fundamental units of the cubic field; "bnf(Cl)" is `bnfinit(F)`. The run in `verify_output.txt` gave:

| $k$ | `ellrank` [s] | bnf(Cl+U) [s] | bnf(Cl) [s] | ratio Cl+U / ellrank |
|---|---|---|---|---|
| 2 | 0.009–0.011 | 0.004–0.008 | 0.003–0.004 | 0.47–0.77 |
| 4 | 0.022–0.025 | 0.016–0.017 | 0.011–0.012 | 0.64–0.75 |
| 6 | 0.068–0.081 | 0.027–0.057 | 0.027–0.042 | 0.40–0.70 |
| 8 | 1.07–1.09 | 0.87–0.89 | 0.26–0.27 | 0.80–0.84 |
| 10 | 2.18–2.47 | 1.88–1.97 | 0.60–0.72 | 0.80–0.86 |

For $k\ge 8$ the ratio is 0.80–0.86 in this run; other runs on the same machine gave values between about 0.64 and 1.13.

The class-group-and-unit computation of the cubic field therefore costs a large fraction of the whole 2-descent at these sizes, of the same order as `ellrank` itself. That computation is exactly what the quantum algorithms of [7, 8] replace. A ratio above 1 is possible because `bnfinit(F,1)` computes fundamental units in explicit form, which `ellrank` need not do. The "bnf(Cl)" column, without explicit fundamental units, is about 24–52% of the `ellrank` time in this run. We report both columns because `ellrank` does not necessarily need units in explicit form. The comparison is therefore **indicative only**, not an attribution of `ellrank`'s internal time, and the ratios vary between runs and machines.

For 3-descent, the class group of the degree-8 field $\mathbb{Q}(P)$, $P\in E[3]$, already costs about 1–3 s at $k=2,3$ in this run (up to 7 s in others), against milliseconds for the cubic. At $k=4$, `bnfinit` with units ran out of a 2 GB stack in a trial run. This is the degree effect that makes $p\ge 3$ descents classically hard and that Biasse–Song's polynomial dependence on the degree would remove, for $A(S,p)$ (Proposition A.3).

---

## 8. Outlook **[Speculative]**

**Resources.** No resource estimate that we know of makes the $S$-unit algorithm practical.

- Ng [43] bounds the *qubits* for Biasse–Song class groups by $O(n^5+n^4\log|\Delta|+n^4|S|\max\log\mathcal N\mathfrak p)+O(n\log\tau^{-1})$ for $S$-units, following Barbulescu–Poulalion [44] for unit groups. Here $\tau$ is the target error bound of the estimate.
- Under GRH the class group needs $O(n^5+n^4(\log|\Delta|)^4/\log\log|\Delta|)$ qubits. These are asymptotic bounds with unspecified constants.
- The gate count per oracle call in [8] grows like $n^{35.5}$.
- For a cubic field ($n=3$, 2-descent) the degree factors are harmless, and the cost is driven by $\log|\Delta|$. For 3-descent ($n=8$) and 5-descent ($n=24$) the degree factors become severe.
- We do not convert any of this into a number of logical qubits, because the constants are not available to us.

**Large-scale statistics.** Heuristics for Selmer and Sha statistics are well developed: Delaunay's for Ш [28], and Poonen–Rains' model of Selmer groups as intersections of random maximal isotropic subspaces [29]. They are tested classically mostly through 2-Selmer groups of curves of moderate height, and through 3-Selmer groups only for small curves, because of the degree-8 obstruction. A fault-tolerant quantum computer running Theorem A would make $\mathrm{Sel}_2$ computable for curves of very large height, under GRH. For fixed $p\in\{3,5,7\}$, it would make $\mathrm{Sel}_p$ computable only if, in addition to GRH, Hypotheses $\mathrm{L}_p$ and $\mathrm{G}_p$ hold (Theorem A′); without them it gives the groups $A(S,p)$ (Proposition A.3). That would allow tests of $2$-Selmer distributions, and conditionally of $p$-Selmer distributions, in ranges where classical computation is impossible.

A quantum computer would **not**:

- make $L$-values cheap (Proposition D);
- certify analytic ranks $\ge4$ (Proposition B′; Theorem B shows only that black-box numerics cannot, and is no lower bound for algorithms that use the curve);
- produce exponentially large generators in coordinates (Step 6).

**High-rank curves.**

- The Elkies curve of rank at least 28 has rank exactly 28 under GRH [26]. The proof is classical; GRH enters through class groups of cubic fields.
- Theorem A would remove the subexponential cost but **not** the GRH dependence.
- In 2024 Elkies and Klagsbrun announced a curve of rank at least 29 [27]. We could not confirm the status of an upper bound for its rank, and we make no claim about it.

**Open questions.**

1. Prove Hypotheses $\mathrm{L}_p$ and $\mathrm{G}_p$ for fixed odd $p$, starting with $p=3$, by making the global maps of [13] explicit with degree and height bounds and a $p$-th-power test on compact representations.
2. Make the algorithm uniform in $p$, which would affect Step 9.
3. Prove that short reduction certificates (type (M) in Corollary A.2) exist under GRH.
4. Give a polynomial-time quantum algorithm for higher descents and for the Cassels–Tate pairing for fixed degree.
5. Find a quantum algorithm for $L(E,1)$ to fixed precision that is sub-$N^{1/4}$, or a lower bound in a natural model that gives the algorithm the curve, not only black-box access to the value.
6. Find a polynomial-size representation of generators.

---

## 9. Conclusion

Under GRH, a quantum computer would make the $2$-descent bound on the rank polynomial time for every elliptic curve over $\mathbb{Q}$, whatever the splitting of its $2$-division cubic (Theorem A); for fixed odd $p$ it would give the groups $A_p(S,p)$ (Proposition A.3), and $\mathrm{Sel}_p$ under the further hypotheses $\mathrm{L}_p$ and $\mathrm{G}_p$ (Theorem A′). With known methods, the analytic and point-construction steps remain exponential in $\log N$ (§6). The label of each statement is given where it is stated.

**Nothing in this paper proves the Birch and Swinnerton-Dyer conjecture.**

---

## References

[1] B. J. Birch, H. P. F. Swinnerton-Dyer, *Notes on elliptic curves II*, J. reine angew. Math. 218 (1965) 79–108.

[2] P. W. Shor, *Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer*, SIAM J. Comput. 26 (1997) 1484–1509.

[3] S. Hallgren, *Polynomial-time quantum algorithms for Pell's equation and the principal ideal problem*, J. ACM 54 (2007), Art. 4 (STOC 2002).

[4] S. Hallgren, *Fast quantum algorithms for computing the unit group and class group of a number field*, Proc. 37th ACM STOC (2005) 468–474.

[5] A. Schmidt, U. Vollmer, *Polynomial time quantum algorithm for the computation of the unit group of a number field*, Proc. 37th ACM STOC (2005) 475–480.

[6] K. Eisenträger, S. Hallgren, A. Kitaev, F. Song, *A quantum algorithm for computing the unit group of an arbitrary degree number field*, Proc. 46th ACM STOC (2014) 293–302.

[7] J.-F. Biasse, F. Song, *Efficient quantum algorithms for computing class groups and solving the principal ideal problem in arbitrary degree number fields*, Proc. 27th ACM-SIAM SODA (2016) 893–902.

[8] J.-F. Biasse, F. Song, *An efficient quantum algorithm for computing S-units and its applications*, arXiv:2510.02280 (2025).

[9] K. S. Kedlaya, *Quantum computation of zeta functions of curves*, Comput. Complexity 15 (2006) 1–19; arXiv:math/0411623.

[10] G. Brassard, P. Høyer, M. Mosca, A. Tapp, *Quantum amplitude amplification and estimation*, Contemp. Math. 305 (2002) 53–74.

[11] A. Montanaro, *Quantum speedup of Monte Carlo methods*, Proc. R. Soc. A 471 (2015) 20150301.

[12] S. Siksek, N. P. Smart, *On the complexity of computing the 2-Selmer group of an elliptic curve*, Glasgow Math. J. 39 (1997) 251–257.

[13] E. F. Schaefer, M. Stoll, *How to do a p-descent on an elliptic curve*, Trans. Amer. Math. Soc. 356 (2004) 1209–1231.

[14] J. E. Cremona, T. A. Fisher, C. O'Neil, D. Simon, M. Stoll, *Explicit n-descent on elliptic curves I. Algebra*, J. reine angew. Math. 615 (2008) 121–155; *II. Geometry*, 632 (2009) 63–84; *III. Algorithms*, Math. Comp. 84 (2015) 895–922.

[15] J. E. Cremona, *Algorithms for Modular Elliptic Curves*, 2nd ed., Cambridge University Press, 1997.

[16] H. Cohen, *A Course in Computational Algebraic Number Theory*, Graduate Texts in Math. 138, Springer, 1993.

[17] H. Cohen, *Advanced Topics in Computational Number Theory*, Graduate Texts in Math. 193, Springer, 2000.

[18] J. H. Silverman, *The difference between the Weil height and the canonical height on elliptic curves*, Math. Comp. 55 (1990) 723–743.

[19] J. E. Cremona, M. Prickett, S. Siksek, *Height difference bounds for elliptic curves over number fields*, J. Number Theory 116 (2006) 42–68.

[20] B. H. Gross, D. B. Zagier, *Heegner points and derivatives of L-series*, Invent. Math. 84 (1986) 225–320.

[21] J. P. Buhler, B. H. Gross, D. B. Zagier, *On the conjecture of Birch and Swinnerton-Dyer for an elliptic curve of rank 3*, Math. Comp. 44 (1985) 473–481.

[22] V. A. Kolyvagin, *Euler systems*, in The Grothendieck Festschrift II, Progr. Math. 87, Birkhäuser, 1990, 435–483.

[23] K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004) 117–290.

[24] J. W. S. Cassels, *Second descents for elliptic curves*, J. reine angew. Math. 494 (1998) 101–127.

[25] T. A. Fisher, R. Newton, *Computing the Cassels–Tate pairing on the 3-Selmer group of an elliptic curve*, Int. J. Number Theory 10 (2014) 1881–1907.

[26] Z. Klagsbrun, T. Sherman, J. Weigandt, *The Elkies curve has rank 28 subject only to GRH*, Math. Comp. 88 (2019) 837–846; arXiv:1606.07178.

[27] N. D. Elkies, Z. Klagsbrun, announcement (August 2024) of an elliptic curve over Q of rank at least 29, as reported by Quanta Magazine, 11 November 2024.

[28] C. Delaunay, *Heuristics on Tate–Shafarevitch groups of elliptic curves defined over Q*, Experiment. Math. 10 (2001) 191–196.

[29] B. Poonen, E. Rains, *Random maximal isotropic subspaces and Selmer groups*, J. Amer. Math. Soc. 25 (2012) 245–269.

[30] F. Naccarato, *On elliptic curves with prescribed analytic rank at least 2*, arXiv:2611.21447 (2026).

[31] J. A. Buchmann, H. W. Lenstra Jr., *Approximating rings of integers in number fields*, J. Théor. Nombres Bordeaux 6 (1994) 221–260.

[32] E. Bach, *Explicit bounds for primality testing and related problems*, Math. Comp. 55 (1990) 355–380.

[33] J. Buchmann, *A subexponential algorithm for the determination of class groups and regulators of algebraic number fields*, in Séminaire de Théorie des Nombres, Paris 1988–1989, Progr. Math. 91, Birkhäuser, 1990, 27–41.

[34] H. W. Lenstra Jr., C. Pomerance, *A rigorous time bound for factoring integers*, J. Amer. Math. Soc. 5 (1992) 483–516.

[35] R. Schoof, *Elliptic curves over finite fields and the computation of square roots mod p*, Math. Comp. 44 (1985) 483–494.

[36] T. Dokchitser, *Computing special values of motivic L-functions*, Experiment. Math. 13 (2004) 137–149.

[37] The PARI Group, *PARI/GP* 2.19.1 (as reported by cypari2 2.2.9), Université de Bordeaux.

[38] J. Tate, *Algorithm for determining the type of a singular fiber in an elliptic pencil*, in Modular Functions of One Variable IV, Lecture Notes in Math. 476, Springer, 1975, 33–52.

[39] S. Lang, *Conjectured Diophantine estimates on elliptic curves*, in Arithmetic and Geometry I, Progr. Math. 35, Birkhäuser, 1983, 155–171.

[40] M. Hindry, J. H. Silverman, *The canonical height and integral points on elliptic curves*, Invent. Math. 93 (1988) 419–450.

[41] A. M. Childs, W. van Dam, *Quantum algorithms for algebraic problems*, Rev. Mod. Phys. 82 (2010) 1–52; arXiv:0812.0380.

[42] W. van Dam, Y. Sasaki, *Quantum algorithms for problems in number theory, algebraic geometry, and group theory*, arXiv:1206.6126 (2012).

[43] I.-I. Ng, *Upper bounding the quantum space complexity for computing class group and principal ideal problem*, arXiv:2405.12508 (2024).

[44] R. Barbulescu, A. Poulalion, *The special case of cyclotomic fields in quantum algorithms for unit groups*, AFRICACRYPT 2023 (as cited in [43]).

[45] S. Tyagi, *Evaluation of exponential sums and Riemann zeta function on quantum computer*, arXiv:2002.11094 (2020).

[46] G. Grigorov, A. Jorza, S. Patrikis, W. A. Stein, C. Tarniţă, *Computational verification of the Birch and Swinnerton-Dyer conjecture for individual elliptic curves*, Math. Comp. 78 (2009) 2397–2425.

[47] R. L. Miller, *Proving the Birch and Swinnerton-Dyer conjecture for specific elliptic curves of analytic rank zero and one*, LMS J. Comput. Math. 14 (2011) 327–350; arXiv:1010.2431.

[48] J. W. Bober, *Conditionally bounding analytic ranks of elliptic curves*, in ANTS X, Open Book Series 1, MSP, 2013, 135–144.

[49] D. Goldfeld, L. Szpiro, *Bounds for the order of the Tate–Shafarevich group*, Compositio Math. 97 (1995) 71–87.

[50] C. Skinner, E. Urban, *The Iwasawa main conjectures for GL2*, Invent. Math. 195 (2014) 1–277.

[51] C. Breuil, B. Conrad, F. Diamond, R. Taylor, *On the modularity of elliptic curves over Q: wild 3-adic exercises*, J. Amer. Math. Soc. 14 (2001) 843–939.

[52] D. Bump, S. Friedberg, J. Hoffstein, *Nonvanishing theorems for L-functions of modular forms and their derivatives*, Invent. Math. 102 (1990) 543–618.

[53] M. R. Murty, V. K. Murty, *Mean values of derivatives of modular L-series*, Ann. of Math. 133 (1991) 447–475.

[54] S. Siksek, *Infinite descent on elliptic curves*, Rocky Mountain J. Math. 25 (1995) 1501–1538.

[55] A. K. Lenstra, H. W. Lenstra Jr., L. Lovász, *Factoring polynomials with rational coefficients*, Math. Ann. 261 (1982) 515–534.

[56] T. Dokchitser, V. Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Ann. of Math. 172 (2010) 567–596.

[57] E. F. Schaefer, *Class groups and Selmer groups*, J. Number Theory 56 (1996) 79–114.

[58] J. Proos, C. Zalka, *Shor's discrete logarithm quantum algorithm for elliptic curves*, Quantum Inf. Comput. 3 (2003) 317–344.

[59] J.-F. Mestre, *Formules explicites et minorations de conducteurs de variétés algébriques*, Compositio Math. 58 (1986) 209–232.

[60] V. A. Kolyvagin, *Finiteness of E(Q) and Ш(E,Q) for a subclass of Weil curves*, Math. USSR-Izv. 32 (1989) 523–541.

[61] J.-P. Serre, *Quelques applications du théorème de densité de Chebotarev*, Publ. Math. IHÉS 54 (1981) 123–201.

[62] B. Mazur, *Modular curves and the Eisenstein ideal*, Publ. Math. IHÉS 47 (1977) 33–186.

[63] J. H. Silverman, *Computing heights on elliptic curves*, Math. Comp. 51 (1988) 339–358.

[64] J. S. Müller, M. Stoll, *Computing canonical heights on elliptic curves in quasi-linear time*, LMS J. Comput. Math. 19 (2016), suppl. A, 391–405.

[65] M. Abramowitz, I. A. Stegun (eds.), *Handbook of Mathematical Functions*, National Bureau of Standards, 1964, formula 5.1.20.

[66] L. Grover, T. Rudolph, *Creating superpositions that correspond to efficiently integrable probability distributions*, arXiv:quant-ph/0208112 (2002).

[67] J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Graduate Texts in Math. 106, Springer, 2009.
