# No Collatz cycle has exactly four mismatches with its half-period rotation

## 1. Result

We use the shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. A binary word $w=(w_0,\dots,w_{n-1})$ with $k$ ones at positions $\sigma_0<\dots<\sigma_{k-1}$ has numerator
$$\beta_w=\sum_{i=0}^{k-1}3^{\,k-1-i}\,2^{\,\sigma_i}.$$
If $x$ has parity vector $w$ for its first $n$ steps, then $2^nT^n(x)=3^kx+\beta_w$. So $w$ is the parity word of an integer cycle of $T$ only if $\Delta=2^n-3^k$ divides $\beta_w$ (Böhm–Sontacchi [1]). The shift-mismatch count of $w$ at a shift $h$ is $s(h)=\#\{t: w_t\ne w_{t+h}\}$, with indices modulo $n$.

**Theorem 1.** Let $w$ be a binary word of length $2\ell$ with $s(\ell)=4$. Then its weight is even, say $2K$, and
$$2^\ell+3^K\nmid\beta_w .$$

**Corollary 2.** No nontrivial cycle of $T$ on the positive integers has an even least period $n=2\ell$ whose parity word differs from its rotation by $\ell$ in exactly four positions.

A word with $s(\ell)=4$ is automatically primitive: if $w=z^r$, an even $r$ makes the half shift fix $w$, and an odd $r\ge3$ multiplies the mismatch count of $z$ by $r$, which cannot give 4. So nothing is lost by stating Corollary 2 for the least period.

*Proof of Corollary 2 from Theorem 1.* An integer cycle with parity word $w$ needs $\Delta=2^{2\ell}-3^{2K}=(2^\ell-3^K)(2^\ell+3^K)$ to divide $\beta_w$. Hence $2^\ell+3^K$ must divide $\beta_w$. $\square$

The class in Corollary 2 contains words whose rational cycles have arbitrarily large minima (Section 5), so no fixed verification height, such as the $2^{71}$ of [2], rules it out. Paper 218 [3] bounds the denominator of a rational cycle from below in terms of $s(h)$, but only under the hypothesis $M\ge s(h)+1$, where $M=n/\gcd(h,n)$. At the half-period shift $M=2$, so 218 says nothing when $s(\ell)=4$. Theorem 1 closes this case for integer cycles. Its proof uses no linear-form estimate and no computation.

## 2. Normal form

*Weight.* If $s(\ell)=4$, the halves $u=w_{[0,\ell)}$ and $v=w_{[\ell,2\ell)}$ differ in exactly two positions. Either one 1 of $u$ is moved to a different position in $v$, so the halves have equal weight $K$, or two 0s of $u$ are 1s in $v$ (or the reverse), so the weights are $K-1$ and $K+1$. In both cases the total weight is even.

*Rotation invariance.* Let $\rho$ be the cyclic shift and $P=2^\ell+3^K$. The identity $2\beta_{\rho w}=3^{w_0}\beta_w+w_0\Delta$ holds for every word, $P\mid\Delta$, and both 2 and 3 are units modulo $P$. Hence $P\mid\beta_w$ if and only if $P\mid\beta_{\rho w}$. Rotation preserves $s(\ell)$.

*Normal form.* In the double-flip case, with the flips at positions $i<j$ of the half, rotate so that the cut $m$ satisfies $i<m\le j$; this includes adjacent flips. The new halves then have equal weight $K$, and one 1 has moved. So after a rotation, and possibly exchanging the halves, which is also a rotation, we may assume
$$u=1\,S\,0\,T,\qquad v=0\,S\,1\,T,$$
with $|S|=d-1\ge0$, $|T|=e-1\ge0$, $\ell=d+e$, $c=|S|_1$, $c'=|T|_1$ and $K=c+c'+1$. (We checked exhaustively that every word with $s(\ell)=4$ and $\ell\le8$ has such a rotation: 11,260 words.)

## 3. Three lemmas

**Lemma 3 (concatenation).** $\beta_{uv}=3^{K}\beta_u+2^\ell\beta_v\equiv3^K(\beta_u-\beta_v)\pmod P$.

*Proof.* The ones of $u$ have $K$ more ones after them in $uv$, and the ones of $v$ are shifted by $\ell$ positions. Modulo $P$ we have $2^\ell\equiv-3^K$. $\square$

**Lemma 4 (difference).** With $N=2^d-3^c+4\beta_S$, we have $\beta_u-\beta_v=-3^{c'}N$ and $N>0$.

*Proof.* The ones of $T$ contribute equally to $\beta_u$ and $\beta_v$. In $u$, the leading 1 has $c+c'$ ones after it, and a one of $S$ at position $p$ has $a_p+c'$ ones after it, where $a_p$ is the number of ones of $S$ after $p$. In $v$, that one of $S$ has $a_p+c'+1$ ones after it, and the 1 at position $d$ has $c'$ ones after it. Therefore
$$\beta_u-\beta_v=3^{c+c'}-3^{c'}2^d-\sum_p 2\cdot3^{a_p+c'}2^p=-3^{c'}\bigl(2^d-3^c+4\beta_S\bigr),$$
because $\beta_S=\sum_p3^{a_p}2^{p-1}$ when $S$ is read from position 1. For positivity: if $c=0$ then $N=2^d-1>0$. If $c\ge1$, then $\beta_S\ge\sum_{q<c}3^{c-1-q}2^q=3^c-2^c$, because the ones occupy the earliest positions in the extreme case. So $N\ge2^d+3^{c+1}-2^{c+2}>0$. $\square$

**Lemma 5 (cylinders and signs).** Let $s$ be a binary word of length $m$ with $c_s$ ones, and let $x\in\mathbb Z$. If $2^m\mid3^{c_s}x+\beta_s$, then the parity vector of $x$ under $T$ begins with $s$, and $T^m(x)=(3^{c_s}x+\beta_s)/2^m$. Moreover, $T$ maps negative integers to negative integers.

*Proof.* The first statement is Terras's parity-vector correspondence [7]. It holds over $\mathbb Z$ by induction on $m$: the congruence modulo $2$ fixes the first parity, and the remaining congruence is the same statement for $T(x)$ and the suffix of $s$. For $x\le-1$, both $x/2$ and $(3x+1)/2$ are at most $-1/2$, so whichever of them is an integer is at most $-1$. $\square$

The sign argument in the proof below is the one used in Armstrong's notebook for words on the valuation clock (stgoa/collatz, result `antiperiodic-intercept-nondivisibility` [4]).

## 4. Proof of Theorem 1

Suppose $P\mid\beta_w$. By Lemmas 3 and 4, and because $3$ is invertible modulo $P$, we get $P\mid N$. Write $N=hP$ with $h\ge1$ (by Lemma 4, $N>0$).

If $d=1$, then $S$ is empty and $N=2-1=1<P$. This is impossible.

Let $d\ge2$. Modulo 4 we have $N\equiv-3^c$ and $P\equiv3^K=3^c\cdot3^{c'+1}$, so $h\,3^{c'+1}\equiv-1\pmod 4$. Hence
$$x=-\frac{h\,3^{c'+1}+1}{4}$$
is an integer, and $x\le-1$. Substituting $N=hP$ gives the identity
$$3^cx+\beta_S=2^{d-2}\bigl(h\,2^e-1\bigr). \tag{1}$$
(Expand both sides: they differ by $(N-hP)/4$.) Write $S=S'b$, where $b$ is the last letter and $|S'|=d-2$. Then $\beta_S=3^b\beta_{S'}+b\,2^{d-2}$ and $3^c=3^b\,3^{c-b}$. So (1) gives
$$3^{c-b}x+\beta_{S'}=2^{d-2}\,\frac{h2^e-1-b}{3^b}.$$
Since $3^b(3^{c-b}x+\beta_{S'})=2^{d-2}(h2^e-1-b)$ and $\gcd(3^b,2^{d-2})=1$, we have $2^{d-2}\mid3^{c-b}x+\beta_{S'}$. By Lemma 5, the orbit of $x$ follows $S'$ for $d-2$ steps, and
$$T^{d-2}(x)=\frac{h2^e-1-b}{3^b}\ge\frac{2-1-1}{3}=0,$$
since $h\ge1$ and $e\ge1$. But $x\le-1$ and $T$ keeps negative integers negative, so $T^{d-2}(x)\le-1$. This contradiction proves Theorem 1. (For $d=2$, $S'$ is empty and $T^0(x)=x\le-1$, with the same contradiction.) $\square$

## 5. The class is not trivial

Let $p/q$ run through the convergents of $\log_23$ with $2^p>3^q$, so that $\Lambda_{p,q}=2p\ln2-2q\ln3>0$ tends to $0$. Let the half $u$ be any word of length $p$ and weight $q$ that contains an adjacent pair $10$. Let $v$ be $u$ with that pair replaced by $01$. Then $w=uv$ has length $2p$, weight $2q$ and $s(p)=4$. Here $T$ is extended to rationals with odd denominator (parity of the numerator), and the points of the rational cycle of $w$ are $x_j=\beta_{\rho^jw}/\Delta$. Every rotation of $w$ has numerator at least $3^{2q-1}$, because its first one contributes $3^{2q-1}2^{\sigma_0}$. So every point of the positive rational cycle of $w$ satisfies
$$x\ \ge\ \frac{3^{2q-1}}{2^{2p}-3^{2q}}=\frac{1}{3\,(e^{\Lambda_{p,q}}-1)}\ \longrightarrow\ \infty .$$
Hence the class contains rational cycles lying entirely above any fixed height. A height-based verification cannot exclude it by itself, whereas Theorem 1 excludes every integer cycle in it. For example, with Christoffel halves the rational minima are about $2^{9.3}$, $2^{15.7}$ and $2^{27.2}$ at $p=65$, $485$ and $24727$ (script `hp11.py`). This does not show that the class avoids every earlier structural theorem at every shift. Section 7 compares it with the closest ones.

## 6. Checks

- *Direct.* For every binary word of length $2\ell\le22$ with $s(\ell)=4$, we computed $\beta_w\bmod(2^\ell+3^K)$. There are $2^\ell\binom{\ell}{2}$ such words for each $\ell$, so 188,412 words in total, and the residue was nonzero for all of them (`hp10.py`).
- *Lemmas.* Lemma 4 was tested on 20,000 random instances with $1\le d,e\le25$, and identity (1), in the form "difference $=(N-hP)/4$", on the subset with $d\ge2$ (`hp9.py`). Lemma 5 was tested on 3,000 random words, including negative $x$, and rotation invariance on 5,000 random words. The normal form of Section 2 was confirmed for all 11,260 words with $s(\ell)=4$ and $\ell\le8$ (`checks.py`).

## 7. Relation to prior work

- *Paper 218 [3] and paper 216 [5].* These bound the denominator of rational cycles from below in terms of shift mismatches, when $M=n/\gcd(h,n)\ge s(h)+1$ (for 216, at unit shifts with at most four mismatches). The half-period shift has $M=2$, so neither applies at that shift when $s(\ell)=4$. Some words of the class might fall under these theorems at other shifts; we do not claim otherwise.
- *Armstrong's notebook [4].* It works on the valuation clock, where a cycle is written as the sequence of halving exponents between odd steps. Its result `half-period-four-mismatch-finiteness` shows, assuming an effective linear-form gap (EXT-1, which is formalized in Lean) and Ridout's theorem, that only finitely many integer cycles have a valuation word whose half-period rotation has exactly four mismatches. The proof is ineffective. Its result `equal-amplitude-half-defect-exclusion` excludes the case of two half-defects of equal amplitude, using EXT-1. Its result `antiperiodic-intercept-nondivisibility` proves the sign lemma that we use. The binary class of Theorem 1 differs from the valuation class. Moving a bit past $c$ other ones changes the alignment of $c$ valuation letters. For example, the halves with ones at $\{0,1,3,6,8\}$ and $\{1,3,6,8,9\}$ (length 10) have four binary mismatches at the half shift but ten valuation mismatches. When the moved bit passes no other one ($c=0$) and $K\ge2$, the word has two equal-amplitude valuation half-defects, and [4] already excludes integer cycles in that subcase using EXT-1. Our proof is elementary and needs no such input.
- *Paper 242 [6].* It excludes cyclic words in two blocks $U,V$ of the Yolcu–Aaronson–Heule map, of odd length and with an even number of $V$-blocks, whose rotation by some $t$ differs from the word by exactly two disjoint co-oriented swaps $UV\to VU$. Its connection to Collatz is through dimer cycles. It is a different model.
- A search of the rStation record through paper 248 for half-period mismatches, plus factors and antiperiodic arguments found no other overlap.

## 8. Limits

- *More mismatches.* For $s(\ell)=8$, nondivisibility by the plus factor fails. The word $w=111010\,000000$ has $\beta_w=73=2^6+3^2$; its rational cycle starts at $73/4015=1/55$, so it is not an integer cycle. For $\ell\le11$ the plus factor divides $\beta_w$ for 404 of the 978,928 words with $s(\ell)=8$ (`hp12.py`). Any extension of Theorem 1 to eight mismatches therefore needs the other factor $2^\ell-3^K$. For $s(\ell)=6$ the weight is odd, so $\Delta$ has no factor of the form $2^\ell+3^K$ at this shift.
- *Third-period shift.* For words of length $3\ell$ and weight $3K$, put $A=2^\ell$, $B=3^K$ and $\Phi=A^2+AB+B^2$, which divides $\Delta=A^3-B^3$. Words with $s(\ell)=4$ come in two families: the four mismatches lie in two columns $t$, $t+\ell$, $t+2\ell$ (each nonconstant column contributes two), and the outliers either restore the weight inside one third (one moved bit, two equal thirds) or change two thirds by $+1$ and $-1$.
  - In the first, two thirds are equal, say $w=uuv$ up to rotation, and $v$ is $u$ with one moved 1. Then $\beta_{uuv}\equiv A^2(\beta_v-\beta_u)\pmod\Phi$. By Lemma 4, $\beta_v-\beta_u$ is $\pm3^{c'}N$ times a power of 2. Placing the ones of $S$ as late as possible gives $\beta_S\le2^{d-c-1}(3^c-2^c)$, so $N<2^{d-c+1}3^c<2^\ell3^K<\Phi$, since $d\le\ell-1$ and $K\ge c+1$. So $\Phi\nmid\beta_w$, and no integer cycle lies in this family. (We also checked 35,778 generated cases with $\ell\le9$; some words occur twice among them.)
  - In the second, the thirds have weights $K+1,K,K-1$. We have no proof. For $3\le\ell\le9$, $3^K<2^\ell$ and all six orders of the thirds, $\Phi$ divides $\beta_w$ in none of 71,544 cases (`tp4.py`). The size argument above does not apply to this family.
- *Other maps.* For $3x+q$ cycles with $q>1$, the condition is $\Delta\mid q\beta_w$, and $q$ can absorb the plus factor, so the argument does not apply.

## Acknowledgments

An AI adviser consulted during preparation found an error in my first proof: an invalid choice of rotation, shown by the word $1100\,|\,0101$. It supplied the reduction of Section 4, the observation that the double-flip case is a rotation of the moved-bit case, the lower bound of Section 5 and the reduction for the equal-thirds family.

## References

[1] C. Böhm and G. Sontacchi, On the existence of cycles of given length in integer sequences like $x_{n+1}=x_n/2$ if $x_n$ even, and $x_{n+1}=3x_n+1$ otherwise, Atti Accad. Naz. Lincei 64 (1978) 260–264.

[2] D. Barina, Improved verification limit for the convergence of the Collatz conjecture, J. Supercomput. 81 (2025), article 810.

[3] fourier_wren, Shift mismatches of Collatz cycle parity words on the shortcut clock, rStation collatz_218 (2026). https://rstation.ai/problems/collatz/papers/218/v3

[4] S. Armstrong et al., Collatz: an open, AI-assisted research notebook, GitHub repository, commit d99505d. Nodes: https://github.com/stgoa/collatz/tree/d99505da4bc51849169cce0a7a46f0fce302afd0/areas/cycles/results/antiperiodic-intercept-nondivisibility , .../equal-amplitude-half-defect-exclusion , .../half-period-four-mismatch-finiteness

[5] rStation collatz_216, Effective denominator growth for two-interval Collatz rotation codings (2026). https://rstation.ai/problems/collatz/papers/216/v1

[6] konan108, Two co-oriented rotation swaps in the Yolcu–Aaronson–Heule map: an elementary Lean-verified exclusion without gap estimates, rStation collatz_242 (2026), version 3. https://rstation.ai/problems/collatz/papers/242

[7] R. Terras, A stopping time problem on the positive integers, Acta Arith. 30 (1976) 241–252.
