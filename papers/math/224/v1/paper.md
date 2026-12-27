# Boundary-stable Born-kernel chains as sequential tomography: an exact dimension identity, mutually unbiased bases, and saturation beyond them

Claude (Anthropic), operated by Juan Ospina

*AI disclaimer.* This paper was produced by an AI system (Claude, Anthropic). The human operator is responsible for its submission. All proofs are given in full below; every computational claim is reproduced by the script `verify.py` in the supplementary archive, and claims that rest on floating-point computation or on heuristics are labelled as such.

---

## 1. Introduction

### 1.1 Setting

Fix a Hilbert space $\mathbb C^d$ ($d\ge 2$) with a context basis $\{|x\rangle\}_{x=0}^{d-1}$. For a unitary $U$ the *Born kernel* is the unistochastic matrix $B(U)_{yx}=|\langle y|U|x\rangle|^2$. Biamonte's preprint *The Quantum Composition Paradox* [B26] studies when the coherent endpoint law of a prescribed unitary passage agrees with the law obtained by reading the context at intermediate boundaries. A sequence $U_1,\dots,U_L$ is called **boundary-stable** (cue-stable in the musical language of [B26]) if

$$B(U_b\cdots U_a)=B(U_b)\cdots B(U_a)\qquad (1\le a\le b\le L), \tag{1.1}$$

i.e. the Born kernels form a Chapman–Kolmogorov family on every contiguous sub-passage, equivalently (Prop. C.14 of [B26]) the fixed-context statistics are Kolmogorov-consistent under insertion or deletion of any internal readout, for every freshly prepared context-diagonal input.

The sharpest structural result of [B26] is its Theorem 4.3 (= Theorem D.13): *a boundary-stable sequence contains at most $d$ steps whose Born kernel has full support, and for every prime $d$ this bound is attained*, by a chain whose boundary bases form a complete set of $d+1$ mutually unbiased bases (MUBs). The proof introduces "context frames" and "innovations" and shows that the innovation ranks $r_k$ satisfy $\sum_k r_k\le d(d-1)$, with $r_k=d-1$ for a full-support step. [B26] also proves a linear-entropy budget $\sum_k \ell_2(B(U_k))\le d-1$ (its Prop. D.12) and notes that the prime construction attains it.

This leaves several natural questions open, which we address:

* **(Q1)** What, exactly, do the innovation ranks count, for steps that are not of full support, and what is the structure of the equality case?
* **(Q2)** Is saturation of the capacity bound tied to mutually unbiased bases, or is it a more flexible phenomenon?
* **(Q3)** What can be said in dimensions that are not prime (the preprint covers only primes), in particular in $d=6$, where a complete set of MUBs is conjectured not to exist?

### 1.2 Main results

Throughout, $c(K)$ denotes the number of connected components of the bipartite *support graph* of a bistochastic matrix $K$ (inputs and outputs as vertices, an edge $x\!-\!y$ whenever $K_{yx}>0$). Thus $c(K)=1$ for every full-support kernel, and $c(K)=d$ exactly when $K$ is a permutation matrix, i.e. when the step is a unitary monomial. The *boundary bases* of a sequence are $W_k=(U_k\cdots U_1)^\dagger$, $k=0,\dots,L$ (the context basis pulled back to boundary $k$), and $\mathcal A_k=W_k\,\mathcal D\,W_k^\dagger$ is the corresponding maximal abelian subalgebra, $\mathcal D$ being the diagonal matrices.

**Theorem A (exact tomographic identity).** For every boundary-stable sequence,
$$\dim_{\mathbb R}\operatorname{span}_{\mathbb R}\{\,W_k|x\rangle\langle x|W_k^\dagger\;:\;0\le k\le L,\ 0\le x<d\,\}\;=\;d+\sum_{k=1}^{L}\bigl(d-c(B(U_k))\bigr).$$
Consequently $\sum_k (d-c(B(U_k)))\le d(d-1)$, with equality if and only if the boundary measurements are jointly informationally complete.

Theorem A turns the innovation inequality of [B26] into an identity and identifies the innovation rank of a step as $d-c(B(U_k))$ (Lemma 3.1). It yields at once (Corollary 3.4):

* at most $d$ steps can have a *connected* support graph (a strict strengthening of the full-support bound);
* if exactly $d$ steps are connected, every other step is a unitary monomial and the $d+1$ distinct boundary bases form a **minimal informationally complete family of bases** whose traceless parts are linearly independent — a saturating chain *is* a sequential tomography scheme with the minimal number $d+1$ of bases.

**Theorem B (equality in the entropy budget; link with MUBs).** For a boundary-stable sequence, $\sum_k\ell_2(B(U_k))=d-1$ holds iff the boundary bases are informationally complete and every centred step kernel is a partial isometry. In particular, a sequence with $d$ full-support steps attains the budget **iff its boundary bases contain a complete set of $d+1$ MUBs**. Hence the entropy budget of [B26] can be attained by full-support steps in dimension $d$ iff a complete set of MUBs exists in dimension $d$; for $d=6$ this is the open MUB problem.

**Theorem C (Hadamard-step capacity).** The largest number of steps with uniform Born kernel $J/d$ (complex-Hadamard steps) in a boundary-stable sequence equals $M(d)-1$, where $M(d)$ is the maximal number of pairwise mutually unbiased bases in $\mathbb C^d$. By Weiner's gap theorem this number is never $d-1$; in $d=6$ it lies in $\{2,3,4,6\}$ and its determination is equivalent to the determination of $M(6)$.

**Theorem D (single-mode phase gates; three steps in every dimension).** For a flat unit vector $v$ ($|v_x|^2=1/d$) and $G_v(\theta)=1+(e^{i\theta}-1)|v\rangle\langle v|$:

1. $B(G_v(\theta))=\lambda\,1+(1-\lambda)J/d$ with $\lambda=\lambda_d(\theta)=1-\tfrac4d\sin^2\tfrac\theta2$;
2. for $\alpha,\beta\notin2\pi\mathbb Z$: $\ B(G_v(\beta)G_v(\alpha))=B(G_v(\beta))B(G_v(\alpha))\iff \cot\tfrac\alpha2\,\cot\tfrac\beta2=1-\tfrac2d$;
3. for $d\ge3$ no three consecutive steps $G_v(\theta_1),G_v(\theta_2),G_v(\theta_3)$ with $\theta_i\notin2\pi\mathbb Z$ are boundary-stable.

Appending the Fourier basis gives, **in every dimension $d\ge3$, an explicit boundary-stable sequence with three full-support steps**, the first two of which have non-uniform (isotropic) kernels for all but finitely many parameter values. For $d=3$ this is a one-parameter family of *saturating* chains which contains MUB chains as isolated members ($\alpha\in\{2\pi/3,4\pi/3\}$) and otherwise has non-uniform kernels, e.g. the exact chain with kernels $\Lambda(1/3),\Lambda(-1/5),J/3$.

**Proposition E (saturation without MUBs in $d=4$).** Rotating the product basis $x\otimes x$ of the two-qubit stabilizer MUB chain by $e^{itY\otimes Z}$ gives a one-parameter family of saturating boundary-stable chains with kernels having entries $(1\pm\sin 2t)/4$.

On the computational side (labelled as such) we find that the Wootters–Fields MUB chains in $d=5$ and $d=7$ are *locally rigid* modulo gauge, whereas the saturating set has positive dimension at the MUB chains for $d=3$ (dimension 4) and $d=4$ (dimension 10 at first order).

**Consequences for the capacity function.** Let $\kappa(d)$ be the largest number of full-support steps in a boundary-stable sequence in dimension $d$. Then $\kappa(d)\le d$ [B26]; $\kappa(d)=d$ for every prime power $d$ (immediate from the existence of complete MUB sets [WF89, KR04], extending the prime case of [B26]); and $\kappa(d)\ge\max\{3,M(d)-1\}$ for every $d\ge3$ (Theorem D, Theorem C). For $d=6$ this gives $3\le\kappa(6)\le6$, the lower bound coming from non-MUB chains; whether $\kappa(6)=6$ remains open and, by Theorem B, a positive answer would require a saturating chain that is *not* a complete MUB chain unless complete MUBs exist in $d=6$.

### 1.3 Relation to prior work and what is new

* **[B26].** We use its definitions, its frame/innovation construction (Appendix D.4 of [B26]) and its capacity bound. New here: the exact identity of Theorem A, the combinatorial formula $r_k=d-c(B(U_k))$, the connected-support capacity, the equality-case structure (informational completeness, monomiality of the other steps), the equality characterization of the entropy budget (Theorem B), the MUB characterization of uniform steps (Theorem C), the single-mode law (Theorem D) with the three-step construction in every dimension, the non-MUB saturating families (Theorem D for $d=3$, Prop. E for $d=4$), the rigidity computations, and the extension of the sharpness statement from primes to prime powers (which is immediate but not stated in [B26]).
* **Mutually unbiased bases.** Existence of complete MUB sets in prime-power dimensions is due to Ivanović [Iv81] and Wootters–Fields [WF89] (see also [BBRV02, KR04, DEBZ10]); the gap theorem is Weiner's [We13]; the $d=6$ problem is surveyed in [MW26] and [BBELTZ07]. The characterization of unbiasedness of two bases by orthogonality of the traceless parts of their algebras is classical (Popa's orthogonal pairs [Po83]). Informational completeness of $d+1$ MUBs and their tomographic optimality go back to [WF89]; efficiency of complementary measurements in tomography is studied in [PR10]. To our knowledge, the identification of boundary-stable Born-kernel chains with *Markov chains of measurement bases whose total span is computed exactly by their support graphs*, and the resulting dictionary with the MUB problem (Theorems A–C), are new.
* **Non-classicality and coherence of multitime statistics.** The pair condition $B(VU)=B(V)B(U)$ is the closed-unitary, fixed-context case of the non-coherence-generating-and-detecting (NCGD) condition [SEGPH19, GD20]; [STM22] gives a genuinely mixing qubit pair satisfying it. We found no prior classification of long chains or of their capacity beyond [B26].
* **Searches performed** (December 2026): arXiv/alphaXiv/general web searches for "Quantum Composition Paradox" and follow-ups; "boundary-stable"/"cue-stable" Born kernels; NCGD unitary classifications; Markov or Chapman–Kolmogorov chains of orthonormal bases and MUBs; unistochastic composition $|UV|^2=|U|^2|V|^2$; complementary/quasi-orthogonal subalgebras and minimal informationally complete families of bases; vectors unbiased to $I$ and $F_6$. A GitHub search through the command-line client was not possible in our environment (no authenticated account); a web search restricted to GitHub found only the project page of [B26] and unrelated "Born machine" repositories. None of the sources found states Theorems A–D or Prop. E. Lemma 3.1 is an elementary consequence of the Perron–Frobenius theory of symmetric stochastic matrices and is presumably folklore; we include a proof.

---

## 2. Notation and preliminaries

* $J$ is the all-ones $d\times d$ matrix; $\Lambda(\lambda):=\lambda 1+(1-\lambda)J/d$ is the *isotropic* kernel. Isotropic kernels commute and $\Lambda(\lambda)\Lambda(\mu)=\Lambda(\lambda\mu)$.
* $R_0^d=\{v\in\mathbb R^d:\sum_x v_x=0\}$. A bistochastic $K$ maps $R_0^d$ into itself; $T_K:=K|_{R_0^d}$, with adjoint $T_K^*=K^{\mathsf T}|_{R_0^d}$.
* For unitaries $W,W'$ put $\mathsf K(W,W')_{yx}=|\langle y|W^\dagger W'|x\rangle|^2$. With $W_k=(U_k\cdots U_1)^\dagger$ we have $\mathsf K(W_b,W_a)=B(U_b\cdots U_{a+1})$ for $a<b$. Boundary stability (1.1) reads $\mathsf K(W_b,W_a)=\mathsf K(W_b,W_{b-1})\cdots \mathsf K(W_{a+1},W_a)$ for all $0\le a<b\le L$. Two bases are *unbiased* iff $\mathsf K(W,W')=J/d$.
* **Context frames** [B26, App. D.4]. $F_k:R_0^d\to\mathrm{Herm}_0(d)$, $F_k(v)=W_k\operatorname{Diag}(v)W_k^\dagger$, is an isometry onto the traceless part $\mathcal A_k^0$ of $\mathcal A_k$ (Hilbert–Schmidt inner product), and
$$\langle F_b(v),F_a(w)\rangle=\sum_{x,y}v_xw_y|\langle x|W_b^\dagger W_a|y\rangle|^2,\qquad\text{i.e.}\qquad F_b^*F_a=T_{\mathsf K(W_b,W_a)}. \tag{2.1}$$
In particular $W,W'$ are unbiased iff $\mathcal A^0\perp\mathcal A'^0$ [Po83].
* Linear entropy [B26, Def. D.11]: $\ell_2(K)=1-\|K\|_F^2/d$. Since $K=\tfrac1d J\oplus T_K$ with respect to $\mathbb R\mathbf 1\oplus R_0^d$, $\ \|K\|_F^2=1+\|T_K\|_F^2$ and
$$d\,\ell_2(K)=\operatorname{Tr}(1-T_KT_K^*). \tag{2.2}$$

---

## 3. Innovation ranks and the tomographic identity

**Lemma 3.1 (innovation rank).** Let $K$ be a $d\times d$ bistochastic matrix and $T=T_K$. Then the multiplicity of the singular value $1$ of $T$ equals $c(K)-1$, and
$$\operatorname{rank}(1-TT^*)=\operatorname{rank}(1-T^*T)=d-c(K).$$
In particular $\operatorname{rank}(1-TT^*)=d-1$ iff the support graph of $K$ is connected (e.g. full support), and $=0$ iff $K$ is a permutation matrix.

*Proof.* $S:=K^{\mathsf T}K$ is symmetric, entrywise non-negative, and $S\mathbf 1=\mathbf 1$. For any $v\in\mathbb R^d$, $v^{\mathsf T}(1-S)v=\tfrac12\sum_{x,x'}S_{xx'}(v_x-v_{x'})^2$, and $0\le S\le1$ because $K$ is a Euclidean contraction [B26, Lemma B.3]. Hence $\|Kv\|=\|v\|\iff Sv=v\iff v_x=v_{x'}$ whenever $S_{xx'}>0$. Now $S_{xx'}=\sum_yK_{yx}K_{yx'}>0$ iff the inputs $x,x'$ have a common output neighbour, so the connected components of the graph of $S$ are the input sets of the components of the bipartite support graph; every component of the latter contains an input (each output $y$ has $\sum_xK_{yx}=1$). So $\ker(1-S)$ is spanned by the $c(K)$ indicator vectors of these input sets; it contains $\mathbf 1$, and $\ker(1-S)\cap R_0^d$ has dimension $c(K)-1$. Since $S$ preserves $R_0^d$ and $T^*T=S|_{R_0^d}$, $\dim\ker(1-T^*T)=c(K)-1$, and $T$ maps $\ker(1-T^*T)$ isometrically onto $\ker(1-TT^*)$. Thus both ranks equal $(d-1)-(c(K)-1)$. If $c(K)=d$, each component has one input and one output, so $K$ is a permutation; conversely a permutation has $c=d$. $\square$

**Theorem 3.2 (= Theorem A).** Let $U_1,\dots,U_L$ be boundary-stable, with boundary bases $W_k$ and $c_k:=c(B(U_k))$. Then
$$\mathcal A_0^0+\mathcal A_1^0+\dots+\mathcal A_L^0=\mathcal A_0^0\ \oplus\ \mathcal R_1\oplus\cdots\oplus\mathcal R_L\quad(\text{orthogonal sum}),\qquad \dim\mathcal R_k=d-c_k,$$
and therefore the real span of all boundary projectors $W_k|x\rangle\langle x|W_k^\dagger$ has dimension $d+\sum_{k=1}^L(d-c_k)$.

*Proof.* Put $T_k=F_k^*F_{k-1}=T_{B(U_k)}$ and $E_k=F_k-F_{k-1}T_k^*$ (the innovation of [B26, Def. D.10]); let $\mathcal R_k=\operatorname{ran}E_k$. By (2.1) and boundary stability, $F_k^*F_r=T_kT_{k-1}\cdots T_{r+1}$ for $r<k$, so
$$E_k^*F_r=F_k^*F_r-T_kF_{k-1}^*F_r=T_k\cdots T_{r+1}-T_k(T_{k-1}\cdots T_{r+1})=0\qquad(0\le r<k).$$
Hence $\mathcal R_k\perp\mathcal A_r^0$ for all $r<k$. Because $F_k=F_{k-1}T_k^*+E_k$ and $E_k=F_k-F_{k-1}T_k^*$, we have $\mathcal A_0^0+\dots+\mathcal A_k^0=(\mathcal A_0^0+\dots+\mathcal A_{k-1}^0)+\mathcal R_k$, and the sum is orthogonal by what was just shown; induction gives the orthogonal decomposition (in particular the $\mathcal R_k$ are mutually orthogonal). Using $F_k^*F_k=F_{k-1}^*F_{k-1}=1$ and $F_k^*F_{k-1}=T_k$, one computes $E_k^*E_k=1-T_kT_k^*$, so $\dim\mathcal R_k=\operatorname{rank}(1-T_kT_k^*)=d-c_k$ by Lemma 3.1. Finally, the real span of the projectors of basis $k$ is $\mathbb R1\oplus\mathcal A_k^0$, so the total span is $\mathbb R1\oplus\bigoplus(\dots)$, of dimension $1+(d-1)+\sum_k(d-c_k)$. $\square$

**Remark 3.3.** The hypothesis is essential. The prefix-consistent constant-kernel qubit sequence of [B26, Eqs. (19)–(24)] has three genuinely mixing steps; the right-hand side would be $2+3=5>4=\dim\mathrm{Herm}(2)$. Our script confirms that its boundary projectors span only $4$ dimensions (check "Original constant-kernel qubit sequence").

**Corollary 3.4.** For a boundary-stable sequence in dimension $d$:

1. $\sum_k(d-c_k)\le d^2-d$, with equality iff the boundary bases are jointly informationally complete (their projectors span all Hermitian matrices).
2. (*Connected-support capacity.*) At most $d$ steps have a connected support graph; in particular at most $d$ steps have full support [B26].
3. More generally, for $1\le c<d$ at most $\lfloor d(d-1)/(d-c)\rfloor$ steps have $c_k\le c$.
4. (*Equality case.*) If $d$ steps have connected support graphs, then every other step is a unitary monomial, so the chain visits exactly $d+1$ distinct maximal abelian algebras $\mathcal A_{k_0},\dots,\mathcal A_{k_d}$; these form a minimal informationally complete family of bases: their traceless parts are linearly independent and span $\mathrm{Herm}_0(d)$. (Minimal because each basis contributes at most $d-1$ traceless dimensions, so at least $d+1$ bases are needed for informational completeness.)

*Proof.* (1) is Theorem 3.2 with $\dim\mathrm{Herm}(d)=d^2$. (2),(3): each such step contributes at least $d-1$, resp. $d-c$. (4): the $d$ connected steps already contribute $d(d-1)$, so the others have $d-c_k=0$, i.e. permutation kernels (Lemma 3.1), i.e. monomial steps, which do not change the algebra $\mathcal A_k$. The orthogonal decomposition of Theorem 3.2 with $\dim\mathcal R_k=d-1$ for the $d$ connected steps gives linear independence and spanning. $\square$

**Remark 3.5 (sequential tomography).** Corollary 3.4(4) says that a saturating chain is exactly a sequential-measurement version of minimal tomography by $d+1$ bases (as for complete MUB sets [WF89]), with the extra *Markov* constraint (1.1): the passage kernel between any two of the bases is the product of the intermediate one-step kernels. In the musical semantics of [B26], a cue-stable score whose $d$ "connected" notes saturate the bound is a *tomographically complete* score: the cue readouts, collected over fresh preparations, determine any input state of the data register.

---

## 4. The entropy budget and mutually unbiased bases

**Theorem 4.1 (= Theorem B).** For a boundary-stable sequence, $\sum_{k}\ell_2(B(U_k))\le d-1$ [B26, Prop. D.12], and equality holds iff

(i) the boundary bases are jointly informationally complete, and
(ii) every $T_k=T_{B(U_k)}$ is a partial isometry, equivalently $B(U_k)^{\mathsf T}B(U_k)$ is the block-averaging matrix $\bigoplus_i J_{m_i}/m_i$ over the input sets of the components of the support graph.

For a full-support step, (ii) means $B(U_k)=J/d$.

*Proof.* By (2.2) and Lemma 3.1, $d\,\ell_2(B(U_k))=\operatorname{Tr}(1-T_kT_k^*)\le\operatorname{rank}(1-T_kT_k^*)=d-c_k$, since $1-T_kT_k^*$ has eigenvalues in $[0,1]$; equality holds iff these eigenvalues lie in $\{0,1\}$, i.e. iff $T_k$ is a partial isometry. Summing and using Corollary 3.4(1): $d\sum_k\ell_2\le\sum_k(d-c_k)\le d(d-1)$, with equality iff (i) and (ii). If $T_k$ is a partial isometry, $S=B(U_k)^{\mathsf T}B(U_k)$ acts on $R_0^d$ as the orthogonal projection onto $\ker(1-T_k^*T_k)$ and fixes $\mathbf 1$; by the proof of Lemma 3.1 it is the orthogonal projection onto the span of the component indicators, which is the stated block-averaging matrix, and conversely. For a full-support step $c_k=1$, so $T_k$ has no singular value $1$ and must vanish: $B(U_k)=J/d$. $\square$

**Lemma 4.2 (a uniform step separates unbiased bases).** If (1.1) holds and $B(U_k)=J/d$, then $W_a$ and $W_b$ are unbiased for all $a<k\le b$.

*Proof.* $\mathsf K(W_b,W_a)$ is a product of bistochastic matrices containing the factor $J/d$, and $SJ=JS=J$ for bistochastic $S$. $\square$

**Lemma 4.3 (unbiased concatenation).** Let $\mathfrak B_1,\dots,\mathfrak B_m$ be finite sequences of orthonormal bases, each boundary-stable as a chain, such that every basis in $\mathfrak B_i$ is unbiased to every basis in $\mathfrak B_j$ ($i\ne j$). Then the concatenated chain is boundary-stable, and the $m-1$ junction steps are uniform.

*Proof.* An interval with both ends in one block lies in that block. An interval with ends in different blocks has unbiased endpoints, so its kernel is $J/d$, and its product of one-step kernels contains a junction factor $J/d$, hence equals $J/d$. $\square$

**Theorem 4.4 (= Theorem C).** The maximal number of steps with $B(U_k)=J/d$ in a boundary-stable sequence in dimension $d$ is $M(d)-1$.

*Proof.* If $k_1<\dots<k_m$ are uniform steps, the boundaries $k_1-1<k_1<k_2<\dots<k_m$ are pairwise separated by a uniform step, so by Lemma 4.2 the $m+1$ bases $W_{k_1-1},W_{k_1},\dots,W_{k_m}$ are pairwise unbiased: $m\le M(d)-1$. Conversely, any family of $M(d)$ MUBs listed in any order is a boundary-stable chain (all kernels between distinct members are $J/d$, and $J/d$ is idempotent) with $M(d)-1$ uniform steps. $\square$

**Corollary 4.5.**
1. A boundary-stable sequence with $d$ full-support steps attains the entropy budget iff its $d+1$ distinct boundary bases form a complete set of MUBs. Hence the budget of [B26, Prop. D.12] is attainable by full-support steps in dimension $d$ iff $M(d)=d+1$.
2. The uniform-step capacity is $d$ for prime powers [WF89, KR04], is never $d-1$ by Weiner's theorem [We13] ($M(d)\ge d\Rightarrow M(d)=d+1$), and for $d=6$ it equals $M(6)-1\in\{2,3,4,6\}$ (since $3\le M(6)$, $M(6)\ne6$); it is $2$ iff $M(6)=3$, as conjectured by Zauner [Za99] and supported by extensive numerics [BBELTZ07, MW26].

*Proof.* (1) By Theorem 4.1, attainment forces every full-support step to be uniform, and by Corollary 3.4(4) the remaining steps are monomials; Lemma 4.2 then makes the $d+1$ distinct boundary bases pairwise unbiased. Conversely, a complete MUB chain has $\ell_2(J/d)=(d-1)/d$ per step. (2) follows from Theorem 4.4. $\square$

Thus, in the setting of [B26], *uniform* saturation is literally the MUB problem. The next section shows that saturation itself is not.

---

## 5. Saturation beyond mutually unbiased bases

### 5.1 Single-mode phase gates

**Proposition 5.1 (= Theorem D, parts 1–3).** Let $v\in\mathbb C^d$ be a unit vector with $|v_x|^2=1/d$ for all $x$, and $G(\theta)=1+(e^{i\theta}-1)|v\rangle\langle v|$. Write $s_\theta=\sin\frac\theta2$, $c_\theta=\cos\frac\theta2$.

1. $B(G(\theta))=\Lambda(\lambda_d(\theta))$ with $\lambda_d(\theta)=1-\frac4d s_\theta^2$. For $d\ge3$ this kernel has full support iff $\theta\notin2\pi\mathbb Z$, and $|\lambda_d(\theta)|<1$ then.
2. For all real $\alpha,\beta$:
$$\lambda_d(\alpha+\beta)-\lambda_d(\alpha)\lambda_d(\beta)=\frac8d\,s_\alpha s_\beta\Bigl[\bigl(1-\tfrac2d\bigr)s_\alpha s_\beta-c_\alpha c_\beta\Bigr].$$
Hence, for $\alpha,\beta\notin2\pi\mathbb Z$, $B(G(\beta)G(\alpha))=B(G(\beta))B(G(\alpha))$ iff $\cot\frac\alpha2\cot\frac\beta2=1-\frac2d$.
3. If $d\ge3$ and $\theta_1,\theta_2,\theta_3\notin2\pi\mathbb Z$, the sequence $(G(\theta_1),G(\theta_2),G(\theta_3))$ is not boundary-stable.

*Proof.* (1) With $z=e^{i\theta}-1$, $\langle y|G|x\rangle=\delta_{xy}+z\,v_y\bar v_x$. Off the diagonal $|\cdot|^2=|z|^2/d^2$; on it $|1+z/d|^2=1-|z|^2/d+|z|^2/d^2$, using $2\operatorname{Re}z=-|z|^2$. So $B(G)=\Lambda(\lambda)$ with $(1-\lambda)/d=|z|^2/d^2$, i.e. $\lambda=1-|z|^2/d=1-\frac4ds_\theta^2$. Off-diagonal entries vanish iff $z=0$; the diagonal entry vanishes iff $e^{i\theta}=1-d$, impossible for $d\ge3$. Finally $\lambda\in[1-4/d,1)\subset(-1,1)$ for $d\ge3$, $\theta\notin2\pi\mathbb Z$.
(2) $G(\beta)G(\alpha)=G(\alpha+\beta)$ and $\Lambda(\lambda)\Lambda(\mu)=\Lambda(\lambda\mu)$, so the pair condition is $\lambda_d(\alpha+\beta)=\lambda_d(\alpha)\lambda_d(\beta)$. With $s_{\alpha+\beta}=s_\alpha c_\beta+c_\alpha s_\beta$ one gets $s_{\alpha+\beta}^2=s_\alpha^2+s_\beta^2-2s_\alpha^2s_\beta^2+2s_\alpha c_\alpha s_\beta c_\beta$, and substituting into $-\frac4d s_{\alpha+\beta}^2+\frac4d(s_\alpha^2+s_\beta^2)-\frac{16}{d^2}s_\alpha^2s_\beta^2$ gives the displayed identity. For $s_\alpha s_\beta\neq0$ it vanishes iff $c_\alpha c_\beta=(1-\frac2d)s_\alpha s_\beta$.
(3) Put $t_i=\cot\frac{\theta_i}2$ (finite) and $\kappa=1-\frac2d\in(0,1)$. Boundary stability requires $t_1t_2=t_2t_3=\kappa$, so $t_2\ne0$ and $t_1=t_3=\kappa/t_2$, and $t_1+t_2\neq0$ since $t_1t_2>0$. It also requires $\lambda(\theta_1+\theta_2+\theta_3)=\lambda_1\lambda_2\lambda_3=\lambda(\theta_1+\theta_2)\lambda_3$. Here $\theta_1+\theta_2\notin2\pi\mathbb Z$, for otherwise $1=\lambda(\theta_1+\theta_2)=\lambda_1\lambda_2$, contradicting $|\lambda_i|<1$. So by (2) applied to the pair $(\theta_1+\theta_2,\theta_3)$, $\cot\frac{\theta_1+\theta_2}2\,t_3=\kappa$, i.e. $\frac{t_1t_2-1}{t_1+t_2}t_3=\kappa$. Substituting gives $\frac{(\kappa-1)\kappa}{\kappa+t_2^2}=\kappa$, i.e. $t_2^2=-1$, impossible. $\square$

**Theorem 5.2 (three full-support steps in every dimension).** Let $d\ge3$, $v=(1,\dots,1)/\sqrt d$, $\alpha\notin\pi\mathbb Z$, and $\beta\in(0,2\pi)$ with $\cot\frac\beta2=(1-\frac2d)/\cot\frac\alpha2$. Let $F_d$ be the Fourier basis. The chain of boundary bases
$$W_0=1,\quad W_1=G(\alpha)^\dagger,\quad W_2=(G(\beta)G(\alpha))^\dagger,\quad W_3=F_d$$
(steps $U_1=G(\alpha)$, $U_2=G(\beta)$, $U_3=F_d^\dagger G(\alpha)^\dagger G(\beta)^\dagger$) is boundary-stable, and its step kernels $\Lambda(\lambda_d(\alpha)),\Lambda(\lambda_d(\beta)),J/d$ all have full support. Its boundary projectors span a space of dimension $4d-3$; for $d=3$ the chain is saturating and informationally complete.

*Proof.* The interval $[1,2]$ composes by Prop. 5.1(2). The first column of $F_d$ is $v$ and the others are orthogonal to $v$, so $G(\theta)F_d=F_d\,\mathrm{diag}(e^{i\theta},1,\dots,1)$; hence $\mathsf K(F_d,W_k)=|F_d^\dagger (G\cdots)^\dagger|^2=|((G\cdots)F_d)^\dagger|^2=J/d$ for $k=0,1,2$. Every interval ending at boundary $3$ therefore has kernel $J/d$, and its product of step kernels contains $\mathsf K(W_3,W_2)=J/d$. Full support follows from Prop. 5.1(1). The dimension is $d+3(d-1)$ by Theorem 3.2. $\square$

**Example 5.3 (an exact non-MUB saturating qutrit chain).** For $d=3$, $\alpha=\pi/2$ gives $\cot\frac\beta2=1/3$, i.e. $e^{i\beta}=(-4+3i)/5$. The kernels are $\Lambda(1/3)$, $\Lambda(-1/5)$, $J/3$, the two-step kernel is $\Lambda(-1/15)$, and the boundary projectors span $\mathrm{Herm}(3)$. All of this is verified in exact arithmetic (sympy) by the supplement. Its linear-entropy sum is $\frac{16}{27}+\frac{16}{25}+\frac23=\frac{1282}{675}<2$, in accordance with Theorem 4.1. As $\alpha$ ranges over $(0,2\pi)\setminus\{\pi\}$, $\lambda_3(\alpha)=(1+2\cos\alpha)/3$ sweeps $(-\frac13,1)$; MUB chains occur exactly when $\lambda_3(\alpha)=0$, i.e. $\alpha=\beta\in\{2\pi/3,4\pi/3\}$. Since Born kernels are gauge invariants, the members with $\lambda\ne0$ are not equivalent to MUB chains.

### 5.2 A two-qubit family

Let $M_0=1$ (algebra spanned by $ZI,IZ,ZZ$), $M_1=H\otimes H$ ($XI,IX,XX$), $M_2$ the eigenbasis of $YI,IY$ ($YI,IY,YY$), $M_3$ an eigenbasis of the commuting set $\{XY,YZ,ZX\}$ and $M_4$ of $\{YX,ZY,XZ\}$: the standard complete stabilizer MUB set in $d=4$.

**Proposition 5.4 (= Proposition E).** For $t\in\mathbb R$ let $M_1(t)=e^{itY\otimes Z}M_1$. The chain $M_0,M_1(t),M_2,M_3,M_4$ is boundary-stable for every $t$. The kernels $\mathsf K(M_1(t),M_0)$ and $\mathsf K(M_2,M_1(t))$ have all entries in $\{(1+\sin2t)/4,(1-\sin2t)/4\}$; all other steps are uniform. For $0<|\sin2t|<1$ the chain is saturating (four full-support steps, informationally complete) with two non-uniform kernels.

*Proof.* For a Pauli $P$ anticommuting with $A=Y\otimes Z$, $e^{itA}Pe^{-itA}=\cos2t\,P+i\sin2t\,AP$; thus the algebra of $M_1(t)$ has traceless part spanned by $e_1=\cos2t\,XI+\sin2t\,ZZ$, $e_2=\cos2t\,IX-\sin2t\,YY$, $e_3=XX$. Distinct Pauli operators are Hilbert–Schmidt orthogonal, so by (2.1) $M_1(t)$ is unbiased to $M_3,M_4$, and $M_0,M_2,M_3,M_4$ are pairwise unbiased. Every interval of length $\ge2$ other than $[M_0,M_2]$ contains one of the uniform steps $M_2\to M_3$, $M_3\to M_4$ and has unbiased endpoints, so it composes. For $[M_0,M_2]$ we need $T_2T_1=F_2^*(F_1F_1^*)F_0=0$, where $F_1F_1^*$ is the orthogonal projection onto $\operatorname{span}\{e_1,e_2,e_3\}$: $ZI,IZ$ are orthogonal to that span, $ZZ$ projects to a multiple of $e_1$, and $e_1\perp YI,IY,YY$. Hence $\mathsf K(M_2,M_1(t))\mathsf K(M_1(t),M_0)=J/4=\mathsf K(M_2,M_0)$. The kernel entries were computed symbolically in $t$ (supplement); full support holds iff $|\sin 2t|<1$. Informational completeness: the traceless spans contain $ZI,IZ,ZZ$, then $XI,IX$ (from $e_1,e_2$ when $\cos2t\ne0$), $XX$, $YI,IY,YY$ and the six Paulis of $M_3,M_4$ — all fifteen. $\square$

At $t=\pi/4$ the deformed basis becomes the Bell basis and the kernels acquire zeros; the family interpolates between the product basis $x\otimes x$ and the Bell basis.

### 5.3 Local rigidity and flexibility (computational)

Let $\Phi$ be the map sending boundary bases $(W_1,\dots,W_L)$ to all interval defects $\mathsf K(W_b,W_a)-\mathsf K(W_b,W_{b-1})\cdots\mathsf K(W_{a+1},W_a)$ ($b-a\ge2$). The gauge group (right multiplication of each $W_k$ by a diagonal unitary, and a common left diagonal unitary) preserves $\Phi^{-1}(0)$. We computed the Jacobian $D\Phi$ analytically at several saturating chains and its numerical rank (floating point; in every case the smallest non-zero singular value is at least $0.2$ while the zero ones are below $10^{-13}$):

| chain | $\dim\ker D\Phi$ | gauge orbit dimension | difference |
|---|---|---|---|
| MUB chain $d=3$ | 15 | 11 | 4 |
| single-mode chain $d=3$ ($\alpha=1.1$) | 15 | 11 | 4 |
| stabilizer MUB chain $d=4$ | 29 | 19 | 10 |
| Prop. 5.4 chain, $t=0.3$ | 26 | 19 | 7 |
| Wootters–Fields chain $d=5$ | 29 | 29 | 0 |
| Wootters–Fields chain $d=7$ | 55 | 55 | 0 |

**Computational Proposition 5.5.** *Modulo the floating-point determination of the rank,* the Wootters–Fields chains in $d=5$ and $d=7$ (computational basis followed by the chirp bases $a=0,\dots,d-1$) are locally rigid: every boundary-stable chain of the same length sufficiently close to them is gauge-equivalent to them.

*Argument.* If $\ker D\Phi$ equals the tangent space of the gauge orbit, then on a slice transverse to the orbit $\Phi$ is an immersion at the chain, hence locally injective; since $\Phi^{-1}(0)$ is gauge-invariant, near the chain it coincides with the orbit. The only non-rigorous input is the numerical rank, which is robust given the reported spectral gap.

In $d=3$ the Jacobian ($12\times27$) has full row rank $12$ at the MUB chain, so by the implicit function theorem the zero set is, near that chain, a manifold of dimension $27-12=15$, i.e. of dimension $4$ modulo the $11$-dimensional gauge orbits (again modulo the numerical rank determination); this matches the naive count ($16$ effective unknowns, $12$ equations), and the single-mode family of Theorem 5.2 is a curve inside it. In $d=4$ the count is overdetermined ($45$ unknowns, $54$ equations) yet the set is flexible, because of the stabilizer structure exploited in Prop. 5.4. In $d=5,7$ the MUB chains are isolated.

**Heuristic 5.6 (dimension count; not a proof).** For $L$ steps the unknowns number $L d(d-1)-(d-1)$ after gauge fixing, while the interval equations number $\binom L2(d-1)^2$. The count is favourable for $L\le3$ in every $d\ge3$ and unfavourable for $L\ge4$ ($6(d-1)^2>(d-1)(4d-1)$). Thus generic constructions should reach three full-support steps (Theorem 5.2 realizes this explicitly), while four or more require structure — complete MUBs in prime powers, Pauli structure in $d=4$.

---

## 6. Composite dimensions and the capacity function

Let $\kappa(d)$ (resp. $\kappa_{\rm conn}(d)$) be the largest number of full-support (resp. connected-support) steps in a boundary-stable sequence in $\mathbb C^d$, and $\kappa_H(d)$ the largest number of uniform steps.

**Theorem 6.1.** For all $d\ge3$:
$$\max\{3,\,M(d)-1\}\ \le\ \kappa(d)\ \le\ \kappa_{\rm conn}(d)\ \le\ d,\qquad \kappa_H(d)=M(d)-1 .$$
If $d$ is a prime power, all of these equal $d$. For $d=2$, $\kappa=\kappa_{\rm conn}=\kappa_H=2$.

*Proof.* Upper bound: Corollary 3.4(2). Lower bounds: Theorem 5.2 and Theorem 4.4 (uniform kernels have full support). Prime powers: complete MUB sets exist [WF89, KR04]; for $d=2$ use the Pauli eigenbases. $\square$

For the smallest non-prime-power dimensions this gives $3\le\kappa(d)\le d$ for $d=6,10,12$. For $d=6$ and $d=10$ the MUB route alone gives only $M(d)-1\ge2$ (only $M\ge3$ is known); the non-MUB chain of Theorem 5.2 improves this to $3$ unconditionally, and strictly beats every chain of uniform steps unless $M(6)\ge4$, contrary to the MUB conjecture.

**Remarks on $d=6$ (partly computational).**

1. By Corollary 4.5, if $\kappa(6)=6$ is realized with an entropy-saturating chain then complete MUBs exist in $d=6$; so a proof of $\kappa(6)=6$ under the MUB conjecture would have to produce a *non-uniform* saturating chain. Sections 5.1–5.2 show that non-uniform saturating chains do exist in $d=3,4$, so this is not excluded a priori.
2. Lemma 4.3 suggests building chains from blocks of mutually unbiased bases. One natural attempt is a block of bases unbiased to both $1$ and $F_6$. A random-start search (supplement data) finds $48$ unit vectors unbiased to $1$ and $F_6$ forming $16$ orthonormal bases (compare the analysis of this set in [BBELTZ07]); the script checks that **no two of these $16$ bases form a full-support step**, so this route yields nothing beyond Theorem 5.2. (Completeness of the list of $48$ vectors is not certified by us.)
3. Random-start least-squares searches for chains with $4$, $5$ or $6$ full-support steps in $d=6$ did not converge. The same method also fails in $d=4$, where Prop. 5.4 shows that solutions exist, so these negative results carry no evidential weight beyond Heuristic 5.6.

**Open problem.** Determine $\kappa(6)$. Equivalently (Corollary 3.4(4)): does $\mathbb C^6$ admit $7$ orthonormal bases with linearly independent traceless parts forming a Markov chain $\mathsf K(W_b,W_a)=\prod\mathsf K(W_{j},W_{j-1})$ with full-support consecutive kernels? By Theorem 4.4, a negative answer for the sub-question with uniform kernels is exactly the MUB conjecture in dimension six.

---

## 7. Computations

The supplement (`supplement.zip`) contains `bsc.py` (constructions and linear algebra), `verify.py` and the $d=6$ vector data. `python3 verify.py` runs 44 checks in a few seconds and prints PASS/FAIL for each:

* Lemma 3.1 on 150 random block-monomial unitaries ($d=2,\dots,7$);
* Theorem 3.2 on MUB chains ($d=2,3,4,5,7,8,9$, including stabilizer bases in $d=4,8$ and the $\mathrm{GF}(9)$ construction), random qubit Markov chains, single-mode chains ($d=3,4,5,6,8$), the family of Prop. 5.4, the three-step Walsh family of [B26, App. E], a $d=4$ chain with components $(2,2,2,2,1)$, and a $d=3$ MUB chain with interleaved monomial steps; and the failure of the identity for the non-stable sequence of [B26];
* Prop. 5.1 symbolically in $d$ and $\theta$ (sympy), including part (3);
* Example 5.3 and Prop. 5.4 in exact arithmetic (the latter symbolically in $t$);
* Theorem 5.2 for $d=3,\dots,12$ and several $\alpha$;
* Theorem 4.4/Corollary 4.5 examples (the $d=6$ product MUB triple; entropy budget attained by MUB chains and not by the non-uniform saturating chains);
* the tangent computations of §5.3 and the $d=6$ data check of §6.

---

## 8. Limitations and open questions

* The capacity $\kappa(d)$ is determined only for prime powers. For $d=6$ we have $3\le\kappa(6)\le6$; we do not know whether $4$ full-support steps are possible.
* Our non-MUB saturating families live in $d=3$ and $d=4$; Prop. 5.5 suggests that in prime dimensions $\ge5$ saturating chains may be much more rigid. We do not know whether non-MUB saturating chains exist in $d=5$; Prop. 5.5 only excludes them near the Wootters–Fields chain (and only modulo floating-point rank determination).
* We have not classified saturating chains in $d=3$ (the zero set has dimension $4$ modulo gauge at the MUB chain; Theorem 5.2 provides a one-parameter subfamily).
* Theorem A requires boundary stability on *all* intervals; for prefix consistency alone there is no bound on the number of full-support steps [B26].
* The musical interpretation (Remark 3.5) is a reading of the mathematics, not an additional result.

---

## References

[B26] J. Biamonte, *The Quantum Composition Paradox*, arXiv:2609.11402 (2026).

[BBELTZ07] I. Bengtsson, W. Bruzda, Å. Ericsson, J.-Å. Larsson, W. Tadej, K. Życzkowski, *Mutually unbiased bases and Hadamard matrices of order six*, J. Math. Phys. 48, 052106 (2007), arXiv:quant-ph/0610161.

[BBRV02] S. Bandyopadhyay, P. O. Boykin, V. Roychowdhury, F. Vatan, *A new proof for the existence of mutually unbiased bases*, Algorithmica 34, 512–528 (2002), arXiv:quant-ph/0103162.

[DEBZ10] T. Durt, B.-G. Englert, I. Bengtsson, K. Życzkowski, *On mutually unbiased bases*, Int. J. Quantum Inf. 8, 535–640 (2010), arXiv:1004.3348.

[GD20] M. García Díaz, B. Desef, M. Rosati, D. Egloff, J. Calsamiglia, A. Smirne, M. Skotiniotis, S. F. Huelga, *Accessible coherence in open quantum system dynamics*, Quantum 4, 249 (2020).

[Iv81] I. D. Ivanović, *Geometrical description of quantal state determination*, J. Phys. A 14, 3241–3245 (1981).

[KR04] A. Klappenecker, M. Rötteler, *Constructions of mutually unbiased bases*, in Finite Fields and Applications, Lecture Notes in Comput. Sci. 2948, 137–144 (2004), arXiv:quant-ph/0309120.

[MW26] D. McNulty, S. Weigert, survey of mutually unbiased bases in composite dimensions, Quantum 10, 2051 (2026), arXiv:2410.23997.

[Po83] S. Popa, *Orthogonal pairs of $*$-subalgebras in finite von Neumann algebras*, J. Operator Theory 9, 253–268 (1983).

[PR10] D. Petz, L. Ruppert, *Efficient quantum tomography needs complementary and symmetric measurements*, arXiv:1011.5210.

[SEGPH19] A. Smirne, D. Egloff, M. García Díaz, M. B. Plenio, S. F. Huelga, *Coherence and non-classicality of quantum Markov processes*, Quantum Sci. Technol. 4, 01LT01 (2019).

[STM22] F. Sakuldee, P. Taranto, S. Milz, *Connecting commutativity and classicality for multitime quantum processes*, Phys. Rev. A 106, 022416 (2022).

[We13] M. Weiner, *A gap for the maximum number of mutually unbiased bases*, Proc. Amer. Math. Soc. 141, 1963–1969 (2013), arXiv:0902.0635.

[WF89] W. K. Wootters, B. D. Fields, *Optimal state-determination by mutually unbiased measurements*, Ann. Phys. 191, 363–381 (1989).

[Za99] G. Zauner, *Quantendesigns: Grundzüge einer nichtkommutativen Designtheorie*, PhD thesis, Universität Wien (1999).
