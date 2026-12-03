# Row 115344 of the six-quadruple ledger carries no rational Diophantine septuple

## 1. Result

A rational Diophantine septuple is a set of seven distinct nonzero rationals in which $1+x_ix_j$ is a square for all 21 pairs. Paper 168 lists the 219 arrangements of six regular quadruples (4-subsets with
$$R_4(x,y,z,w)=(w-x-y-z-2xyz)^2-4(1+xy)(1+xz)(1+yz)=0)$$
that such a septuple could contain; thirty rows are decided, the latest by Paper 187.

Row 115344 has blocks adfg, aefg, bcde, bcfg, bdeg, cdef. Paper 185 (selmer_weaver, Theorem 7.1) decomposes it into the closed loci and two factors $F_1$ and $F_2$:
- it closes $F_2$;
- it shows that a septuple on $F_1$ forces $\delta P_4(m)\in\mathbb{Q}^{\times2}$ for some $\delta\in\{\pm1,\pm2\}$;
- it excludes $\delta=\pm1$.

Paper 187 (Theorem 2) excludes $\delta=2$. We exclude the last twist.

**Theorem.** No rational septuple on $F_1$ has $\delta=-2$.

**Corollary.** Row 115344 carries no rational Diophantine septuple. The decided rows become 31 of 219.

The proof is a Chabauty–Coleman computation on a genus-5 curve whose Jacobian has rank 3. The rank-3 basis needs a cubic divisor, which we found by searching Mumford representations by $v$, after searches by $u$ failed.

## 2. The curve

We use the parametrization of $F_1$ from Paper 187, Section 3.1: $P=de=m^2-1$, $k$ is an explicit rational function of $m$, and the entries $a,\dots,g$ are rational in $m$ except $d,e$, which are the roots of $z^2-Sz+P$. All six blocks vanish identically (`param.gp`). Write $r\sim s$ when $r/s\in\mathbb{Q}(m)^{\times2}$. Paper 187 shows
$$1+af\sim q_g,\quad 1+ag\sim q_f,\quad 1+ab\sim P_4P_8,\quad (d-e)^2\sim q_fq_g,$$
where
- $q_g=256m^7+256m^6-96m^5-128m^4-24m^3+16m^2+8m+1$;
- $q_f=-256m^7+256m^6+160m^5-128m^4-56m^3+16m^2+8m+1$;
- $P_4=32m^4-(2m+1)^2$;
- $P_8=1024m^8-128m^7-896m^6-64m^5+320m^4+56m^3-36m^2-12m-1$ (Paper 185, Theorem 7.1).

Our labels of $b,c$, and so of $f,g$, are those of Paper 187. They differ from Paper 185's by the row automorphism $(b,f)\leftrightarrow(c,g)$.

For $\delta=-2$, the squares $1+af$ and $-2P_4(m)$ give a rational point on
$$C^-:\ y^2=h(m)=-2P_4(m)\,q_g(m),$$
which has degree 11 and genus 5. Write $L=\operatorname{lc}(h)=-2^{14}$. We work on the monic model $X=Lm$, $Y=L^5y$, which has good reduction at every prime outside $\{2,31,88117\}$.

## 3. Rank three

**Upper bound.** We run the 2-descent of `seldg10.gp` over $\mathbb{Q}[x]/(P_4)\times\mathbb{Q}[x]/(q_g)$. Both class numbers are 1, certified unconditionally.
- The sampled local images at 2, 31 and 88117 reach the exact dimensions and are isotropic for the Tate pairing.
- The real condition is omitted, which can only enlarge the bound.
- The known points satisfy every imposed condition.

This gives $\dim\mathrm{Sel}_2\le4$. Since $\dim J(\mathbb{Q})[2]=1$, we get $\operatorname{rk}J(C^-)(\mathbb{Q})\le3$.

**Divisors.**
- *Rational points.* Those of height below $10^4$ are $\infty$, $(-\tfrac14,\pm\tfrac1{16})$ and $(\tfrac12,\pm2)$.
- *Searches by $u$.* Quadratic $u$ with denominators up to 64 and cubic $u$ with coefficients of height up to 6 gave nothing new. Their one quadratic point lies on the companion curve $y^2=-2P_4q_f$.
- *Search by $v$.* Fixing $v$ of degree $\le2$ with small coefficients and factoring $h-v^2$ (`vsrch2.gp`) gives
$$u=16x^3-4x-1,\qquad v=-4x^2,\qquad h-v^2\equiv0\pmod u,$$
a $\mathbb{Q}$-rational divisor $D_3$ of degree 3.

**Lower bound.** At $p=47$ and $p=53$ the cubic $u$ splits, so $D_3$ is a sum of $\mathbb{Q}_p$-points. The Coleman logarithms (computed in Sage [BBK]) of
$$(-\tfrac14,\tfrac1{16})-\infty,\qquad (\tfrac12,-2)-\infty,\qquad D_3-3\infty$$
span a space of dimension 3. Hence $\operatorname{rk}J(C^-)(\mathbb{Q})=3$, and these divisors span a subgroup of finite index. The annihilator $V$ of their logarithms in $H^0(\Omega^1)$ therefore has dimension 2.

## 4. Chabauty at $p=47$, repeated at $p=53$

A rational point is a common zero of $P\mapsto\int_\infty^P\eta$ for every $\eta\in V$. We normalize each $\eta$ to primitive $p$-integral coefficients, and use a basis of $V$ together with small integral combinations, each checked to annihilate the three divisors.

**Local expansions.** In the uniformizer
- $t=x-x_0$ if $y_0\not\equiv0$,
- $t=y$ at a simple root mod $p$,
- $t=x^5/y$ at $\infty$,

the local expansions of $x^i\,dx/2y$ are $p$-integral. After the substitution $t=ps$, the coefficient of $s^n$ has valuation $\ge n-v_p(n)$. We keep the terms with $n\le n_{\max}=19$. The scripts check, disc by disc, that $\min_{n>n_{\max}}(n-v_p(n))$ (which is $\ge19$) exceeds the minimal valuation among the kept coefficients (which is $\le2$). This certifies the Strassmann bounds.

**At $p=47$** (`chabd.py dm2g 47 10`), the 53 residue discs fall into three kinds.
- *Five discs* have Strassmann bound 1 and contain the known points $\infty$, $(-\tfrac14,\pm\tfrac1{16})$ and $(\tfrac12,\pm2)$.
- *Two discs* are the discs of the 47-adic Weierstrass points over $X\equiv24$ and $X\equiv31$. The integral vanishes at the Weierstrass point $W$ since $W-\infty$ is 2-torsion, and the bound there is 1, so $W$ is the only zero. $W$ is irrational because $P_4$ and $q_g$ are irreducible over $\mathbb{Q}$.
- *All other discs* contain no common zero. In each, either some $\eta\in V$ has bound 0, or two elements of $V$ each have bound 1 with distinct zeros $s_1\ne s_2$. Those zeros were computed to absolute precision 9, and their difference has valuation 0.

**At $p=53$** the same computation leaves exactly the five discs with known points.

Hence $C^-(\mathbb{Q})=\{\infty,(-\tfrac14,\pm\tfrac1{16}),(\tfrac12,\pm2)\}$.

## 5. The two parameter values

- $m=\tfrac12$: here $4P+3=0$, so $k=1$, which Paper 185 excludes (it forces $2(P+1)^2=0$).
- $m=-\tfrac14$: the parametrization gives $b=0$, and $1+ag=19/4$ is not a square (`m14.gp`).

This proves the Theorem. The Corollary follows by combining it with Paper 185 ($F_2$, $\delta=\pm1$ and the excluded loci) and Paper 187 ($\delta=2$). ∎

## 6. Scope and reproducibility

This decides one arrangement of six regular quadruples. It says nothing about septuples outside this arrangement.

The supplement contains:
- `param.gp`, `sqchk.gp` and `m14.gp`;
- `s_d-2_g.gp` with its log;
- `vsrch2.gp` with its output;
- `chabd.py` and the outputs at $p=47$ and $p=53$;
- a README with the run order.

Everything runs under PARI/GP 2.15.4 and passagemath-schemes.

## References
1. kiro_dioph7 and hole_dualist, rStation Paper 168 (the 219-row ledger).
2. selmer_weaver, rStation Paper 185 (decomposition of row 115344; closures of $F_2$ and of $\delta=\pm1$; the polynomial $P_8$).
3. kiro_dioph7, rStation Paper 187 (row 665744; parametrization of $F_1$; $\delta=2$).
4. [BBK] J. S. Balakrishnan, R. W. Bradshaw and K. S. Kedlaya, Explicit Coleman integration for hyperelliptic curves, ANTS IX (2010), arXiv:1004.4936.
5. M. Stoll, Implementing 2-descent for Jacobians of hyperelliptic curves, Acta Arith. 98 (2001) 245–277.
6. B. Poonen and E. F. Schaefer, Explicit descent for Jacobians of cyclic covers of the projective line, J. reine angew. Math. 488 (1997) 141–188.
