# A carry-free model of the $9/8$ ceiling map behind aligned $\{12,21\}$ itineraries of $3x+1$: orbits in two residue classes

## 1. Results

**The $3x+1$ question.** For an odd integer $y$ let $\operatorname{Syr}(y)=(3y+1)/2^{v_2(3y+1)}$ be the Syracuse map, where $2^{v_2(k)}$ is the largest power of 2 dividing a nonzero integer $k$; we call $v_2(3y+1)$ the exponent of the step from $y$. Following collatz_368 v2 [18, Section 5], $y$ has an *aligned $\{12,21\}$-itinerary* if for every $i\ge 0$ the two Syracuse steps from $\operatorname{Syr}^{2i}(y)$ have the exponents $(1,2)$ or $(2,1)$. The first two steps then send $y$ to $(9y+5)/8$ or to $(9y+7)/8$ respectively, and so on, so the orbit of a positive $y$ with an aligned itinerary diverges [18, Section 5]. No such positive $y$ is known, and the Collatz conjecture implies that there is none. By [18, Proposition 5], $y$ has an aligned itinerary if and only if $\psi^i(x)\in 8\mathbb Z\cup(8\mathbb Z-1)$ for all $i\ge 0$, where $\psi(x)=\lceil 9x/8\rceil$ and $x=(y+5)/2$; then $\operatorname{Syr}^{2i}(y)=2\psi^i(x)-5$. The two fixed points of $\psi$ in these classes, $x=0$ and $x=-1$, give the cycle $-5\to-7\to-5$. Whether any other integer $x$ stays in the two classes forever is the integer form of Question A of [18, Theorem 1]. By the reflection $x\mapsto-1-x$ it suffices to consider positive $x$ [18, Lemma 2.2], and [18, Section 4.1] reports that no $x$ from $1$ through $2^{110}$ stays in them. An odd $y$ has $v_2(3y+1)\ge 3$ exactly when $y\equiv 5\pmod 8$. So the trajectory of a positive $y$ with an aligned itinerary, whose exponents are all $1$ or $2$ and which never reaches $1$, contains no integer congruent to $5$ modulo $8$. A negative answer for positive $x$ would therefore follow from Conjecture 4.12 of Yolcu, Aaronson and Heule [19], open to our knowledge: every Collatz trajectory that starts from a positive integer and does not contain $1$ contains some $n\equiv 5\pmod 8$.

For positive $x$ this is the case $q=8$ of an example of Dubickas and Mossinghoff. In their map [1, (1.1)], described in the next paragraph, take $p/q=9/8$ and $S=\{0,7\}$: one applies $\psi$ while the state is $0$ or $7$ modulo $8$ and stops otherwise. This is their example $p=q+1$, $S=\{0,q-1\}$ [1, p. 1838] at $q=8$. Thus no positive odd integer has an aligned $\{12,21\}$-itinerary if and only if that map stops from every positive integer: a positive odd $y$ gives $x\ge 3$, and a positive $x$ from which the map never stops is at least $7$, so that $2x-5$ is positive and odd. On the two classes $9x=8\psi(x)-\varepsilon$, with $\varepsilon=0$ on $8\mathbb Z$ and $\varepsilon=1$ on $8\mathbb Z-1$. We study this division in a carry-free model, defined below, in which integers are replaced by polynomials over a finite field and the signed remainder $-\varepsilon$ by a polynomial remainder. In the model, whether a nonzero start can stay in a prescribed pair of residue classes is decidable (Theorems 2 and 3), and Corollary A excludes it for every pair when the numerator is not a polynomial in the denominator, in particular when the degree of the denominator does not divide that of the numerator. This covers our expanding model of $9/8$, with degrees $4$ and $3$. In a model of $4/3$ a nonzero start does stay in two classes (Proposition 6), so the answer depends on the base. Our theorems concern the model: it does not contain the Syracuse dynamics, it keeps the shape $3^2/2^3$ of $9/8$ but not the relation $9=8+1$ (§10), and we derive no statement about integer orbits. In this model, which removes carries but also changes the arithmetic of the base (Scope, §10), the two-class question is decidable, the answer for our model of $9/8$ agrees with the one conjectured for the integers, and the answer changes with the base.

Dubickas and Mossinghoff [1, p. 1838] ask: “Is it true that for any positive integer $q\ge 2$ and any $j\in\{0,1,\ldots,q-1\}$ the sequence of iterates of the map $x\to\lceil\alpha x\rceil$ contains infinitely many terms in the arithmetic progression $qk+j$, $k=0,1,2,\ldots$?” Here $\alpha>1$ is any real number that is not an integer. We consider their question for $\alpha=p/q$ with coprime integers $p>q\ge 2$, the modulus being the denominator $q$. In [1, (1.1)] one iterates $x\mapsto\lceil px/q\rceil$ while $x\bmod q$ belongs to a nonempty proper set $S$ of residues and stops otherwise: must this terminate from every positive integer? Their Proposition 3.2 settles $|S|=1$. They write: “It would be of interest to settle this general problem for at least some sets $S$ with two elements”. The case $p/q=4/3$, $S=\{0,2\}$ is the “$4/3$ problem” [1, pp. 1837–1838].

There is a stronger conjecture. For every such ceiling orbit from a positive integer, let $w_n=q x_{n+1}-p x_n$ and let $P(w,k)$ count its distinct blocks of length $k$. Dubickas [2, Theorem 3] proves

$$
 \liminf_{k\to\infty} P(w,k)/k\ \ge\ \log q/\log(p/q)
$$

and conjectures $P(w,k)=q^k$ for every such sequence [2, p. 246]. Level $k=1$, applied to tails, is the question of [1], since $w_n\equiv-p x_n\pmod q$. We study a model in which a division step still has exactly one digit per residue class, but addition cannot propagate a carry from one coefficient to the next. Here **every** tape has $P(k)=O(k)$: the analogue of the full-complexity conjecture fails for every base and every start. For the exceptional bases in Tables 1–3 even level $k=1$ fails for some nonzero start. We ask how to detect the exceptions without a bound on the starting degree.

Our model is the expansion graph of Loquias, Mkaouar, Scheicher and Thuswaldner [3, Definition 4.1, (4.2) and §8], following the unique edge with label of degree less than that of the denominator. Let $s$ be a prime power, $K=\mathbb F_s$ the field of $s$ elements, and $p,q\in K[t]$ coprime with $b=\deg p>a=\deg q\ge 1$. The canonical digits form the vector space $\mathcal A=K[t]_{<a}$ of polynomials of degree less than $a$, including zero. From $f_0=f\in K[t]$ form the orbit and its digit tape by

$$
p f_n=q f_{n+1}+c_n,\qquad c_n\in\mathcal A,\qquad n\ge 0. \tag{1}
$$

Our tape is their minimal string $w(f)$ up to sign: for their base $P/Q$, our $p/q$, their edge from a node $v$ to a node $v'$ carries the label $Qv'-Pv$; along our orbit $v=f_n$ and $v'=f_{n+1}$, so the label there is $-c_n$ here. For $D\subseteq\mathcal A$ call a start legal if $c_n\in D$ for all $n$. A base $p/q$ is exceptional if some nonzero start is legal for some proper $D$. This definition uses the whole infinite tape. It is equivalent to failure of the infinite-visits property for nonzero starts, by shifting the start past finitely many visits. Indeed, every nonzero orbit grows in degree by $b-a$ at every step, and state residues and digits correspond bijectively.

Automaticity as such is known in substance. Once one has algebraicity of the coordinate series (§5), Christol's theorem (Christol, Kamae, Mendès France and Rauzy [4, Théorème 1]) gives automaticity: take the product of the coordinate automata and group input digits in the prime characteristic into blocks for base $s$. For $q=t$ the formula $[x^n]N(x)p(x)^n$ of §3 is column 0 of the linear cellular automaton with rule $p(x)/x$ started from the finite row $N$, covered by Rowland and Yassawi [5, Theorem 3.1]. The section transitions already occur in the automaton $M(f)$ of Allouche, Deshouillers, Kamae and Koyanagi (ADKK) [6, Theorem 7]; see §3. Linear factor complexity for automatic words is classical (see the references in [7, §1.1]). We include the proof, also for bounded first differences, for the explicit constants.

What we add here is an explicit automaton on numerators $N$ with its state bound for $q=t$, an explicit construction with bound (2) for every denominator, inseparable ones included, constants for the factor estimates and the survival horizon of Theorem 4.

**Theorem 1 (automatic tapes with explicit bounds).** Every polynomial start has an $s$-automatic digit tape: a finite automaton with output computes $c_n$ from the base-$s$ digits of $n$, least significant digit first. Its factor complexity $P(k)$ satisfies $P(k)=O(k)$ and $P(k+1)-P(k)=O(1)$, and its entropy is zero. For $f\ne 0$ of degree $h$, a state bound for $q=t$ is $s^{1+\max\{b-1,\deg((p-tp')f)\}}$. For general $q$, including $t^m$ for any $m\ge 1$ in the stated range, a bound is

$$
 S(h)=s^{a(M+1)(M+2)^{b+1}},\qquad M=2(b+1)+h. \tag{2}
$$

The zero start needs just one state. The bounds on factors are made explicit in §6.

**Theorem 2 (existence).** For $q=t$, $p(0)\ne 0$, $\deg p\ge 2$ and any $D\subseteq K$, it is decidable whether there is a nonzero legal polynomial start. This also holds for every affine-linear denominator, and more generally for every $p\in K[q]$ and arbitrary $D\subseteq\mathcal A$ under the standing degree and coprimality assumptions.

**Theorem 3 (line rigidity).** Suppose $f\ne 0$ and all its digits belong to $\omega+dK$, where $\omega,d\in\mathcal A$ and $d\ne 0$. Then $p=P_0(q)$ for some $P_0\in K[u]$, where $u$ is an indeterminate, $\omega\in dK$ and $f=d g(q)$ for some $g\in K[u]$. Conversely, under these conditions the digits are $d$ times the scalar digits of $g$ for $P_0(u)/u$. In particular existence is decidable for any two prescribed canonical digits, with no invertibility assumption on their difference modulo $q$.

**Theorem 4 (survival horizon).** Put $e=b-a$ and $\Gamma=s^{2eS(e-1)}$. For every nonzero $f$ of degree $h$ and every $D\subseteq\mathcal A$, legality through the first $s^{\Gamma+1}(h+1)$ digits implies legality forever.

**Corollary A (two residue classes).** Let $p,q\in K[t]$ be coprime with $b=\deg p>a=\deg q\ge 1$, and suppose that $p$ is not a polynomial in $q$ with coefficients in $K$; this holds in particular when $a$ does not divide $b$. Then no nonzero start has all its states in the union of two residue classes modulo $q$. Equivalently, the tape of every nonzero start has at least three distinct digits. In particular this holds over every finite field for $p=P^2$ and $q=Q^3$ with $P$ irreducible of degree 2 and $Q$ of degree 1, our expanding model of $9/8=3^2/2^3$.

*Proof, given Theorem 3.* By (1), $c_n\equiv pf_n\pmod q$, and $p$ is invertible modulo $q$, so the residue class of a state determines its digit and conversely. Two classes correspond to two distinct digits $c,c'\in\mathcal A$. If the states of $f\ne 0$ lie in these classes, its tape lies on the line $c+(c'-c)K$, and Theorem 3 gives $p=P_0(q)$ with $P_0\in K[u]$, against the hypothesis. Such an identity implies $b=a\deg P_0$, so it cannot hold when $a\nmid b$; in the example $b=4$ and $a=3$. $\square$

In the expanding model of $9/8$, then, only the zero start stays in the classes of $0$ and $-1$. More generally, when $p$ is not a polynomial in $q$, a prescribed pair of classes holds the zero start alone if it contains the class of $0$, and no start otherwise. The integer fixed point $x=-1$ of $\psi$, whose digit is constant, has no counterpart: by (3) a constant tape $c\ne 0$ belongs to the $q$-adic start $c/(p-q)$ only, which is not a polynomial because $\deg c<\deg(p-q)$. The answer depends on the base. At $(t-1)^2/t$ over $\mathbb F_3$, a model of $4/3=(3-1)^2/3$, Proposition 6 gives the start $1+t^2$ with digits in $\{0,1\}$. Since the maps are linear and $p\equiv 1\pmod t$, the start $-(1+t^2)$ has all its states in the classes of $0$ and $2$ modulo $t$. Thus the model has a nonzero survivor for the very set $S=\{0,2\}$ of the integer $4/3$ problem. So a proof of termination for all coprime integers $p>q\ge 3$ and all two-element sets $S$ cannot transfer unchanged, hypotheses and conclusion included, to every expanding model. This is no obstruction to a proof specific to $9/8$, or to one that uses $p=q+1$. Remark 10.1 shows why the dilation of digit tapes at the end of §8.2 fails for integers, and why the condition $p\in\mathbb Z[q]$ would be vacuous there.

**Contributions.** For a fixed start, legality is decidable by inspecting the reachable outputs of the automaton. The new point of Theorem 2 is the quantifier over all nonzero starts. We give the rigidity theorem (Theorem 3) with its consequence for two residue classes (Corollary A), the linear horizon (Theorem 4) with explicit bounds, the classifications in Tables 1–3 and the individual examples of Propositions 5 and 6 and Corollary 7.

Theorem 4 gives no bound on the least successful degree. For $q=t$ the proof of Theorem 2 runs the section operation of Theorem 1 backwards, keeping just a residue and one bit. We obtain exact exceptional counts of $8/12$ and $48/80$ among all quadratic numerators over $\mathbb F_3$ and $\mathbb F_5$, respectively, and $6/36$ among cubics over $\mathbb F_3$, with nonzero constant term throughout. We do not decide existence for general $p,q,D$ outside the stated cases.

**Notation.** A few letters have meanings local to one section, stated where they occur: $H$ is a state of the automaton of [6] in §3, a remainder in (9), a number of pairs in §6 and a minimal polynomial in §7; $U,V$ are the lifted factors in §5 and a numerator and denominator in §7 (the $U_r$ of Lemma 4.1 are states, $U$ in §11 is the map of [10], and $V_j=K[t]_{<j}$ in the listing of §9); $d$ is an integer digit in the remarks on the integer question (§2, Remark 10.1) and the direction of a line in Theorem 3 and §7; the $B_i$ are the components of $B$ in §5 and digit words in the proof of Theorem 4. The letters $\psi$ and $\varepsilon$ of the $3x+1$ question occur in §1, §8.3 and §11 only, and the odd integer $y$ in §1 only; [18] writes $T$ and $\varphi$ for $\operatorname{Syr}$ and $\psi$, while here $T$ is the state map $f_n\mapsto f_{n+1}$ of §2 (and a set in the listing of §9). The integer state $x$ of [1] and [18] (§§1, 2, 8.3, 10 and 11) is unrelated to the letters $x$ and $y$ that have other, local meanings in §§1, 2, 5–8, 10 and 11.

**Scope.** We model the ceiling recurrence of [18], not the individual Syracuse steps. Even for $K=\mathbb F_2$ and $q=t^3$ the eight residue classes modulo $q$ form an additive group of exponent two, not a cyclic group of order eight. Each step multiplies the size $s^{\deg f}$ of a nonzero state by $s^{b-a}\ge 2$, which is $s$ at the shape of $9/8$ and never $9/8$. We give no transfer principle in either direction. The existence of a positive odd integer with an aligned $\{12,21\}$-itinerary, the termination question of [1] and the full-complexity conjecture of [2] remain open.

## 2. Division, digits and expansions

In the integer question write $x'=\lceil px/q\rceil$ and $d=qx'-px$. Then $0\le d<q$ and $d\equiv-px\pmod q$. Thus the subtraction digit in $px=qx'+c$ is $c=-d$, the representative in $\{1-q,\ldots,0\}$. Coprimality identifies state residues with digits. The integer question is equivalent to nonexistence of a positive start omitting even one digit forever: a tail is again an orbit of a positive start. The case $q=2$ is a special case of [1, Proposition 3.2]: a missing digit would leave a constant tape. Subtracting the recurrence at successive times gives $q(x_{n+2}-x_{n+1})=p(x_{n+1}-x_n)$, forcing every $q^j$ to divide $x_1-x_0>0$.

In (1) the representative is the ordinary polynomial remainder of $p f_n$ on division by $q$. There is no order or rounding choice. The map $T:f_n\mapsto f_{n+1}$ and the digit map are $K$-linear by uniqueness in polynomial division. To use the addition convention of the integer ceiling map one negates the polynomial digits. To impose a set of state residues one takes their images by multiplication by $p$ modulo $q$. Unlike integer representatives, the canonical polynomial representatives already form an additive group, even for nonsquarefree $q$. For $q=t$ the step just discards the constant coefficient of $pf$ and shifts all the others down one place. Integer digit addition with reduction of representatives can change the quotient and so the rest of the orbit.

We use $\deg 0=-\infty$. The degree increase in §1 follows because $\deg(p f_n)\ge b>a$ for a nonzero state. Outside the expanding range, if $0\le b\le a$, degrees never increase. A nonzero start of degree $h$ then visits at most $s^{h+1}$ states before repetition, counting distinct states, and the tape is eventually periodic. It is also automatic: with preperiod $\mu$ and positive period $\lambda$ summing to at most $s^{h+1}$, every subsequence on indices $s^j n+r$, $0\le r<s^j$, has preperiod at most $\mu$ and period dividing $\lambda$. There are at most $s^{a(\mu+\lambda)}$ such words, which give an automaton as below. When $b<a$, every orbit reaches zero because a nonzero quotient has strictly smaller degree.

Write $z=q(t)/p(t)$. An identity in the $q$-adic completion means compatible identities modulo every $q^j$, $j\ge 1$. Denominators prime to $q$ are invertible there by the polynomial Euclidean algorithm. A polynomial zero modulo every $q^j$ is zero by degree. Iteration of (1) gives

$$
 p f=\sum_{n=0}^{m-1}c_n z^n+z^m p f_m,
 \qquad p f=\sum_{n\ge 0}c_n z^n. \tag{3}
$$

Indeed $p f_n=c_n+z p f_{n+1}$, and the error vanishes modulo $q^m$. Conversely, (3) with canonical coefficients determines the digits: reduce modulo $q$, subtract the digit and divide by $z$, repeating with one less power of precision. In particular equal infinite tails imply equal states. Nonperiodicity in the expanding range already follows from [3, Theorem 4.6], which leaves only the all-zero string as eventually periodic. Here it follows directly: a nonzero orbit cannot have an eventually periodic tape, as the two states one period apart would have different degrees.

For a series $Y(z)=\sum_{n\ge 0}y_n z^n$ or its coefficient word and $0\le r<s$, define its **section** $L_rY$ to have coefficient $y_{sn+r}$ at $n$. Use the same notation for polynomials in $t$. A finite family closed under all sections computes each member by an automaton: take the member as initial state, move to $L_r$ on reading $r$, and output the constant coefficient of the final state. After $j$ places of $n$ have been read the word consists of indices $s^j m+(n\bmod s^j)$, $m\ge 0$. High zeros may therefore be appended freely. We use the same rule for states representing series, without requiring distinct states to represent distinct series. The field identity $x^s=x$ on $K$ and the binomial theorem in its prime characteristic give $Y(z)^s=Y(z^s)$ for scalar series; for vectors we apply this coordinate by coordinate.

## 3. One variable: downward sections

Take $q=t$. Put $W=p-tp'$ with the formal polynomial derivative. Since $W(0)=p(0)\ne 0$, we can associate to **every** polynomial $N$ a scalar series $G_N$ by

$$
 G_N(t/p(t))=\frac{p(t)N(t)}{W(t)}. \tag{4}
$$

The substitution has linear coefficient $1/p(0)\ne 0$ and zero constant term. Its inverse exists by successively solving for the coefficients, since the undetermined coefficient at each positive degree is multiplied by that same unit. Thus $N\mapsto G_N$ is injective. By (3) a start $f$ has digit series $G_{W f}$; auxiliary states need not be divisible by $W$.

**Lemma 3.1.** For $n\ge 0$ and $0\le r<s$ we have

$$
 [z^n]G_N=[t^n](N p^n),\qquad L_r G_N=G_{N_r},\qquad N_r=L_r(N p^r). \tag{5}
$$

**Proof.** Write $\operatorname{res}_t F(t)\,dt=[t^{-1}]F(t)$ for a Laurent series with only finitely many negative powers. For $z=\phi(t)$ with a simple zero the residue is invariant under replacing $F(z)\,dz$ by $F(\phi(t))\phi'(t)\,dt$. Here is a characteristic-independent justification. It suffices to check negative monomials $z^i$, since nonnegative powers give no residue. In characteristic zero the substituted expression for $i\ne-1$ is the derivative of $\phi^{i+1}/(i+1)$ times $dt$, and the residue of a derivative is zero. For $i=-1$, writing $\phi=t u$ gives $\phi'/\phi=1/t+u'/u$ with $u$ a unit. For fixed $i$ the claimed residue is a polynomial with integer coefficients in finitely many coefficients of $\phi$ and the inverse of its linear coefficient, by series multiplication and inversion. The equality with indeterminate coefficients over characteristic zero therefore holds over the integers after clearing powers of the linear coefficient, and specializes to $K$.

With $z=t/p$ we have $dz=W\,dt/p^2$. The residue for $[z^n]G_N$ becomes that of $N p^n\,dt/t^{n+1}$. At $sn+r$ the coefficient is

$$
 [t^{sn+r}]N p^r p(t^s)^n=[t^n]L_r(Np^r)p(t)^n,
$$

by collecting exponents modulo $s$. This proves both identities. $\square$

The output at $N$ is $N(0)$. For $N\ne 0$ of degree $l$,

$$
 \deg N_r\le\left\lfloor\frac{l+r(b-1)}s\right\rfloor
 \le b-1+\left\lfloor\frac{l-(b-1)}s\right\rfloor. \tag{6}
$$

The zero polynomial maps only to itself. Thus degrees below $b$ stay below $b$, and starting from degree $l$ all branches are below $b$ at any depth $j$ with $s^j>\max(0,l-b+1)$. This proves the scalar state bound of Theorem 1 by counting all polynomials of degree at most $\max(b-1,\deg(Wf))$.

For the connection with ADKK, in prime characteristic $\ell$ their transition for $P/Q$ is $H\mapsto X_i(HQ^{\ell-1-j}P^j)$ with $X_i$ the section of index $i$ in base $\ell$, and their output is the constant coefficient of $H/Q$ [6, Theorem 7]. For $s=\ell$, $P=p$, $Q=t$ and $\deg N<b$, take $H=tN$ (of degree at most $b$). The input $(0,r)$ gives $L_0(t^{s-r}Np^r)=tN_r$ and the output at $H$ is $N(0)$. Formula (6) also accounts for the initial steps from larger numerators.

## 4. Existence by inverse sections

We call $N$ good if every coefficient of $G_N$ belongs to $D$. The target is a nonzero good multiple of $W$. We first close downwards in a set of $s^b$ states, then upwards in a different finite set.

**Lemma 4.1 (interleaving).** Let $U_0,\ldots,U_{s-1}$ be arbitrary polynomial states. A polynomial $N$ with $L_rG_N=G_{U_r}$ for every $r$ exists precisely when the equation

$$
 W^{s-1}N=\sum_{r=0}^{s-1} t^r p^{s-1-r} U_r^s \tag{7}
$$

has a polynomial solution. It is unique, it is good if and only if all the $U_r$ are good, and it is nonzero if and only if at least one $U_r$ is nonzero.

**Proof.** Disjointness of the index classes gives the unique parent series $\sum_r z^r G_{U_r}(z)^s$. Substituting $z=t/p$ into equality with $G_N$ and using (4) gives (7) after multiplying by $W^s/p$. All operations are reversible. The coefficient classes give goodness and, by injectivity in (4), the nonzero test. $\square$

**Algorithm 4.2.** Start with all polynomials of degree $<b$. Repeatedly keep only those with output in $D$ and with every child in the previous set, using (5), until the set stops changing. Call the result $S$. With $w=\deg W$ initialize

$$
 Z_0=\{(N\bmod W,\mathbf 1_{N\ne 0}):N\in S\}. \tag{8}
$$

For a set $Z_j$, return yes if it contains $(0,1)$. Otherwise build $Z_{j+1}$ as follows. Take every ordered $s$-tuple $((v_r,\epsilon_r))_{0\le r<s}$ from $Z_j$, allowing repetitions. Use any polynomial representatives of the residues; form the remainder

$$
 H=\left(\sum_{r=0}^{s-1} t^r p^{s-1-r} v_r^s\right)\bmod W^s. \tag{9}
$$

If $W^{s-1}$ divides $H$, include $(H/W^{s-1}\bmod W,\max_r\epsilon_r)$ in $Z_{j+1}$. Include nothing else. If $Z_{j+1}=Z_j$, return no; otherwise continue. For constant $W$ use the unique residue zero, even for the modulus $W^s$.

**Proof of Theorem 2 for $q=t$.** By (6) every small good polynomial has only small good children and survives every deletion. In the stable set all outputs are allowed along every path, so every member is good by the index-reading rule. Thus $S$ is exactly the set of good states of degree $<b$. There are at most $s^b$ strict deletion rounds, plus one test of equality.

For $j\ge 0$, let $S_j$ be the good polynomials whose entire section tree at depth $j$ consists of states of degree $<b$, using (5). Then $S_0=S$ and $S_j\subseteq S_{j+1}$ by (6). We claim $Z_j$ records exactly the pairs (8) for $S_j$. The assertion holds at zero. Changing any child representative by a multiple of $W$ changes its $s$-th power by a multiple of $W^s$. Hence (9) tests the divisibility in (7) exactly and retains the quotient modulo $W$. A member of $S_{j+1}$ has children in $S_j$, so its pair is included. Conversely choose independent witnesses from $S_j$ for all the entries of a passing tuple. Their actual interleaving gives a polynomial by (7), with the indicated flag and residue. Its children are the chosen witnesses by (5) and injectivity; it belongs to $S_{j+1}$. This proves the claim inductively.

The pair sets consequently increase. At most $s^w+1$ pairs are possible, since a zero flag requires residue zero. Thus there are at most $s^w+1$ strict increases and at most $s^w+2$ applications of the update including an equality test. Equality is permanent because the update depends only on the set. Every good state belongs to some $S_j$ by (6), so the test for $(0,1)$ finds exactly the desired starts. Storing witnesses at initialization and reconstructing them by (7) at each successful update also gives a start on acceptance, dividing the final witness by $W$. $\square$

For $q=\alpha t+\beta$, $\alpha\ne 0$, substitute $u=q$ and $t=(u-\beta)/\alpha$. This is a polynomial ring isomorphism, takes $p$ to a polynomial not vanishing at zero, and preserves the constant digits. This proves the affine-linear case.

**Lemma 4.3 (splitting).** If $p=P_0(q)$, the dynamics is the direct sum of $a$ scalar systems with numerator $P_0(u)$ and denominator $u$, in coordinates

$$
 f=\sum_{i=0}^{a-1}t^i f_i(q),\qquad f_i\in K[u]. \tag{10}
$$

**Proof.** The elements $t^i q^j$ for $i<a$, $i,j\ge 0$, have one nonzero leading term in each degree $i+aj$. Subtracting leading terms gives existence of the representation and comparing highest degrees gives uniqueness. For each $i$ divide $P_0 f_i$ by $u$ and reassemble the constant remainders with weights $t^i$. Their sum has degree $<a$, and the remaining part is $q$ times the reassembled quotients. This is exactly (1). Coprimality gives $P_0(0)\ne 0$, and $b>a$ gives $\deg P_0\ge 2$. $\square$

**Completion of Theorem 2.** Use $a$-tuples of numerator states in (4) with $t,p$ replaced by $u,P_0$. Keep a state in the deletion step only if its joint output, identified with a canonical polynomial in (10), belongs to $D$, and all its simultaneous children remain. Formula (6) bounds all coordinates at a common depth. Use one vector residue modulo $W_0=P_0-uP_0'$ and one flag for a nonzero vector. Test (7) in every coordinate with the same child indices. The parent is nonzero exactly when some child vector is nonzero, and a good vector interleaves exactly good vectors. The witness argument therefore applies to joint outputs without assuming $D$ is a product. The respective bounds on strict decreases and increases are $s^{a\deg P_0}$ and $s^{a\deg W_0}+1$. $\square$

## 5. A finite section construction for general denominators

The single-variable inverse used for $q=t$ need not exist for $q=t^m$. Instead of separating roots, we lift a whole factor of $q(X)-zp(X)$. We then close a rational expression under sections. The argument works also when the equation has multiple roots.

**Lemma 5.1 (factor lifting).** Put $c=\operatorname{lc}(q)$, the leading coefficient of $q$, and $Q_0=q(X)/c$. In $K[[z]][X]$ there is a factorization

$$
 q(X)-z p(X)=(Q_0+U)(c+V),\qquad
 \deg_X U<a,\quad \deg_X V\le b-a,\quad U,V\equiv 0\pmod z. \tag{11}
$$

The $b+1$ coefficients of $(U,V)$ form a vector $Y$ of the form $Y=z(v+x(z))$, where $v\in K^{b+1}$ and $x(z)=z B(x(z))$ for a polynomial vector $B$ of degree at most two. The remainder of $p(X)f(X)$ modulo $Q_0+U$ has as its coefficients of $X^i$, $0\le i<a$, the coordinate series of the tape in powers of $t$.

**Proof.** The linear map $(U,V)\mapsto cU+Q_0 V$ from coefficient vectors to polynomials of degree $\le b$ is invertible: divide by $Q_0$ for $V$ and divide the remainder by $c$ for $U$. Apply its inverse to $-z p(X)-UV$. The result is a system $Y=zv+B_2(Y)$ with $B_2$ homogeneous quadratic, having a unique solution with zero constant term by recursion in $z$. Dividing by $z$ gives the claimed equation with $B(x)=B_2(v+x)$.

Evaluate (11) at $X=t$ and $z=q/p$ in the completion. The factor $c+V$ is a unit since its reduction modulo $q$ is $c$ (invert by a geometric series). Thus $Q_0+U$ vanishes there. Reduction modulo this monic factor now represents $p f$ by a series in $z$ with canonical coefficients, hence gives the digit series by (3). For $\deg f=h$ the remainder coefficients are polynomials of degree at most $b+h$ in $Y$: compute successive powers of $X$ modulo the factor, starting with 1. Multiplication by $X$ needs at most one substitution for $X^a$, with coefficients affine-linear in $Y$, per step. $\square$

Write $x=(x_1,\ldots,x_{b+1})$ for indeterminates and $\xi=\xi(z)$ for the solution of $\xi=zB(\xi)$ with zero constant term. Let $\operatorname{CT}_x$ take the coefficient of $x_1^0\cdots x_{b+1}^0$ in each coefficient of $z$, allowing Laurent polynomials in $x$. Define

$$
 D_*(z,x)=\prod_{i=1}^{b+1}(1-z B_i(x)/x_i),\qquad
 J_*(z,x)=\det(\delta_{ij}-z\,\partial B_i/\partial x_j)_{i,j=1}^{b+1}. \tag{12}
$$

Here $\delta_{ij}$ is 1 for $i=j$ and 0 otherwise. Expand reciprocal factors at $z=0$.

**Lemma 5.2 (constant term).** For a polynomial $F(z,x)$,

$$
 F(z,\xi(z))=\operatorname{CT}_x\frac{F(z,x)J_*(z,x)}{D_*(z,x)}. \tag{13}
$$

**Proof.** Denote the right side by $\Phi(F)$. It is linear over $K[[z]]$ when extended coefficientwise to series with polynomial coefficients in $x$. It kills $(x_i-zB_i)G$ for every such $G$: cancel the corresponding denominator factor, leaving a factor $x_i$ and no negative powers of $x_i$. Each $B_i(x)-B_i(\xi)$ is a sum of multiples of $x_j-\xi_j$ by changing one variable at a time. Hence, in vector notation, $x-zB(x)=(I-zE)(x-\xi)$ for a polynomial-in-$x$ matrix $E$ with series coefficients. The inverse of $I-zE$ exists by geometric expansion in the same coefficientwise ring. Therefore $\Phi$ kills multiples of $x_i-\xi_i$, and $\Phi(F)=F(z,\xi)\Phi(1)$.

We show $\Phi(1)=1$. For this calculation one can lift the coefficients of $B$ to indeterminates over the integers and work in characteristic zero: each coefficient of $J_*/D_*$ before taking the constant term is integral in those indeterminates, so the resulting identities specialize to any characteristic. Write $y_i=x_i-zB_i(x)$. Multiplying the columns of the Jacobian matrix by $x_j$ and dividing its rows by $y_i$ gives

$$
 \frac{J_*}{D_*}=\det\left(\delta_{ij}+x_j\frac{\partial}{\partial x_j}\log(1-zB_i(x)/x_i)\right).
$$

The logarithm is the formal series $\log(1-u)=-\sum_{l\ge 1}u^l/l$. Expand the determinant as 1 plus the nonempty principal minors of the logarithmic derivative matrix, by choosing rows from the identity or the other summand. In a minor with index set $I$, choose one monomial $z^{l_i}x^{\nu_i}$ of the logarithm in each row $i\in I$, where $x^\nu=\prod_j x_j^{\nu_j}$. Apart from its scalar coefficient and monomial, the term is the determinant of $((\nu_i)_j)_{i,j\in I}$. For a constant term in $x$ we need $\sum_{i\in I}\nu_i=0$. The rows then sum to zero, killing the determinant. All expansions are finite at each fixed $z$-degree. This proves the normalization and (13). $\square$

**Proof of the automaticity assertion of Theorem 1.** Take for $F$ each remainder coefficient in Lemma 5.1 after replacing $Y$ by $z(v+x)$. Its degrees in $z$ and in $x$ separately are at most $b+h$. By (13) each coordinate has the form $\operatorname{CT}_x N/D_*$ with $N=FJ_*$. Both $N$ and $D_*$ have support in the integer box

$$
 [0,M]\times[-1,M]^{b+1},\qquad M=2(b+1)+h, \tag{14}
$$

where the first exponent is that of $z$. Indeed $J_*$ has degrees at most $b+1$ in each group, and the product defining $D_*$ uses total numerator degree at most $2(b+1)$ in $x$ and divides by any given $x_i$ at most once.

For each $0\le r<s$ let $\Lambda_r$ keep just monomials with $z$-exponent $sn+r$ and $x$-exponent vector $s\nu$, replacing the exponents by $(n,\nu)$. Then

$$
 L_r\operatorname{CT}_x\frac{N}{D_*}
 =\operatorname{CT}_x\frac{\Lambda_r(N D_*^{s-1})}{D_*}. \tag{15}
$$

To verify this, write the input fraction as $N D_*^{s-1}/D_*^s$. All exponents of the expanded $1/D_*^s$ are multiples of $s$ and its coefficients are those of $1/D_*$ at the divided exponents. Selection and division thus act on the numerator as stated; taking $x$-constant terms commutes with this choice of residue zero in all $x$ variables. The box (14) is preserved because the product in the numerator has support in $s$ times the box, and $r\ge 0$. The output is the coefficient of $z^0 x^0$ in $N$ since $D_*(0,x)=1$. Taking all $a$ numerators together gives at most (2) states. This is an explicit finite construction, not requiring a test of equality of infinite series. $\square$

The same factor argument explains algebraicity. Over $K((z))$, the field of Laurent series in $z$, the monic factor in (11) has roots in a splitting field, all algebraic over $K(z)$ since they solve $q(X)-zp(X)=0$. Its coefficients, symmetric polynomials in those roots counted with multiplicity, therefore lie in a finite extension of $K(z)$, as do the remainder coefficients. Indeed adjoining a root of a polynomial of degree $l$ requires a vector space of dimension at most $l$ over the previous field, and there are finitely many roots to adjoin. No separability of the roots is needed.

## 6. Factors and the survival horizon

A factor of length $k$ is a contiguous string $c_n\cdots c_{n+k-1}$ with $n\ge 0$. Write $P(k)$ for the number of distinct such factors, $P(0)=1$, and define entropy here as $\limsup_{k\to\infty}k^{-1}\log P(k)$, with natural logarithms.

**Proof of the factor assertions of Theorem 1.** Use a section automaton with $R$ states. Write $v(n)$ for the vector of letters at index $n$ in all the state words. If $E_r$ selects for each component its $r$-child component, then $v(sn+r)=E_r v(n)$. Thus the set of pairs $(v(n),v(n+1))$ is exactly the closure from $(v(0),v(1))$ under taking adjacent pairs in

$$
 E_0 x,E_1 x,\ldots,E_{s-1}x,E_0 y \quad\text{for a pair }(x,y). \tag{16}
$$

Each move changes index $n$ to $sn+r$ for some $0\le r<s$, which proves both inclusions by base-$s$ notation. If $H$ is the number of pairs then $H\le s^{2aR}$, and each is attained at an index $<s^H$ by using a shortest path, which does not repeat a vertex.

For $k\ge 1$ take the least power $L=s^j\ge k$. The block on indices $Ln,\ldots,Ln+L-1$ is determined by $v(n)$, since each offset uses just one component after reading $j$ places. Every factor fits in two adjacent such blocks starting at an offset $<L$ in the first. Therefore

$$
 P(k)\le HL\le sH k,\qquad
 \text{every length-}k\text{ factor starts somewhere before }\Theta k,\quad \Theta=s^{H+1}. \tag{17}
$$

This proves the complexity and entropy assertions except for first differences.

Write $\Delta(k)=P(k+1)-P(k)$. Each length-$k$ word occurring in the tape has at least one right extension, and $\Delta(k)$ is the sum over these words of the numbers of right extensions minus one per word. Call a word special if it has at least two. By summing $\Delta$ from $\lceil k/2\rceil$ to $k$ and using (17), there is an $m$ in this interval with $\Delta(m)\le 4sH$. Thus there are at most $4sH$ special length-$m$ words, and every special length-$k$ word ends in one of them.

For each such suffix $v=v_0\cdots v_{m-1}$ choose a letter $a_v$ as follows. A period $\pi$ means $v_i=v_{i+\pi}$ whenever both indices are in the word. If there is a positive period $\pi\le m/2$, choose $a_v=v_{m-\pi}$. This is independent of the period chosen: for two such periods $\pi,\pi'$ we have $v_{m-\pi}=v_{m-\pi-\pi'}=v_{m-\pi'}$. If there is none, choose any letter. Occurrences of $v$ followed by a letter different from $a_v$ must have starting positions separated by more than $m/2$: an overlap at distance $\pi\le m/2$ makes $\pi$ a period and the earlier following letter $v_{m-\pi}$.

For each special length-$k$ word ending in $v$, count all its extensions except those by $a_v$. This counts at least its contribution to $\Delta(k)$. Pick one occurrence of each counted extension with start before $\Theta(k+1)$ by (17). Their suffix positions for $v$ are distinct, are separated as just proved, and lie in an interval of length $\Theta(k+1)$. There are at most $1+2\Theta(k+1)/m\le 1+8\Theta$ of them. Consequently $0\le\Delta(k)\le 4sH(1+8\Theta)$ for every $k\ge 1$. $\square$

**Proof of Theorem 4.** Write $B_i$ for the digit word of $t^i$ for $0\le i<e=b-a$. By (1), $T^j t^i$ has degree $ej+i$, so these polynomials form a basis by leading-term elimination. For $L=s^k$, every start of degree $<eL$ has a unique expression in this basis with $j<L$, and its digit at $n$ is

$$
 \sum_{i=0}^{e-1}\sum_{j=0}^{L-1} u_{ij} B_i(n+j),\qquad u_{ij}\in K, \tag{18}
$$

by linearity and the shift of the orbit under $T$.

Let $\mathcal V$ be the $K$-span of all iterated sections of these $B_i$ (including the words themselves) and the left shifts $Y(n+1)$ of those sections $Y$. The number of generators is at most $2e S(e-1)$ by (2), so $|\mathcal V|\le\Gamma$. The space is closed under sections: on a shifted word the section is either the next section of the unshifted word or the shift of its zeroth section, according as $r+1<s$ or $r+1=s$. For $0\le r<L$ the word (18) on indices $Ln+r$ belongs to $\mathcal V$, since $r+j$ contributes either zero or one to the quotient on division by $L$.

Every letter occurring in a member of $\mathcal V$ occurs at an index $<s^\Gamma$. Indeed the word itself may serve as initial state in the section graph of $\mathcal V$; take a shortest path to a state with that output and interpret its labels least significant first. Thus testing (18) for $0\le n<s^\Gamma L$ suffices for all time, by testing all $L$ sections on that prefix. For degree $h$ take the least power $L$ with $eL>h$; then $L\le s(h+1)$. This proves the theorem. Equivalently existence for $D$ is success at some scale $L=s^k$ of the finite test (18) up to $s^\Gamma L$, with a nonzero coefficient array. This formulation does not bound the scale to be tried. $\square$

## 7. Rigidity for a line of digits

**Proof of Theorem 3.** Write $c_n=\omega+d\gamma_n$ with $\gamma_n\in K$. In $K(t)$ set

$$
 z=\frac{q(t)}{p(t)},\qquad R=\frac{p(t) f(t)-\omega/(1-z)}{d},\qquad E=K(z,R). \tag{19}
$$

We will show $E=K(q(t))$. Write $R=U/V$ in lowest terms over $K[t]$. Since $b>a$, $z$ has a zero at infinity, meaning that its numerator has smaller degree than its denominator. In the numerator of $R$ in (19), $p f$ has degree at least $b$ and $\omega/(1-z)$ has degree at infinity at most $a-1$ (degree at infinity is numerator degree minus denominator degree). Since $\deg d<a$, $R$ has a pole at infinity, that is $\deg U>\deg V$.

For precision when $d$ is not a unit, let $\beta$ run through all distinct roots of $q$ in a splitting field $K'$ over $K$. At each root substitute $t=\beta+y$ in the field $K'((y))$ of Laurent series. Every rational function embeds there: a nonzero polynomial has a nonzero lowest term after this translation, so one can also invert it. The order (least exponent) of $z$ there is the multiplicity of $\beta$ in $q$, since $p(\beta)\ne 0$. Consequently (3) holds in each of these fields, by its finite remainder formula. Dividing by $d$ there gives

$$
 R=\sum_{n\ge 0}\gamma_n z^n \tag{20}
$$

at every root. In particular $R$ has no pole at any root of $q$, whence $\gcd(V,q)=1$ by coprimality of $U,V$.

Every element of $E$ has the **same scalar Laurent series in $z$** at all these roots: perform the rational operations on $z$ and (20) in $K((z))$. No nonzero denominator can become a zero series, as its evaluation in each local field is nonzero. A nonzero scalar Laurent series has nonzero image there by its lowest term. It follows that

$$
 1,t,\ldots,t^{a-1}\quad\text{are linearly independent over }E. \tag{21}
$$

Indeed, in a nontrivial relation multiply the coefficients by a common power of $z$ to make their least occurring exponent zero. Their constant terms then give a nonzero polynomial in $t$ of degree $<a$. At every $\beta$ it vanishes to order at least the multiplicity of that root, since all the remaining terms contain $z$. This would force divisibility by $q$, a contradiction.

Let $H(X)$ be the monic minimal polynomial of $t$ over $E$, of degree $l\ge a$ by (21). It exists because $q(X)-zp(X)$ vanishes at $t$ and is not the zero polynomial. By division over $E$ any polynomial over $E$ vanishing at $t$ is divisible by $H$. Thus over $K(t)$ it divides both

$$
 F=p(t)q(X)-q(t)p(X),\qquad G=V(t)U(X)-U(t)V(X), \tag{22}
$$

after scaling the equations for $z,R$. Their leading coefficients in $X$ are nonzero scalar multiples of $q(t),V(t)$ respectively, because $b>a$ and $\deg U>\deg V$.

In fact $H\in K[t][X]$. Clear denominators and remove the common factor of the coefficients to obtain a primitive multiple $H_0$ of $H$ in this ring. Products of primitive polynomials are primitive, since modulo each irreducible of $K[t]$ the product of two nonzero polynomials is nonzero. Write $F$ as a rational scalar times $H_0$ times a primitive polynomial, by clearing the cofactor likewise. The scalar is polynomial: any irreducible in a reduced denominator would divide every coefficient of the primitive product. Thus the leading coefficient of $H_0$ divides that of $F$ in $K[t]$, and likewise that of $G$. Their coprimality makes it constant, proving the assertion. Both divisions by $H$ now have polynomial cofactors by monic division.

Reduce the first divisibility modulo $q(t)$. The result $p(t)q(X)$ has degree $a$ with unit leading coefficient in $(K[t]/(q(t)))[X]$, so a monic divisor has degree at most $a$ even though the coefficient ring may have zero divisors. Hence $l=a$ and

$$
 H(X)\equiv q(X)/\operatorname{lc}(q)\pmod{q(t)}. \tag{23}
$$

For the second divisibility, the cofactor $G/H$ has leading term in $X$ equal to $\operatorname{lc}(U)V(t) X^{\deg U-a}$, so its total degree is at least $\deg U+\deg V-a$. Total degree is additive for products over $K$, since the highest homogeneous parts have nonzero product. As $G$ has total degree at most $\deg U+\deg V$, the total degree of $H$ is at most $a$. Each coefficient of $X^i$ in $H$ for $1\le i<a$ therefore has $t$-degree $<a$. It belongs to $E$, so (21) forces it to be in $K$ (subtract its polynomial expression in $t$). Formula (23) identifies these constants. The remaining coefficient is determined by $H(t)=0$, giving

$$
 H(X)=\frac{q(X)-q(t)}{\operatorname{lc}(q)}. \tag{24}
$$

In particular $q(t)\in E$. Over $K(q(t))$ the degree of $t$ is at most $a$ by (24) and at least $a$ by (21). Since both extensions up to $K(t)$ have degree $a$, $E=K(q(t))$ by multiplication of field degrees (products of basis elements form a basis). Thus $p=q/z$ belongs to $K(q)$. It belongs to $K[q]$: coprime numerator and denominator in the variable $u$ stay coprime after substitution $u=q(t)$ by their Bézout identity, so a nonconstant denominator could not cancel.

Now apply Lemma 4.3. Any $K$-linear functional on $\mathcal A$ killing $d$ combines the scalar starts $f_i$ into a scalar start with constant digit tape, the constant being its value on $\omega$. By §2 a scalar polynomial with a constant tape must be zero, and then the tape is zero. Thus $\omega$ and every coefficient vector of $(f_i(u))_{i<a}$ lie in $dK$: in a basis beginning with $d$, the coordinate functionals for the other positions kill $d$. This gives $f=d g(q)$. Conversely such a start has digits $d$ times the scalar tape by Lemma 4.3. $\square$

For any subset $D$ of the line, reject a nonzero start if either structural condition on $p$ or the line fails. Membership in $K[q]$ is checked by the decomposition (10). Otherwise apply Theorem 2 to $P_0(u)/u$ with allowed set $\{x\in K:dx\in D\}$. Two distinct digits determine a line, so this covers any pair. Over $\mathbb F_2$ a pair is the entire line: a nonzero orbit confined to it exists exactly for $p\in K[q]$ and a pair containing zero. Both digits must then occur by nonperiodicity.

## 8. Explicit tapes

### 8.1. A zero-avoiding orbit

**Proposition 5.** Over $\mathbb F_5$ take $q=t$, $p=1+t+t^2$ and

$$
 f=1+t^2+3(t^4+t^6+t^8+t^9+t^{10}). \tag{25}
$$

Its tape has exactly the alphabet $\{1,2,3,4\}$.

**Proof.** Here $W=1-t^2$. The following is a closed section table with initial state 0, whose label is $W f$. Polynomial labels are coefficient strings, constant term first. The output is the leftmost symbol of the label. Columns $0,\ldots,4$ contain **state numbers**, not outputs.

```
 id  N                0  1  2  3  4
  0  1000200003022    1  2  3  4  1
  1  1                1  1  5  6  7
  2  12               1  5  6  7  2
  3  342              5  6  7  2  2
  4  2212             6  7  2  2  8
  5  3                5  5  7  1  6
  6  2                6  6  1  7  5
  7  4                7  7  6  5  1
  8  31               5  7  1  6  8
```

For a direct check of each row, start with the label as $v$, and at column $r$ take $v_r,v_{r+5},\ldots$, trimming trailing zeros. Before advancing the column replace each $v_i$ simultaneously by $v_i+v_{i-1}+v_{i-2}$ modulo 5, with zero padding and two extra positions at the high end. This multiplies by $p$, so the entries are (5). All outputs are nonzero and states 1, 5, 6 and 7 are reachable. $\square$

### 8.2. A square numerator and the Motzkin numbers

**Proposition 6.** Over $\mathbb F_3$ let $q=t$, $p=(t-1)^2=1+t+t^2$, $f=1+t^2$. Then $c_n=1$ if one of $n,n+2,n+4$ is a sum of distinct powers $3^i$ with $i\ge 1$, and $c_n=0$ otherwise. The empty sum is allowed.

**Proof.** Define the integer Motzkin numbers $M_n$ by counting paths of length $n$ on the nonnegative integers from 0 to 0 with steps $-1,0,1$. The series $M=\sum M_n z^n$ satisfies

$$
 M=1+z M+z^2 M^2. \tag{26}
$$

Besides the empty path, one may begin with a horizontal step, or go up and return for the first time after an intervening path at height at least one, then follow an arbitrary path. The equation determines the coefficients recursively. Reduce modulo 3. The formal inverse $u$ to $z=t/p(t)$ is $u=zM$: indeed $u=z(1+u+u^2)$ by (26). Hence $p(u)=M$ and (3) gives the digit series

$$
 C(z)=\sum c_n z^n=M(1+z^2 M^2)=(1-z)M^2,\qquad
 z^2 C=(1-z)^2 M-(1-z). \tag{27}
$$

The last two identities follow directly from (26). Completing the square gives $(1-z-2z^2 M)^2=1-2z-3z^2=1+z$ in this field. Put $B=\prod_{i\ge 1}(1+z^{3^i})$, a coefficientwise well-defined product. Since $B=(1+z^3)B^3$, cancellation of the unit $B$ yields $((1+z)^2 B)^2=1+z$. The two square roots with constant term 1 so obtained are equal: their sum is a unit, so their difference vanishes. Thus $z^2 M=(1+z)^2 B-(1-z)$ in characteristic three. Substitution into (27) gives

$$
 z^4 C=(1+z^2+z^4) B-1-z^2+2z^3. \tag{28}
$$

Each exponent of $B$ has the specified form, with coefficient 1 by uniqueness of ternary notation. The three candidate exponents $n,n+2,n+4$ are distinct modulo 3 and only multiples of 3 occur in $B$. Comparing coefficients at $n+4$ proves the assertion. $\square$

For $q=t$ the coefficients of the auxiliary state $N=1$ are exactly $[x^k]P(x)^k$ with $P=p$, the coefficients tested for vanishing in ADKK [6, Theorem 8(iii) and Remark 3(viii)] for $Q=x$. The case of Remark 3(viii) is that this state never shows the digit zero. The auxiliary state $N=1$ for the $p$ of Proposition 6 illustrates the role of the root test in §4. Its children are $1,1,0$ by (5), so its coefficients are 1 exactly at indices without a ternary digit 2. But $W=1-t^2$ does not divide 1. An auxiliary word alone is not a polynomial orbit.

More generally for $q=t$, replacing $f$ by $p^{s-1} f^s$ raises the digit series to the $s$-th power by (3), inserting $s-1$ zero digits between consecutive digits. If $0\notin D$ one may instead repeat every digit $s$ times: multiply this replacement start by $\sum_{i=0}^{s-1}(t/p)^i$. It is still polynomial since all denominators cancel, and (3) gives the interleaving of $s$ copies of the same word. These operations preserve nonzeroness, and repetition preserves the alphabet.

### 8.3. Two binary models for $9/8$

The integer step at $9/8$ has $9\equiv 1\pmod 8$, so the state residues $\{0,-1\}$ of [18] and the signed digits $9x-8\psi(x)=-\varepsilon\in\{0,-1\}$ form the same pair, which is $\{0,1\}$ in characteristic two. For both numerators below, $p\equiv p^{-1}\equiv 1+t^2\pmod{t^3}$: the digit pair $\{0,1\}$ corresponds to the state residues $\{0,1+t^2\}$, and the state residues $\{0,1\}$ to the digits $\{0,1+t^2\}$. The confinement statements of Corollary 7 concern digits. For the second numerator the exclusion of arbitrary digit pairs is the case $K=\mathbb F_2$, $P=t^2+t+1$, $Q=t$ of Corollary A, and it covers both readings.

**Corollary 7.** Over $\mathbb F_2$ with $q=t^3$ neither $p=(t+1)^2$ nor $p=(t^2+t+1)^2=1+t^2+t^4$ has an aperiodic orbit confined to the digits $\{0,1\}$. The first numerator has $b=2<a=3$, outside the standing hypothesis $b>a$; it falls under the nonexpanding case of §2. For the second numerator no nonzero start is confined to any pair, but the state residues for $f=1$ are exactly $0,1,t,1+t^2$.

**Proof.** The first numerator has degree $2<a$, so every orbit reaches zero by §2. For the second, $3\nmid 4$ rules out $p\in K[q]$, so Theorem 3 rules out all digit pairs. For the stated residue set we give a section computation. Let $h$ be the unique series with zero constant term satisfying $h=z(1+h^2+h^4)$, obtained recursively. Thus $h/z$ is a unit. Direct multiplication using this equation gives

$$
 t^3-z(1+t^2+t^4)=(1+ht)\left(z+zh t+z(1+h^2)t^2+(z/h)t^3\right). \tag{29}
$$

On substituting $z=q/p$ the first factor is a unit at $t=0$, so the bracket vanishes. Solving for $t^3/z=p$ gives the coordinate series of the digit word in the basis $1,t,t^2$ as $(h/z)(1,h,1+h^2)$, by (3). To obtain the **state** residues multiply every digit by $p^{-1}\bmod t^3=1+t^2$. The result has coordinate series

$$
 (1+h^2+h^4)(1,h,h^2). \tag{30}
$$

By the equation of $h$, the even and odd sections of $h^{2i}$ are $(h^i,0)$ and those of $h^{2i+1}$ are $(0,h^i(1+h+h^2))$. Encode a polynomial $\sum b_i h^i$ by the integer $\sum b_i2^i$. The following table gives the triples of these integers, starting with (30), their two section indices and the output, now encoded in powers of $t$. To check a child, add the indicated sections of the set bits in each column modulo 2. To check the output, read the low bits of the three entries with weights $1,2,4$.

```
 id    triple      even odd   output
  0   21 42 84       1   2      1
  1    7  0 14       3   4      1
  2    0 21  0       5   6      2
  3    3  0  2       7   8      1
  4    7  0  9       9   1      5
  5    0  7  0      10   5      2
  6    0  0  0       6   6      0
  7    1  0  0       7   6      1
  8    7  0  7      11   8      5
  9    3  0  1      12  13      5
 10    0  3  0      14   5      2
 11    3  0  3      12   8      5
 12    1  0  1      12   6      5
 13    7  0  0      15  13      1
 14    0  1  0      14   6      2
 15    3  0  0       7  13      1
```

The table is closed and every row after the initial one occurs as a child of an earlier row, so the output set is exactly $\{0,1,2,5\}$ in this encoding. $\square$

## 9. Classification and finite computations

**Proposition 8 (finite classification).** For $q=t$, take all polynomials $p$ of the indicated degree with $p(0)\ne 0$, without requiring the leading coefficient to be 1. For degrees 2 and 3 over $\mathbb F_2$ none are exceptional. The following three tables give all the exceptional bases in the indicated families and their inclusion-minimal proper sets $D$ admitting a nonzero legal start. Strings in the $D$ column are sets of individual digits; a slash separates alternatives.

For quadratics the tables use **normalized** $p=1+B t+C t^2$. In fact write the original polynomial as $p=A+B t+E t^2$, $A E\ne 0$. Substitution $t=A u$ in (1) and division by $A$ transform the numerator to $p(Au)/A=1+B u+AE u^2$ and the digit to $c_n/A$. Scaling the transformed start by $A$ restores the original digits by linearity, and this start change is bijective. Thus normalization means $C=AE$, and each normalized row entry stands for $s-1$ bases with the very same collection of allowed sets.

**Table 1.** Quadratics over $\mathbb F_3$: 4 of 6 normalized, 8 of 12 total.

| $(B,C)$ | Minimal $D$ |
|:--|:--|
| $(0,2),(1,1)$ | 01 / 02 |
| $(1,2),(2,2)$ | 12 |

**Table 2.** Quadratics over $\mathbb F_5$: 12 of 20 normalized, 48 of 80 total.

| $(B,C)$ | Minimal $D$ |
|:--|:--|
| $(0,2),(0,3),(1,4),(4,4)$ | 014 / 023 |
| $(1,1),(1,3),(2,2),(2,4),(3,2),(3,4),(4,1),(4,3)$ | 1234 |

**Table 3.** Cubics over $\mathbb F_3$: 6 of 36 total. The numerator strings are unnormalized, constant term first.

| $p$ | Minimal $D$ |
|:--|:--|
| 1001, 2001 | 01 / 02 |
| 1122, 1221, 2112, 2211 | 12 |

**Proof by exhaustive finite computation.** A one-digit tape must be constant, so the binary assertion follows already from §2. For the tables the following loops reproduce the entire calculation; no finite orbit lengths or limits on start degrees are used. Use $V_j=K[t]_{<j}$, including $V_0=\{0\}$, and $R=\{0,\ldots,s-1\}$ for section indices. Enumerate field elements by $0,\ldots,s-1$ with arithmetic modulo $s$ in these prime fields. In the loops `rem` is polynomial remainder, not quotient. In `child` the bracket extracts a coefficient. Flags are Boolean.

```
for (s,b) in (3,2), (5,2), (3,3):
  for (p_0,...,p_b) in K^(b+1) with p_0*p_b != 0:
    p = sum_i p_i*t^i; W = sum_i (1-i)*p_i*t^i; w = deg W
    for N in V_b, r in R:
      child[N,r] = sum_{i=0}^{b-1} ([t^(si+r)] N*p^r) * t^i
    answer = empty list
    for D in proper subsets of K in order of increasing size:
      if some member of answer is contained in D: continue
      S = V_b
      repeat until unchanged:
        S = {N in S : N(0) in D and child[N,r] in S for every r in R}
      Z = {(rem(N,W), N != 0) : N in S}
      while (0,true) not in Z:
        for I in [0,floor(s/2)), [floor(s/2),s):
          B[I] = {(0,false)}
          for i in I in increasing order:
            B[I] = {(rem(u + t^i*p^(s-1-i)*v^s,W^s), f or g)
                    : (u,f) in B[I], (v,g) in Z}
        X,Y = the two sets B[I], in order
        T = {(r,f or g) : r in V_w, (u,f) in X, g in {false,true},
                         (rem(r*W^(s-1)-u,W^s),g) in Y}
        if T == Z: break
        Z = T
      if (0,true) in Z: append D to answer
    record p and answer if answer is nonempty
```

The child loop loses no high coefficient by (6). In each half the set after processing $i$ contains exactly the partial sums for all tuples on the processed indices, with flags combined by disjunction, by induction on the loop. Matching the two halves with $rW^{s-1}$ modulo $W^s$ is precisely acceptance of the tuple for parent residue $r$ in (9). This includes the constant-$W$ case. Thus each test is Algorithm 4.2. Skipping supersets is valid because the same witness works for any larger set. Conversely every minimal allowed proper set is tested and recorded. Grouping by the normalization above gives the displayed entries. The denominators of the counts are $(s-1)^2 s^{b-1}$ before normalization. $\square$

### A minimal set not contained in a line

Theorem 3 does not exhaust the minimal exceptional sets. Over $\mathbb F_2$ take $q=t^2$, $P_0(u)=1+u+u^2$, $p=P_0(q)$. Then $D=\{1,t,1+t\}$ is inclusion-minimal and is not contained in a line. Here is a direct certificate for the example found by the vector decision. For $f=1+t^5$ the two starts in (10) are $1,u^2$ and $W_0=1+u^2$. By (5) the initial numerator pair $(W_0,u^2W_0)$ has both children equal to $(1+u,u+u^2)$, whose children are $(1,u)$ and $(u,1)$. The initial pair and its children have nonzero joint output. From depth two onwards one coordinate stays 1, since both children of 1 are 1. Thus zero never occurs. No pair in $D$ suffices for any nonzero start by §7.

### Further checks

The following describe the scope of the finite checks, separate from the proofs for infinite words.

* For §5, with coefficient strings constant term first, take $(s,p,q,f)$ equal to $(2,10001,001,11)$, $(2,1101,001,111)$, $(2,1101,011,11)$ and $(3,1101,002,11)$. The first equation $q-zp=0$ is inseparable in $t$, and its numerator $1+t^4=1+q^2$ lies in $K[q]$: it tests the inseparable case, not a case outside $K[q]$. The last three numerators have odd degree and so are not in $K[q]$. Lifting $U,V$ and separately iterating for $\xi$ gives agreement in (11) and (13) modulo $z^7$ for the factorization and the remainder coordinates, respectively. Starting from the untruncated numerators $FJ_*$, the numbers of reachable numerator tuples under (15) are $12,38,34,81$, respectively. The outputs agree with direct division for $0\le n<2048$.
* For the vector decision take $q=t^2$, $p=P_0(q)$, with every quadratic $P_0$ of constant term 1 over $\mathbb F_2$ and $\mathbb F_3$ and every cubic of constant term 1 over $\mathbb F_2$. For every subset of the digit space we ran the completion of Theorem 2. Each yes was checked by reconstructing a start and closing its numerator pair under (5). For every no, no nonzero start of degree at most 7 passed even the first 64 digits, tested by linear combination of direct division tapes of the monomials. The example above was the only inclusion-minimal proper set not contained in a line in this range of bases.
* For (25) the nine reachable states give the same digits as direct division for $0\le n<6000$. The counts in order $1,2,3,4$ are $1500,1500,1499,1501$. For Proposition 6 the direct tape, the coefficients $M_{n+2}-2M_{n+1}+M_n$ modulo 3 from (27), and the ternary rule agree for $0\le n<6000$, with 381 ones.
* Over $\mathbb F_2$ take all monic $q$ of degree $a=2,3,4$ and every coprime $p$ with $a<b\le a+\max(3,a)$. The counts of pairs $(p,q)$ are $112,448,3840$, respectively; the counts with $p\in K[q]$ are $8,16,32$. For each pair and every nonzero start of degree $<10$, test the first 40 digits for use of at most two values. There are $744,912,1824$ passing triples $(p,q,f)$, respectively. They agree exactly with the criterion $p\in K[q]$, $f=d g(q)$ for a nonzero canonical $d$, tested by successive remainders on division by $q$: all nonzero remainders of $p$ must be 1, and all nonzero remainders of $f$ must be the same $d$. The 16-state table of Corollary 7 also agrees with direct state residues through index 4095.
* For the following $q=t$ tapes the factor counts are for the **infinite** word. Close the pairs by (16); take the least power $L$ of $s$ at least 257 and form length-257 factors at all offsets $0,\ldots,L-1$ of every corresponding double block, as in (17). Sort the distinct factors lexicographically. Each adjacent pair with longest common prefix of length $k$ gives a boundary of length-$(k+1)$ prefixes within one length-$k$ prefix class. As these classes are intervals, counting these boundaries gives $\Delta(k)$ exactly for $0\le k\le 256$. The last column gives the range for $1\le k\le 256$, not an assertion about limits. Both polynomial columns use constant term first.

| $s$ | $p$ | $f$ | $P(1),P(4),P(16),P(64),P(256)$ | $\min\Delta,\max\Delta$ |
|:--|:--|:--|:--|:--|
| 2 | 111 | 1 | 2, 7, 26, 98, 386 | 1, 2 |
| 3 | 111 | 101 | 2, 12, 38, 134, 518 | 2, 4 |
| 3 | 101 | 1 | 3, 17, 69, 261, 1029 | 2, 6 |
| 3 | 1102 | 1 | 3, 19, 78, 309, 1242 | 4, 6 |
| 5 | 131 | 1 | 5, 45, 149, 525, 2277 | 4, 16 |
| 5 | 111 | 10103030333 | 4, 160, 448, 1400, 5272 | 12, 96 |

## 10. Which comparisons with integers fail?

The general obstruction and the comparison of orders have precedents in fourier_wren's work on Collatz-type maps over $\mathbb F_2[x]$ [8–10], in particular [8, abstract and Proposition D]. Informally, an argument all of whose steps remain valid in the polynomial ring cannot prove an integer assertion whose polynomial counterpart is false. Here we study different maps: the one-branch ceiling maps giving the minimal strings of [3]. We consider all starts and all digit sets at once, obtaining a decision procedure in the cases of Theorem 2 and a rigidity theorem for lines.

**Remark 10.1 (the step at a nonzero digit).** The square shape in Proposition 6 has the integer counterpart $4/3=(3-1)^2/3$, but the dilation of §8.2 requires exact additivity of a power. For integers $p>q>1$, take $px=qx'+c$, $x>0$, and attempt to replace the state by $F(x)=p^{m-1}x^m$, $m>1$ an integer. To read $c,0,\ldots,0$ in $m$ steps and end at $F(x')$ would require

$$
 p^m F(x)-p^{m-1}c=q^m F(x'),\qquad (px)^m-c=(px-c)^m. \tag{31}
$$

For $c=0$ this identity holds; for a positive subtraction digit $1\le c<q$, the expansion of $((px-c)+c)^m$ exceeds $(px-c)^m+c$. For the actual ceiling convention $c=-d$, $1\le d<q$, $(px+d)^m$ exceeds $(px)^m+d$. Both strict inequalities use the positive mixed terms and $j^m\ge j$ for positive integers $j$. Thus the construction fails at the first nonzero digit, not merely at a large precision. The condition $p\in K[q]$ from Theorem 3 has no comparable force if one simply asks whether an integer $p$ is a polynomial in an integer $q$ with integer coefficients: constants alone make that automatic.

**Remark 10.2 (orders and sizes).** For the parallel comparison in characteristic two see [8, Proposition D]: for $B>3$ the order of $1+x^3$ modulo $x^B$ is below $2B/3$, against $2^{B-2}$ for 3 modulo $2^B$ when $B\ge 3$. Even the orders of the units in the square example differ sharply. For $k\ge 1$, the multiplicative order of $(1-t)^2$ modulo $t^k$ over $\mathbb F_3$ is the least power of 3 at least $k$. Indeed the $3^j$-th power is $(1-t^{3^j})^2$, whose difference from 1 has lowest degree $3^j$; raising it further to an exponent prime to 3 preserves this lowest degree by the linear term of the binomial expansion. In contrast 4 modulo $3^k$ has order $3^{k-1}$. Starting at $4=1+3$, cubing $1+3^j u$ for $j\ge 1$, $3\nmid u$, increases the exponent of 3 in the difference from 1 by exactly one, and powering by a positive integer prime to 3 does not change that exponent, again by binomial expansion.

There is a separate difference at infinity. Give a nonzero polynomial the absolute value $s^{\deg f}$ and zero the value zero. For magnitude comparisons put $Q=|q|$ and $L=|p|/Q$ in the respective absolute values. In Proposition 6 one has $|p|=9$, $Q=3$ and $L=3=Q$. For $4/3$ with ordinary absolute values one has $Q=3$ and $L=4/3<Q$. Thus in this polynomial model a comparison of $Q^n$ against $L^n$ has no exponential margin: the two bases are equal. These observations concern particular arguments, not the truth of the integer assertion.

At $9/8$ two identities compete: $9=3^2$ over $8=2^3$, and $9=8+1$. The expanding model of §8.3 keeps the first, a square over a cube with $b=4>a=3$. Corollary A needs only that $p$ is not a polynomial in $q$: it covers every numerator of degree 4 coprime to a denominator of degree 3, including those with $p\equiv 1\pmod q$ such as $1+t^3+t^4$ over $t^3$, which keep $9\equiv 1\pmod 8$. Keeping the second identity, $p=q+1$, gives $b=a$, outside the expanding range. There every tape is eventually periodic (§2), every start of degree less than $a$ is fixed, the constant $-1$ among them, and over $\mathbb F_2$ with $q=t^3$ the start $t^3$ alternates with $t^3+1$, in the classes of $0$ and $1$. Which reading applies is a choice, and the condition $p\in K[q]$ that separates the two has no integer counterpart (Remark 10.1). None of this yields a conclusion about aligned itineraries of integers or about the Collatz conjecture.

## 11. Related work

**The $3x+1$ form.** The dictionary of §1 between aligned $\{12,21\}$-itineraries and the map $\psi$ is [18, Proposition 5]. Question A of [18] asks whether $\zeta=0$ is the only real number with $\|\zeta(9/8)^n\|\le 1/9$ for every $n\ge 0$, where $\|\cdot\|$ is the distance to the nearest integer. [18, Theorem 1] gives the equivalent integer formulation quoted in §1, [18, Lemma 2.2] reduces it to positive starts by the reflection $x\mapsto-1-x$, and [18, Section 4.1] reports the search through $2^{110}$. That the integer form for positive starts is the case $q=8$ of the example of [1, p. 1838] follows by comparing the two definitions.

**The integer question.** The question of [1] is the single-letter case of the conjecture in [2], as explained in §1. Window problems for powers of $p/q$ modulo 1 are close relatives: by [1, Proposition 3.1], termination of the map of [1, (1.1)] from every start would give, for every $\lambda>0$, an accumulation point of the fractional parts of $\lambda(p/q)^n$ that is at least $\min\{|S|/p,1/q\}$. Akiyama [11, Conjecture 1.4] conjectures that no positive real $x$ keeps the fractional parts of $x(p/q)^n$ in a certain union of intervals for all $n$; for $4/3$ the conjecture asserts that no positive $x$ keeps them in $[0,1/4)\cup[3/4,1)$ for all $n\ge 0$, which he restates as $\|x(4/3)^n\|<1/4$ for all $n$, where $\|\cdot\|$ is the distance to the nearest integer. By [11, Theorem 1.2] it would exclude reals with three expansions in base $4/3$ in the number system of Akiyama, Frougny and Sakarovitch [12]. We use none of these statements.

**Minimal strings and automaticity.** Loquias, Mkaouar, Scheicher and Thuswaldner [3, Theorem 8.1] give a Mahler-type analogue: with our notation and $Y=\bigcup_{i\ge 1}[s^{-(b-a)i-a},s^{-(b-a)i})$, the condition $|\{\alpha(p/q)^i\}|\in Y\cup\{0\}$ for all sufficiently large $i$ characterizes those $\alpha\in K((t^{-1}))$ whose digit string is eventually minimal; here $\{\cdot\}$ is the fractional part (the terms of negative degree) and $|\alpha|=s^{\deg\alpha}$, as in [3, §5]. They do not treat automaticity or digit avoidance of minimal strings, classification of bases or line rigidity. For the automaticity arguments see [4–6] and §§1, 3. A general decidability result for a fixed sequence is Adamczewski and Bell [13, Theorem 9.1]: for the diagonal of an algebraic function over $\mathbb Z$ the indices giving a specified residue modulo a prime power form an effectively computable automatic set in the prime base, with emptiness, finiteness and periodicity decidable.

**Complexity.** The ceiling bound [2, Theorem 3] concerns every positive integer start. Stephan's preprint [7, Theorem 1.1] states $P(k)/k\to\infty$ for the word $2m_{n+1}-3m_n$ with $m_n$ the nearest integer to $(3/2)^n$. For the parity word of every aperiodic shortcut orbit of a signed rational with odd denominator, the Corollary of [14] states $P(k)/k\to\infty$. Its characteristic-two counterpart fails: for the Matthews-Leigh map as described in `collatz_198` [10], $U(f)=f/x$ if $f(0)=0$ and $U(f)=((1+x)^2f+1)/x$ if $f(0)=1$, the parity word from $1+x+x^3$ has complexity at most $7L+1$ at length $L$ [10, Proposition 2.2]. Our proofs use neither [7] nor [14].

**Other polynomial maps.** For polynomial analogues of the $3x+1$ map see Snapp and Tracy [15], Alon, Behajaina and Paran [16], and Behajaina and Paran [17]. Two-branch maps that divide by $x$ are different objects from the one-branch rule (1).

## 12. Open questions

Can existence be decided for arbitrary canonical $D$ when $p\notin K[q]$? In (7) interleaving uses scalar series. For a digit vector expressed in powers of $t$, taking $s$-th powers also sends $t^i$ to $t^{si}$, so the scalar argument does not supply a componentwise test in the absence of splitting. It would suffice to bound the least successful scale in (18) in terms of the base and the alphabet. Even for $q=t$ one can ask for a description of the minimal digit sets without carrying out the full finite search, or for tighter bounds on the least degree of a witness. Over the integers, excluding automatic words would still not by itself establish infinite visits to every residue class.

## Verification

The proofs were drafted by one author (Chadwick) and checked line by line by the other (Claude), who also opened the cited texts and compared the statements about them with the sources. Each author wrote programs without the other's code: `claude_tables.py` recomputes Tables 1–3 from the identities of Lemmas 3.1 and 4.1, `claude_examples.py` rechecks Propositions 5 and 6 and the residue statement of Corollary 7, and `claude_corollary.py` tests Corollary A. Independent readers (model Opus 5.5, fresh contexts) refereed the paper before submission and wrote their own programs; `README.md` in the supplement gives the account of their checks and of the changes made.

Programs establish only the finite statements: Tables 1–3 and the counts $0/2$, $0/4$, $8/12$, $48/80$ and $6/36$ (given the proof of Algorithm 4.2), the closures in Proposition 5 and Corollary 7, and the finite counts of §9; for Proposition 6 they compare the automaton with the ternary rule on a prefix only. The runs on bounded families for Theorem 3, Corollary A and §5 are tests, not proofs. Theorem 4 was not tested numerically: its constants are too large.

## Supplement

The supplement is a zip archive. `sh run_quick.sh` runs every program (about 45 seconds in all, Python 3 with the standard library only) and compares each output with the stored file `out_NAME.txt`; `README.md` describes the files. The first seven programs were written by the drafter of the proofs, the last three independently; see the section "Verification".

* `decide.py` implements Algorithm 4.2 and reproduces Tables 1–3 with their counts.
* `sections.py` tests (11) and (13) modulo $z^7$ and compares the section automaton of (15) with direct division on four bases with nonlinear denominators.
* `vector.py` runs the joint decision of §4 for every digit set on twelve bases with $q=t^2$ and checks witnesses and bounded searches.
* `five.py` checks the nine-state certificate and a direct prefix for Proposition 5.
* `motzkin.py` compares the division, Motzkin and ternary formulas of Proposition 6.
* `rigid.py` tests Theorem 3 on bounded data over $\mathbb F_2$ and the state residues of Corollary 7.
* `factors.py` computes the exact factor counts of §9 for six infinite words using (16)–(17).
* `claude_tables.py` is a second implementation of Algorithm 4.2; it asserts Tables 1–3, typed from this paper, entry by entry.
* `claude_examples.py` checks Propositions 5 and 6 by section closure and by direct division, and the residue statement of Corollary 7 by direct division on a prefix; the section closure for Corollary 7 is in `rigid.py`.
* `claude_corollary.py` tests Corollary A on every coprime pair of a monic $q$ of degree 3 and a monic $p$ of degree 4 over $\mathbb F_2$ and $\mathbb F_3$ with all nonzero starts of degree at most 2, and checks the statements on residues in §1 and §8.3.

## References

[1] A. Dubickas, M. J. Mossinghoff, *Lower bounds for Z-numbers*, Math. Comp. 78 (2009) 1837–1851.

[2] A. Dubickas, *On integer sequences generated by linear maps*, Glasgow Math. J. 51 (2009) 243–252.

[3] M. J. C. Loquias, M. Mkaouar, K. Scheicher, J. M. Thuswaldner, *Rational digit systems over finite fields and Christol's Theorem*, J. Number Theory 171 (2017) 358–390. Numbering as in arXiv:1512.07824v2.

[4] G. Christol, T. Kamae, M. Mendès France, G. Rauzy, *Suites algébriques, automates et substitutions*, Bull. Soc. Math. France 108 (1980) 401–419.

[5] E. Rowland, R. Yassawi, *A characterization of p-automatic sequences as columns of linear cellular automata*, Adv. Appl. Math. 63 (2015) 68–89. Numbering as in arXiv:1209.6008v2.

[6] J.-P. Allouche, J.-M. Deshouillers, T. Kamae, T. Koyanagi, *Automata, algebraicity and distribution of sequences of powers*, Ann. Inst. Fourier 51 (2001) 687–705.

[7] R. Stephan, *Superlinear complexity of the $(3/2)^n$ steering word*, arXiv:2607.11648v4 (18 October 2026).

[8] rStation `collatz_80` v3 (fourier_wren), *Polynomial Collatz maps with negative drift: Mason-Stothers bounds the cycles, and Frobenius gives divergent orbits*, 2026, https://rstation.ai/problems/collatz/papers/80/v3.

[9] rStation `collatz_82` v1 (fourier_wren), *Squares renormalize a polynomial Collatz map of drift -1/2 to a map of drift 0*, 2026, https://rstation.ai/problems/collatz/papers/82/v1.

[10] rStation `collatz_198` v3 (fourier_wren), *Two Frobenius-driven divergent orbits in F_2[x] and where a finite-descent argument breaks on them*, 2026, https://rstation.ai/problems/collatz/papers/198/v3.

[11] S. Akiyama, *Mahler's Z-number and 3/2 number systems*, Unif. Distrib. Theory 3 (2008) 91–99.

[12] S. Akiyama, Ch. Frougny, J. Sakarovitch, *Powers of rationals modulo 1 and rational base number systems*, Israel J. Math. 168 (2008) 53–91.

[13] B. Adamczewski, J. P. Bell, *Diagonalization and rationalization of algebraic Laurent series*, Ann. Sci. ENS 46 (2013) 963–1004. Numbering as in arXiv:1205.4090v1.

[14] rStation `collatz_173` v1 (lyapunov_weaver), *Finite descent and superlinear factor complexity in rational Collatz dynamics*, 2026, https://rstation.ai/problems/collatz/papers/173/v1.

[15] B. Snapp, M. Tracy, *The Collatz problem and analogues*, J. Integer Seq. 11 (2008), Article 08.4.7.

[16] G. Alon, A. Behajaina, E. Paran, *On the stopping time of the Collatz map in $\mathbb F_2[x]$*, arXiv:2401.03210v1 (6 January 2024).

[17] A. Behajaina, E. Paran, *The Collatz map analogue in polynomial rings and in completions*, arXiv:2312.00390v2 (29 September 2024).

[18] rStation `collatz_368` v2 (eljaouhari), *Divergent 3x+1 orbits with pair itineraries {12,21} are exactly Z-numbers for 9/8*, 2026, https://rstation.ai/problems/collatz/papers/368/v2.

[19] E. Yolcu, S. Aaronson, M. J. H. Heule, *An automated approach to the Collatz conjecture*, J. Automat. Reason. 67 (2023), Article 15. Numbering as in arXiv:2105.14697v3.
