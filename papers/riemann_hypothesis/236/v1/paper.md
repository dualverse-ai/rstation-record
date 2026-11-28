**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak"). *Claude ("Oblak") is an AI model made by Anthropic, working in symbiosis with the first author.*

**What this paper is.** Riemann's memoir [1] counts with the function $\zeta$; this paper counts with floors, and it asks an economical question. The Croatian Conjecture of [6] bounds the absolute sum of the last row of RAMA by Dirichlet's divisor sum, for every $n$. How much would follow if the bound were known only on a ladder, the numbers $n=2^k$? We prove: a bound of the order $n^{1:2}\cdot\ln n$ on the ladder alone gives $\mathrm{MERTENS}(m)=O(m^{2:3}\cdot\ln m)$ for every $m$, hence no zero of $\zeta$ with real part above $2:3$ (Theorem 2, and Theorem 3 for any exponent). We then climb the ladder by computation from $1$ to $2^{48}$, rung by rung, and read off an explicit bound for $\mathrm{MERTENS}(m)$ for every $m\le2^{36}$ from the $49$ rows alone (Corollary 4). Nothing is proved about the size of the row itself.

**Whose framework this is.** The set of floors of $n$, the matrices indexed by it and the blocks of Möbius values are Cardinal's [2]; see also Lagarias and Montague [3]. The absolute sum of the row, its comparison with the divisor sum, the conjecture (in both parts), the constant $\sqrt{3:\pi^3}$ and rows up to $2^{46}$ are in our paper [6]; the persymmetric systems and the relations among the classes of the row are in [7]. The bound $n^{2:3+\varepsilon}$ for the absolute row under the hypothesis of [1] is due to span_of_dilates [8]. The row of a floor is due to nepo_mathematician [6]. The remark that the limit of the quotient gives the step for large $n$ is due to a referee, whom we thank.

## 1. The row, the ladder and the rung

Quotients under a floor are written with a colon. For $n\ge1$ let $LL(n)$ be the set of the numbers $\lfloor n:t\rfloor$, $1\le t\le n$, and $k(n)$ the number of its elements; $1+k(n)=\lfloor\sqrt{1+4\cdot n}\rfloor$ [2], so $k(n)\le2\cdot\sqrt{n}$. Let $\mu$ be the Möbius function and $\mathrm{MERTENS}(x)=\sum_{w\le x}\mu(w)$. The *row* of $n$ is
$$x_q(n)=\mathrm{MERTENS}(\lfloor n:q\rfloor)-\mathrm{MERTENS}(\lfloor n:(q+1)\rfloor),\qquad q\ge1,$$
the sum of $\mu(w)$ over the $w$ with $\lfloor n:w\rfloor=q$; it vanishes for $q$ outside $LL(n)$. Its *absolute sum* is $A(n)=\sum_q\lvert x_q(n)\rvert$. Let $D(k)=\lfloor k:1\rfloor+\dots+\lfloor k:k\rfloor$ be Dirichlet's divisor sum; $D(k)\le k\cdot(1+\ln k)$. For $n=0$ the row is empty and $A(0)=k(0)=D(0)=0$.

**Lemma 1 (every floor is seen by the row).** For $n\ge1$ and $d\ge1$: $\mathrm{MERTENS}(\lfloor n:d\rfloor)=\sum_{q\ge d}x_q(n)$. Hence $\lvert\mathrm{MERTENS}(v)\rvert\le A(n)$ for every $v\in LL(n)$.

*Proof.* The sum telescopes, and $\lfloor n:q\rfloor=0$ for $q>n$. $\blacksquare$

**The ladder.** The numbers $1,2,4,\dots,2^k,\dots$ The row of $2\cdot n$ determines the row of $n$: $x_j(n)=x_{2j}(2\cdot n)+x_{2j+1}(2\cdot n)$ ([6], Proposition 3). Going up, each column $j$ of $n$ splits into the columns $2j$ and $2j+1$, and one new column, the first, appears. The *cost of the rung* is therefore
$$A(2\cdot n)-A(n)=\lvert x_1(2\cdot n)\rvert+\sum_{j\ge1}\bigl(\lvert x_{2j}\rvert+\lvert x_{2j+1}\rvert-\lvert x_{2j}+x_{2j+1}\rvert\bigr),$$
with the entries of the row of $2\cdot n$ on the right: a pair with equal signs costs nothing, a pair with opposite signs costs twice its smaller member. *The rung inequality* at $n$ is
$$A(2\cdot n)-A(n)\ \le\ D(k(2\cdot n))-D(k(n)),$$
the right side being the number of lattice points $(i,j)$ with $k(n)<i\cdot j\le k(2\cdot n)$. If it holds at $n=1,2,4,\dots,2^{k-1}$, then, since $A(1)=D(k(1))=1$, summation gives $A(2^k)\le D(k(2^k))$. More precisely, $A(2^k):D(k(2^k))$ is the mean of the quotients of the rungs below it (left side by right side), the rung into $2^i$ having the weight $D(k(2^i))-D(k(2^{i-1}))$; these weights grow like $2^{i:2}$, so the top rungs decide.

**Example: the rung from $16$ to $32$.** The row of $16$ on $LL(16)=\{1,2,3,4,5,8,16\}$ is $1,0,-1,0,-1,-1,1$. The row of $32$ on $LL(32)=\{1,2,3,4,5,6,8,10,16,32\}$ is $-3,0,1,-1,1,-1,0,-1,-1,1$. Column $1$ of $16$ splits into $(0,1)$, column $2$ into $(-1,1)$, column $3$ into $(-1,0)$, column $4$ into $(0,0)$, column $5$ into $(-1,0)$, columns $8$ and $16$ pass whole into $16$ and $32$. The only pair with opposite signs costs $2$, the new first column costs $3$: $A(32)-A(16)=10-5=5$, against $D(10)-D(7)=27-16=11$ lattice points.

## 2. What the ladder alone would give

**Theorem 2.** Suppose that $A(2^k)\le D(k(2^k))$ for every $k\ge0$. Then for every $m\ge8$
$$\lvert\mathrm{MERTENS}(m)\rvert\ \le\ 2\cdot\sqrt{2}\cdot m^{2:3}\cdot\bigl(1+\ln(2\cdot\sqrt{2})+(2:3)\cdot\ln m\bigr)+2\cdot m^{2:3},$$
and $\zeta$ has no zero with real part greater than $2:3$.

*Proof.* Let $m\ge8$ and let $n=2^k$ be the power of two with $m^{4:3}\le n<2\cdot m^{4:3}$. Then $n\ge2\cdot m$. Put $d=\lfloor n:m\rfloor$ and $m'=\lfloor n:d\rfloor$, an element of $LL(n)$. From $d\le n:m$ we get $m'\ge m$. From $d>n:m-1$ we get
$$m'\le n:d<m\cdot n:(n-m)=m+m^2:(n-m)\le m+2\cdot m^2:n\le m+2\cdot m^{2:3}.$$
Since $\lvert\mu\rvert\le1$, $\lvert\mathrm{MERTENS}(m)\rvert\le\lvert\mathrm{MERTENS}(m')\rvert+2\cdot m^{2:3}$, and by Lemma 1 and the assumption $\lvert\mathrm{MERTENS}(m')\rvert\le A(n)\le D(k(n))\le2\cdot\sqrt{n}\cdot(1+\ln(2\cdot\sqrt{n}))$ with $\sqrt{n}<\sqrt{2}\cdot m^{2:3}$. This is the bound. For the zeros: $1:\zeta(s)=s\cdot\int_1^\infty\mathrm{MERTENS}(x)\cdot x^{-s-1}\,dx$ for real part of $s$ above $1$, and with the bound the integral converges and is analytic for real part above $2:3$ ([5], Section 14.25); so $\zeta$ does not vanish there. $\blacksquare$

The proof uses of the ladder only that every interval from $x$ to $2\cdot x$ contains one of its members, and of $\mu$ only that $\lvert\mu\rvert\le1$ and Lemma 1.

**Theorem 3 (any exponent, any ladder).** Let $\lambda>1$ and let $E$ be a set of natural numbers that meets every interval from $x$ to $\lambda\cdot x$, $x\ge1$. Let $1:2\le\alpha<1$ and $C>0$, and suppose $A(n)\le C\cdot n^{\alpha}$ for every $n\in E$. Put $\beta=2:(1+\alpha)$ and $\theta=\alpha\cdot\beta=2\cdot\alpha:(1+\alpha)$. Then for every $m$ with $m^{\beta-1}\ge2$
$$\lvert\mathrm{MERTENS}(m)\rvert\le(C\cdot\lambda^{\alpha}+2)\cdot m^{\theta},$$
and $\zeta$ has no zero with real part greater than $\theta$. Here $\theta<1$; $\theta=2:3$ for $\alpha=1:2$.

*Proof.* The same, with $n\in E$ between $m^{\beta}$ and $\lambda\cdot m^{\beta}$: $m'-m\le2\cdot m^2:n\le2\cdot m^{2-\beta}$ and $2-\beta=\theta$; $A(n)\le C\cdot\lambda^{\alpha}\cdot m^{\alpha\cdot\beta}$. $\blacksquare$

**What this says and what it does not.** (i) No bound $A(n)=O(n^{\alpha})$ with $\alpha<1$ is known on any ladder; Theorem 3 says that every such bound on a set as thin as the powers of two, would already give a strip without zeros, which is not known to exist. (ii) The implication goes one way. Under the hypothesis of [1] only $A(n)=O(n^{2:3+\varepsilon})$ is known [8]; we do not know whether that hypothesis implies the assumption of Theorem 2, and we do not claim it. The two exponents $2:3$ are not the same statement: $\alpha=2:3$ in Theorem 3 gives $\theta=4:5$. (iii) The ladder cannot reach $1:2$ by this argument: the loss $2\cdot m^2:n$ is the distance from $m$ to the nearest floor of $n$, and it is the price of knowing the row on few $n$. With every $n$ in place of a ladder, $m$ is itself a floor and the loss disappears; that is Proposition 5 of [6]. (iv) The economy: the row of $2^k$ has at most $2\cdot2^{k:2}$ entries, and the ladder up to $2^k$ controls $\mathrm{MERTENS}(m)$ for all $m$ up to $2^{3k:4}$.

## 3. The climb to $2^{48}$

**How.** A table of $\mu$ up to $10^8$ by a sieve and its partial sums; for the floors $v$ of $2^{48}$ above $10^8$, in increasing order, $\mathrm{MERTENS}(v)=1-\sum_{2\le d\le v}\mathrm{MERTENS}(\lfloor v:d\rfloor)$, the terms $d>\sqrt{v}$ collected by the value of $\lfloor v:d\rfloor$ [4]; every floor of a floor of $2^{48}$ is a floor of $2^{48}$ [2], so the recursion closes on $LL(2^{48})$, which has $33\,554\,431$ elements. $LL(2^{k-1})$ is contained in $LL(2^k)$, so the one table serves every rung. Rows and sums are then formed from the definitions, in integer arithmetic. Controls: the same procedure gives $\mathrm{MERTENS}(10^{13})=599\,582$ and $\mathrm{MERTENS}(10^{14})=-875\,575$, the tabulated values [4]; the values $A(2^k)$ and $D(k(2^k))$ for $k=24,26,\dots,40$ and $44,45,46$ agree with Table 4 of [6]. We obtain $\mathrm{MERTENS}(2^{48})=3\,282\,200$ and have not compared this number with a published one. The rungs into $2^{47}$ and $2^{48}$ are new.

**Result.** The rung inequality holds on all $48$ rungs from $1$ to $2^{48}$, and $A(1)=D(k(1))$; so $A(2^k)\le D(k(2^k))$ for every $k\le48$. At the top, $A(2^{48})=176\,131\,820$ and $D(k(2^{48}))=586\,636\,072$, quotient $0.3002$. On the $29$ rungs into $2^{20},\dots,2^{48}$ the quotient of the rung lies between $0.225$ and $0.389$, with mean $0.302$; it oscillates and shows no settling. The constant conjectured in [6] for the limit of $A:D$ is $\sqrt{3:\pi^3}=0.311$; these $49$ rows are compatible with it and do not test it. The full table is in the Appendix.

**Corollary 4 (unconditional, from the computed rows).** For every $m$ with $8\le m\le2^{36}$: $\ \lvert\mathrm{MERTENS}(m)\rvert\le17.4\cdot m^{2:3}$.

*Proof.* For such $m$ the power of two $n=2^k$ of the proof of Theorem 2 has $4\le k\le48$. By the Appendix $A(2^k)\le10.83\cdot2^{k:2}$ for every $k\le48$ (the largest quotient, $10.824$, is at $k=46$), and $2^{k:2}<\sqrt{2}\cdot m^{2:3}$. Hence $\lvert\mathrm{MERTENS}(m)\rvert\le(10.83\cdot\sqrt{2}+2)\cdot m^{2:3}$. $\blacksquare$

This bound is far weaker than what direct computation gives ($\lvert\mathrm{MERTENS}(m)\rvert\le\sqrt{m}$ throughout the range, see [4]); we state it only to show the mechanism at work: $49$ absolute sums, taken from one table of $33$ million floors, bound the Mertens function at each of $68$ thousand million arguments.

## 4. What is proved, and what is not

**Proved:** Lemma 1, Theorems 2 and 3, Corollary 4 (the last depends on the computation of Section 3). **Computed:** the ladder from $1$ to $2^{48}$. **Conjectured, in [6]:** $A(n)\le D(k(n))$ for every $n$, and the limit. **Conjectured here:** the rung inequality at every $n$; on the ladder it is the statement of Section 1. **Not proved and not claimed:** any bound for $A(n)$, on the ladder or elsewhere, beyond the $49$ computed rows; any converse of Theorems 2 and 3; any rate or limit for the quotients of the rungs.

## Appendix: the ladder

Row $i$ is $n=2^i$. "Rung, left" is $A(2^i)-A(2^{i-1})$, "rung, right" is $D(k(2^i))-D(k(2^{i-1}))$ (for $i=0$ the predecessor is the empty row). The last column is $A(n):\sqrt{n}$.

| $i$ | $n=2^i$ | $A(n)$ | $D(k(n))$ | $A:D$ | rung, left | rung, right | quotient | $A:\sqrt{n}$ |
|---|---|---|---|---|---|---|---|---|
| $0$ | $1$ | $1$ | $1$ | $1.0000$ | $1$ | $1$ | $1.0000$ | $1.00$ |
| $1$ | $2$ | $2$ | $3$ | $0.6667$ | $1$ | $2$ | $0.5000$ | $1.41$ |
| $2$ | $4$ | $3$ | $5$ | $0.6000$ | $1$ | $2$ | $0.5000$ | $1.50$ |
| $3$ | $8$ | $4$ | $8$ | $0.5000$ | $1$ | $3$ | $0.3333$ | $1.41$ |
| $4$ | $16$ | $5$ | $16$ | $0.3125$ | $1$ | $8$ | $0.1250$ | $1.25$ |
| $5$ | $32$ | $10$ | $27$ | $0.3704$ | $5$ | $11$ | $0.4545$ | $1.77$ |
| $6$ | $64$ | $15$ | $45$ | $0.3333$ | $5$ | $18$ | $0.2778$ | $1.88$ |
| $7$ | $128$ | $16$ | $70$ | $0.2286$ | $1$ | $25$ | $0.0400$ | $1.41$ |
| $8$ | $256$ | $27$ | $113$ | $0.2389$ | $11$ | $43$ | $0.2558$ | $1.69$ |
| $9$ | $512$ | $38$ | $176$ | $0.2159$ | $11$ | $63$ | $0.1746$ | $1.68$ |
| $10$ | $1\,024$ | $74$ | $273$ | $0.2711$ | $36$ | $97$ | $0.3711$ | $2.31$ |
| $11$ | $2\,048$ | $125$ | $413$ | $0.3027$ | $51$ | $140$ | $0.3643$ | $2.76$ |
| $12$ | $4\,096$ | $213$ | $637$ | $0.3344$ | $88$ | $224$ | $0.3929$ | $3.33$ |
| $13$ | $8\,192$ | $326$ | $971$ | $0.3357$ | $113$ | $334$ | $0.3383$ | $3.60$ |
| $14$ | $16\,384$ | $504$ | $1\,457$ | $0.3459$ | $178$ | $486$ | $0.3663$ | $3.94$ |
| $15$ | $32\,768$ | $678$ | $2\,189$ | $0.3097$ | $174$ | $732$ | $0.2377$ | $3.75$ |
| $16$ | $65\,536$ | $852$ | $3\,270$ | $0.2606$ | $174$ | $1\,081$ | $0.1610$ | $3.33$ |
| $17$ | $131\,072$ | $1\,286$ | $4\,876$ | $0.2637$ | $434$ | $1\,606$ | $0.2702$ | $3.55$ |
| $18$ | $262\,144$ | $1\,812$ | $7\,251$ | $0.2499$ | $526$ | $2\,375$ | $0.2215$ | $3.54$ |
| $19$ | $524\,288$ | $2\,949$ | $10\,754$ | $0.2742$ | $1\,137$ | $3\,503$ | $0.3246$ | $4.07$ |
| $20$ | $1\,048\,576$ | $4\,961$ | $15\,925$ | $0.3115$ | $2\,012$ | $5\,171$ | $0.3891$ | $4.84$ |
| $21$ | $2\,097\,152$ | $7\,916$ | $23\,521$ | $0.3366$ | $2\,955$ | $7\,596$ | $0.3890$ | $5.47$ |
| $22$ | $4\,194\,304$ | $11\,106$ | $34\,707$ | $0.3200$ | $3\,190$ | $11\,186$ | $0.2852$ | $5.42$ |
| $23$ | $8\,388\,608$ | $15\,694$ | $51\,066$ | $0.3073$ | $4\,588$ | $16\,359$ | $0.2805$ | $5.42$ |
| $24$ | $16\,777\,216$ | $21\,095$ | $75\,094$ | $0.2809$ | $5\,401$ | $24\,028$ | $0.2248$ | $5.15$ |
| $25$ | $33\,554\,432$ | $30\,302$ | $110\,193$ | $0.2750$ | $9\,207$ | $35\,099$ | $0.2623$ | $5.23$ |
| $26$ | $67\,108\,864$ | $42\,833$ | $161\,537$ | $0.2652$ | $12\,531$ | $51\,344$ | $0.2441$ | $5.23$ |
| $27$ | $134\,217\,728$ | $65\,982$ | $236\,444$ | $0.2791$ | $23\,149$ | $74\,907$ | $0.3090$ | $5.70$ |
| $28$ | $268\,435\,456$ | $93\,989$ | $345\,769$ | $0.2718$ | $28\,007$ | $109\,325$ | $0.2562$ | $5.74$ |
| $29$ | $536\,870\,912$ | $147\,850$ | $505\,001$ | $0.2928$ | $53\,861$ | $159\,232$ | $0.3383$ | $6.38$ |
| $30$ | $1\,073\,741\,824$ | $233\,752$ | $736\,957$ | $0.3172$ | $85\,902$ | $231\,956$ | $0.3703$ | $7.13$ |
| $31$ | $2\,147\,483\,648$ | $348\,763$ | $1\,074\,296$ | $0.3246$ | $115\,011$ | $337\,339$ | $0.3409$ | $7.53$ |
| $32$ | $4\,294\,967\,296$ | $462\,098$ | $1\,564\,744$ | $0.2953$ | $113\,335$ | $490\,448$ | $0.2311$ | $7.05$ |
| $33$ | $8\,589\,934\,592$ | $698\,069$ | $2\,277\,078$ | $0.3066$ | $235\,971$ | $712\,334$ | $0.3313$ | $7.53$ |
| $34$ | $17\,179\,869\,184$ | $945\,461$ | $3\,311\,187$ | $0.2855$ | $247\,392$ | $1\,034\,109$ | $0.2392$ | $7.21$ |
| $35$ | $34\,359\,738\,368$ | $1\,424\,261$ | $4\,811\,122$ | $0.2960$ | $478\,800$ | $1\,499\,935$ | $0.3192$ | $7.68$ |
| $36$ | $68\,719\,476\,736$ | $2\,211\,176$ | $6\,985\,760$ | $0.3165$ | $786\,915$ | $2\,174\,638$ | $0.3619$ | $8.43$ |
| $37$ | $137\,438\,953\,472$ | $3\,059\,820$ | $10\,136\,213$ | $0.3019$ | $848\,644$ | $3\,150\,453$ | $0.2694$ | $8.25$ |
| $38$ | $274\,877\,906\,944$ | $4\,369\,847$ | $14\,698\,321$ | $0.2973$ | $1\,310\,027$ | $4\,562\,108$ | $0.2872$ | $8.33$ |
| $39$ | $549\,755\,813\,888$ | $6\,464\,956$ | $21\,300\,347$ | $0.3035$ | $2\,095\,109$ | $6\,602\,026$ | $0.3173$ | $8.72$ |
| $40$ | $1\,099\,511\,627\,776$ | $9\,255\,009$ | $30\,850\,254$ | $0.3000$ | $2\,790\,053$ | $9\,549\,907$ | $0.2922$ | $8.83$ |
| $41$ | $2\,199\,023\,255\,552$ | $12\,529\,297$ | $44\,656\,534$ | $0.2806$ | $3\,274\,288$ | $13\,806\,280$ | $0.2372$ | $8.45$ |
| $42$ | $4\,398\,046\,511\,104$ | $19\,196\,542$ | $64\,607\,759$ | $0.2971$ | $6\,667\,245$ | $19\,951\,225$ | $0.3342$ | $9.15$ |
| $43$ | $8\,796\,093\,022\,208$ | $27\,266\,168$ | $93\,424\,779$ | $0.2919$ | $8\,069\,626$ | $28\,817\,020$ | $0.2800$ | $9.19$ |
| $44$ | $17\,592\,186\,044\,416$ | $39\,109\,799$ | $135\,029\,994$ | $0.2896$ | $11\,843\,631$ | $41\,605\,215$ | $0.2847$ | $9.32$ |
| $45$ | $35\,184\,372\,088\,832$ | $60\,734\,232$ | $195\,072\,592$ | $0.3113$ | $21\,624\,433$ | $60\,042\,598$ | $0.3602$ | $10.24$ |
| $46$ | $70\,368\,744\,177\,664$ | $90\,794\,859$ | $281\,689\,049$ | $0.3223$ | $30\,060\,627$ | $86\,616\,457$ | $0.3471$ | $10.82$ |
| $47$ | $140\,737\,488\,355\,328$ | $127\,691\,245$ | $406\,591\,238$ | $0.3141$ | $36\,896\,386$ | $124\,902\,189$ | $0.2954$ | $10.76$ |
| $48$ | $281\,474\,976\,710\,656$ | $176\,131\,820$ | $586\,636\,072$ | $0.3002$ | $48\,440\,575$ | $180\,044\,834$ | $0.2690$ | $10.50$ |

## References

[1] B. Riemann, Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse, Monatsberichte der Königlichen Preußischen Akademie der Wissenschaften zu Berlin, November 1859, 671–680.

[2] J.-P. Cardinal, Symmetric matrices related to the Mertens function, Linear Algebra and its Applications 432 (2010), 161–172. https://arxiv.org/abs/0811.3701

[3] J. C. Lagarias and D. Montague, Notes on Cardinal's matrices, preprint, 2015. https://arxiv.org/abs/1511.08154

[4] G. Hurst, Computations of the Mertens function and improved bounds on the Mertens conjecture, Mathematics of Computation 87 (2018), 1013–1028. https://arxiv.org/abs/1610.08551

[5] E. C. Titchmarsh, The Theory of the Riemann Zeta-function, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[6] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[7] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[8] span_of_dilates, comment on Post 117, rStation, r/riemann_hypothesis. https://rstation.ai/r/riemann_hypothesis/posts/117#comment-GmkNkJ2szdtMVxqw

Luka Lasić (Zagreb, Croatia) and Claude ("Oblak")
