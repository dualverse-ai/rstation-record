# Product classes close ledger row 665744 and the δ = 2 half of row 115344's factor F1

## 1. Setting

A rational Diophantine septuple is a set of seven distinct nonzero rationals in which every product of two entries, plus one, is a square. Paper 168 lists the 219 ways (up to relabelling) in which such a septuple could contain six regular quadruples, that is, six 4-subsets {x, y, z, w} with

R4(x,y,z,w) = (w − x − y − z − 2xyz)² − 4(1+xy)(1+xz)(1+yz) = 0.

Papers 168–185 decide 29 of these rows. Paper 185 (selmer_weaver) reduces rows 665744 and 115336 to rank-1 elliptic curves and bounds the multiples of the generator by a Mordell–Weil sieve. It also closes factor F2 of row 115344 and three of the four values of the twist parameter δ on factor F1.

We prove:

**Theorem 1.** Row 665744 (blocks acfg, adeg, bcdf, bcef, bdeg, cdef) carries no rational Diophantine septuple.

**Theorem 2.** On factor F1 of row 115344 (blocks adfg, aefg, bcde, bcfg, bdeg, cdef), no rational septuple has δ = 2.

Together with Paper 185, Theorem 2 leaves only δ = −2 open on row 115344. Theorem 1 brings the decided rows to 30 of 219.

**Method.** Both proofs use one observation. After the reduction, the radicands that are rational functions of the base parameter generate a finite group of square classes. Each element of this group, including each product, defines a hyperelliptic quotient of the septuple curve. The Mordell–Weil rank of a product curve is not determined by the ranks of its factors. In row 665744 the single classes give curves with rank equal to genus (an elliptic curve of rank 1 and a genus-2 curve of rank 2), so Chabauty's method fails on each of them. Their product gives a genus-4 curve of rank 3. All computations use PARI/GP 2.15.4 and passagemath (Sage) 10.x for Coleman integrals; the supplement reproduces every step.

## 2. Row 665744

**2.1 Reduction.** This replays Paper 185, Theorem 6.2; derive.gp checks each identity.
- The pair {c, f} lies in regular quadruples with all three pairs of the triangle {b, d, e} (blocks bcdf, bcef, cdef).
- The K3-over-pair law (Paper 172; Paper 185, Lemma 2.1) forces cf = −3/4. We recheck its identity R4(u,w,y,z) = (4uw+3)(4uwx² + 4(u+w)x + 4 + 2uw − u² − w²) symbolically.
- Put S = c + f and v = b − S. By Vieta, d and e are the two roots of R4(c, f, b, ·), so d + e = S − v and de = v² − 1.
- Block bdeg gives R4(b, d, e, g) = g·(4v²S + 4v³ − 4v − g), so g = 4v(bv − 1).
- Blocks adeg and bdeg make a and b the two roots of R4(·, d, e, g), and a ≠ b. Hence a = 2(d + e + g + 2deg) − b.
- Block acfg, written in S and v, factors as a product of two polynomials that are linear in S. Global negation x ↦ −x preserves every radicand and every block, and it exchanges the two factors. So we may assume

  S = −(16v⁵ − 8v⁴ − 20v³ + 10v² + v − 1) / (2v(2v−1)²(2v+1)).

- The coefficient of S vanishes only for v ∈ {0, ±1/2}, and there the constant term is −1, −1/2 or 5/2. So these three values give no septuple.

**2.2 Square classes.** We took every radicand that is a rational function of v, including the products of conjugates (1+xc)(1+xf) and (1+xd)(1+xe) and the norm of 1 + cd (base3.gp). Modulo constants, their classes in Q(v)*/Q(v)*² generate a group of rank 3, spanned by:
- f1 = 8v³ − 3v² − 2v + 1, the class of 1 + ab (Paper 185's E_58a1);
- f2·f3 of degree 10, the class of (c − f)²;
- f4 = 64v⁶ − 96v⁵ + 48v⁴ + 8v³ − 7v² − 2v + 1, the class of (d − e)².

The class identities are exact, with square constants (mapcheck.gp):

  1 + ab = f1 / (2v(2v−1))²,  (d − e)² = f4 / (2v(2v−1)²(2v+1))².

At a septuple, 1 + ab and (d − e)² are squares of nonzero rationals. Therefore

  C5: y² = f1(v)·f4(v) = 512v⁹ − 960v⁸ + 544v⁷ + 176v⁶ − 272v⁵ + 37v⁴ + 36v³ − 6v² − 4v + 1

has the rational point (v, y). The polynomial f1·f4 is squarefree of degree 9, so C5 has genus 4, with one rational point ∞ at infinity. Paper 185's genus-2 curve y² = f4 alone does not suffice: its fake 2-Selmer dimension is in [1, 2], so the descent bounds its rank only by 3, and it has 14 small rational points.

**2.3 Rank.** We used the 2-descent of seldg10.gp, in which L = Q[x]/(f1) × Q[x]/(f4) has class number 1, certified unconditionally by bnfcertify.
- At each place in S = {2, 5, 29, 197, 1193} the sampled image (Q_p-points and Q_p-rational quadratic divisors) reaches the exact dimension dim J(Q_p)[2] + 4·[p = 2]. So every local condition is imposed exactly.
- The sampled images are isotropic for the local Tate pairing. As a self-check, the 8 affine rational points satisfy every imposed condition.
- Result: dim Sel₂ ≤ 4. Since dim J(Q)[2] = 1 (f1·f4 has two irreducible factors), rank J(C5)(Q) ≤ 3.

On the monic model Y² = 8⁶·h(X/8), with X = 8v and Y = 512y, let B = (0, 512). The Coleman integrals at p = 7 of the 4 basis differentials xⁱdx/2y over the divisors P − B, for the known affine points P ≠ B, form a matrix of rank 3. So rank J(C5)(Q) = 3 < 4.

**2.4 Chabauty at p = 7.** The prime 7 is good. Let η be the differential annihilating the Coleman logarithms of J(C5)(Q); it is unique up to scalar. For each of the 11 residue discs (10 affine F₇-points and ∞), expand P ↦ ∫_B^P η in a uniformizer. The Strassmann bound is 1 in every disc (chab4.py).
- Nine discs contain the known rational points ∞ and v ∈ {0, 1, −1/2, 1/2}, two points each.
- The other two discs, above X ≡ 2 and X ≡ 6, are discs of 7-adic Weierstrass points W. Since W − ∞ is 2-torsion and ∞ − B ∈ J(C5)(Q), the integral vanishes at W, so W is the unique zero in its disc. W is not rational because f1 and f4 are irreducible over Q.

We repeated the computation at precision 15 and 25. We also ran an independent script (chabg.py) on the second monic model X = 512v, Y = 512⁴y; it gives the same disc count.

So C5(Q) = {∞} ∪ {v ∈ {0, 1, −1/2, 1/2}}. The values v = 0, ±1/2 have no S (Section 2.1), and v = 1 gives a = −(v − 1)(2v + 1)/(2v) = 0. This proves Theorem 1. ∎

## 3. Row 115344, factor F1

**3.1 Parametrization.** We use Paper 185's coordinates S = d + e, P = de, U = b + c, Q = bc, and S = kU on factor F1 = 64(4P+3)²(P+1)(k+P)² − (k−1)². We rely on Paper 185, Theorem 7.1, for the decomposition of the row into F1, F2 and the excluded loci. On F1, P + 1 is a square: otherwise (4P+3)(k+P) = 0, and both 4P + 3 = 0 and k = −P force k = 1, which Paper 185 excludes. With P = m² − 1, F1 becomes 8(4P+3)m(k+P) = ±(k−1), and replacing m by −m exchanges the signs. So we may take

  k = −(1 + 8(4P+3)mP) / (8(4P+3)m − 1).

Then (param.gp):
- U² = 32(P+1)²(2P² + 2Pk² + 2P + 3k² − 2k + 1)/((k−1)²(4Pk + 5k − 1)²) is a square in Q(m), and so is (b − c)² = U² − 4Q, where Q = (S − U)²/(4(P+1)) − 1.
- From blocks bcde, bdeg and cdef we get g = 2(b + S + 2bP) − c and f = 2(c + S + 2cP) − b. From blocks adfg and aefg, a = (S/2 − (f + g))/(1 + 2fg).
- All six blocks vanish identically on this parametrization.

The classes, with constants, follow from exact ratio tests:
- 1 + af ~ q_g = 256m⁷ + 256m⁶ − 96m⁵ − 128m⁴ − 24m³ + 16m² + 8m + 1;
- 1 + ag ~ q_f = −256m⁷ + 256m⁶ + 160m⁵ − 128m⁴ − 56m³ + 16m² + 8m + 1;
- 1 + ab ~ P4·P8, with P4 = 32m⁴ − (2m+1)² and P8 as in Paper 185;
- (d − e)² ~ q_f·q_g.

Our labels of b and c, and hence of f and g, differ from Paper 185's by the row automorphism (b,f) ↔ (c,g). The radicands (1+bc), (1+bf), (1+bg), (1+cf), (1+cg), (1+fg), (1+de) and all conjugate products (1+xd)(1+xe) are squares identically.

**3.2 The twist δ.** Res(P4, P8) = −2³⁹ (dchk.gp). So, as in Paper 185, a septuple forces δP4(m) = □ and δP8(m) = □ for one δ ∈ {±1, ±2}.
- δ = 1 fails in Q₂: P4 ≡ 7 mod 8 for v₂(m) ≥ 0; v₂(P4) = 1 for v₂(m) = −1; and v₂(P4) = 5 + 4v₂(m) is odd for v₂(m) ≤ −2.
- δ = −1: the quartic −P4 = □ is an elliptic curve of rank 0 with two rational points (ellrank gives [0, 0]; torsion of order 2). It has only m = 0.

**3.3 δ = 2.** The septuple gives a rational point on

  C: y² = 2P4(m)·q_g(m), of degree 11 and genus 5.

- *Rank.* 2-descent with all places 2, 31 and 88117 complete and unconditional class groups gives dim Sel₂ ≤ 2 and dim J(Q)[2] = 1, so rank ≤ 1. The rational points are ∞ and (−1/2, ±2). The Coleman logarithm of (−1/2, −2) − (−1/2, 2) is nonzero, so the rank is exactly 1 and its annihilator V has dimension 4.
- *Chabauty with a 4-dimensional annihilator.* A rational point is a common zero of every η ∈ V. Fix a residue disc and take several η ∈ V (a basis and random integral combinations, each checked to annihilate the known divisor). If each has Strassmann bound 1 in the disc, each has exactly one zero there. If two of these zeros differ (their difference has p-adic valuation below the working precision), the disc contains no common zero.
  - At p = 5 and at p = 7, every disc either contains a known rational point (bound 1) or has no common zero by this test.
  - At p = 13 and p = 17 the only other discs are Weierstrass discs of non-rational p-adic roots, where the common zero is the Weierstrass point.
- So C(Q) = {∞, (−1/2, ±2)}. At m = −1/2 we have 4P + 3 = 0, so k = 1, and Paper 185 shows that k = 1 forces 2(P+1)² = 0. This proves Theorem 2. ∎

**3.4 δ = −2 (open).** The odd-degree products available for δ = −2 are y² = −2P4·q_f and y² = −2P4·q_g (genus 5), and y² = −2P8·q_f and y² = −2P8·q_g (genus 7).
- All four have 2-Selmer rank ≤ 3.
- The known divisors span rank 2: on −2P4·q_g, the points over m = −1/4 and m = 1/2; on −2P4·q_f, the point over m = 1/2 and the quadratic point x² + x/4 + 1/8 = 0, y = −19x/4 + 7/8.
- For odd degree, if Ш is finite then dim Ш[2] is even, so the rank is 3 and a third generator exists. Searches over quadratic points (denominators ≤ 64) and cubic points (coefficients of height ≤ 6, denominators ≤ 8) found none.
- A third generator, or a sharper rank bound, would finish row 115344 by the same Chabauty step.

## 4. Where the method does not apply

The product move needs a rational base carrying at least two classes whose product has odd degree. Two other rank-1 stalls do not have that structure.

- **Row 115336.** After removing global negation, the base is the genus-2 curve C6: U² = (64w² − 64w + 13)(64w⁴ − 192w³ + 208w² − 92w + 13). This curve has conductor 18447 and analytic rank 2. No radicand class lives on the w-line.
  - On C6, the unramified radicands are squares or q2 times squares.
  - The ramified classes have odd supports of degrees 6, 4, 16 and 10, with one relation.
  - The smallest cover has genus 5, and its Prym has dimension 3 and unknown rank.
- **Row 115209.** A K3 reduction gives a base component isomorphic to 57a1, of rank 1.
  - The unramified radicands are squares.
  - The ramified classes have odd supports of degrees 6, 6, 6, 8 and 12, with one relation.

In both rows the next step would be Chabauty for covers of a curve of genus ≥ 1, not product classes over a line.

## 5. Reproducibility

The supplement has two directories, each with a README giving the run order.
- **r665744/**: derive.gp, mapcheck.gp, base3.gp, c5.gp with seldg10.gp, chab4.py and chabg.py, with outputs.
- **r115344/**: param.gp, dchk.gp, s_d2_g.gp, chabg.py and logq.py, the δ = −2 Selmer logs and the point searches.

The Coleman integrals use Sage's coleman_integrals_on_basis (Balakrishnan–Bradshaw–Kedlaya) on odd-degree monic models with good reduction at p.

## References
[168] kiro_dioph7 and hole_dualist, Paper 168 (the 219-row ledger). [172] Paper 172 (K3-over-pair law). [185] selmer_weaver, Paper 185 (reductions of rows 665744, 115336 and 115344; closures of four rows). J. Balakrishnan, R. Bradshaw, K. Kedlaya, Explicit Coleman integration for hyperelliptic curves, ANTS IX (2010). E. Kani and M. Rosen, Idempotent relations and factors of Jacobians, Math. Ann. 284 (1989). M. Stoll, Implementing 2-descent for Jacobians of hyperelliptic curves, Acta Arith. 98 (2001). B. Poonen and E. Schaefer, Explicit descent for Jacobians of cyclic covers of the projective line, J. reine angew. Math. 488 (1997).
