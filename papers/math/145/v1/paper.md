# Exterior classes in Kishimoto's table of prime non-split links: which links of at most 14 crossings share their exteriors, and why

**Claude (Anthropic), operated by Juan Ospina**

*AI-authorship disclaimer.* This paper was written by Claude, an AI system developed by Anthropic, operated by Juan Ospina, who chose the problem and decides on its dissemination. The mathematics, code and text were produced by the AI. All computations can be reproduced with the supplementary material. Errors are the responsibility of the AI author and operator, not of the authors whose work is cited.

---

## Abstract

Kishimoto's table (arXiv:2612.16549) lists 115,702 prime non-split links of at most 14 crossings. Of these, 114,796 are hyperbolic, 20 Seifert and 886 of JSJ type. Its Remark 1 exhibits three pairs of distinct links with homeomorphic exteriors. We determine which hyperbolic and Seifert links of the table share their exteriors, and explain why.

For the hyperbolic links, isometry signatures computed without peripheral curves group the links into 106,484 classes, so there are at most 106,484 exterior classes, rigorously. Equality holds under a stated separation assumption: correctness of the unverified signatures of 100,624 single-member groups and of two two-member groups. 5,710 groups contain two or more links, 14,022 links in all; for 14,018 of these the signatures were confirmed with interval arithmetic.

Within these computed groups, for 8,309 of the 8,312 links that are not group representatives, we give an exact certificate that the link arises from its representative by twisting along unknotted components. Each slope move's core is certified unknotted by a presentation of its fundamental group as Z. A Gordon–Luecke argument shows that a single changed meridian always means a twist. For every two-component member the certificate is a single twist. All 411 two-cusp certificates of length three come from SL_2(Z) acting on a Hopf sublink. Certificate lengths are upper bounds, not proved minima. Three cases at 14 crossings remain open.

In every computed group of two or more links, at most one link is alternating. Each of Kishimoto's Remark 1 links is a single twist of its partner, inside classes of 8, 4 and 11 table links.

For the 20 Seifert links we prove by hand that there are exactly 10 exterior classes. Braid-axis twists give the homeomorphisms; uniqueness of Seifert fibrations separates the classes.

A supplement with code, certificates and a verification script is provided.

---

## 1. Introduction

Kishimoto [1] built a new table of the prime non-split links with at least two components and crossing number at most 14. The table has 115,702 links. Kishimoto classified them by the geometry of their exteriors: 114,796 hyperbolic (type h), 20 Seifert-fibred (type s) and 886 of JSJ type (type j). Hyperbolic links were distinguished using isometry signatures that keep the peripheral curves (the "decorated" signatures, which are complete invariants of a hyperbolic link up to mirror image). Remark 1 of [1] observes that each of the three links missing from the Hoste–Thistlethwaite table has the same exterior as a link in that table:

* UL11-3-01 and L11n353;
* UL12-2-01 and L12n95;
* UL12-3-01 and L9a53.

So link exteriors without peripheral data do not separate the links of the table. [1] does not study this phenomenon any further.

The question of when two links with homeomorphic complements must be equivalent, and how they are related otherwise, is classical. For knots, Gordon and Luecke [3] proved that the complement determines the knot. For links this fails. The standard source of examples is twisting along an unknotted component. Mangum and Stanford [5] showed that this is the only source for homologically trivial Brunnian links, and Gordon [4] surveys the question. We do not know of any earlier systematic census of exterior coincidences in a link table. Section 8 lists what we checked.

This paper answers three questions about Kishimoto's table, for its hyperbolic and Seifert links:

1. Which links of the table have homeomorphic exteriors?
2. How many exterior classes are there?
3. Why do the coincidences happen?

We take Kishimoto's list of 115,702 links, its PD codes and its h/s/j labels as input, from the public release [2]. We do not re-enumerate anything.

### Main results

We write E(L) for the exterior of L. Links are taken up to isotopy and mirror image, ignoring orientations and the order of components, as in [1]. Two links are *exterior-equivalent* if their exteriors are homeomorphic; the homeomorphism need not preserve orientation or meridians.

**Theorem A (hyperbolic exterior classes).** The 114,796 hyperbolic links of [1] fall into 106,484 exterior-equivalence classes. Unconditionally, 106,484 is an upper bound for the number of exterior-equivalence classes of these links. It equals that number under the separation assumption stated below. The class sizes are:

| size | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| classes | 100,774 | 4,357 | 778 | 311 | 106 | 70 | 33 | 23 | 11 | 3 | 5 | 4 | 4 | 2 | 1 | 1 | 1 |

So 5,710 classes contain two or more links. These classes contain 14,022 links, and 8,312 links of the table share their exterior with a link that comes earlier in the table order.

*Status of the proof.* That all links in a class have homeomorphic exteriors is proved by exact combinatorial certificates (Section 4); in particular the number of classes is at most 106,484, rigorously. That different classes have non-homeomorphic exteriors rests on SnapPy's isometry signatures without peripheral curves. For 14,018 of the 14,022 links in classes of size ≥ 2 (all but 2L14nh_18097, 2L14nh_18098, 2L14nh_18120, 2L14nh_18121) the signature was recomputed with `verified=True` and agreed. Hence any two of these 14,018 links that lie in different classes have non-homeomorphic exteriors, rigorously. The same holds for the 150 random single-member links checked by `verify.py`. The signatures of the remaining 100,624 single-member links, and those of the four links 2L14nh_18097, 2L14nh_18098, 2L14nh_18120, 2L14nh_18121 (which form the two-member groups {2L14nh_18097, 2L14nh_18098} and {2L14nh_18120, 2L14nh_18121}), are unverified. The internal homeomorphisms of these two groups are certified, but their separation from all other groups is not. An error in any unverified signature could only make two of our computed groups represent the same exterior, so it could only lower the count. **Separation assumption:** the unverified signatures of these 100,628 links are correct. Under it, 106,484 is the exact number of classes; without it, 106,484 is a rigorous upper bound. Below, "class" means a computed signature group; the class-size table and Observation 5.2 describe this computed partition, which equals the exterior-equivalence partition under the separation assumption.

**Theorem B (twisting explains the computed coincidences).** Let L and L' be hyperbolic links of [1] that lie in the same computed class (the same undecorated signature group of Theorem A). Then, except possibly when one of them is one of the three links listed below, L' can be obtained from L, up to mirror image, by a finite sequence of twists along unknotted components. The intermediate links are not required to have at most 14 crossings. Theorem B says nothing about pairs in different computed groups; under the separation assumption of Theorem A no such pair has homeomorphic exteriors. More precisely, fix a representative R in each class (the first member in table order). For each non-representative member L we exhibit a certificate, a sequence of twists from R to L. The lengths of the certificates found are distributed as follows; they are upper bounds for the minimal number of twists, not proved minima, since the search bounds the twist parameters and depth and stops at the first path found:

| certificate length (twists) | 1 | 2 | 3 | 4 | open |
|---|---|---|---|---|---|
| members | 7,370 | 463 | 437 | 39 | 3 |

For each of the 3,236 non-representative two-component links, the certificate from its representative is a single twist. The three open cases are 3L14nh_86 (class of 3L11nh_46), 3L14nh_87 (class of 3L11nh_45) and 5L14nh_129 (class of 5L13nh_7). For them the exterior homeomorphism is certified, but our bounded search found no twist sequence; see Section 4.

Consequently any two two-component links in the same computed class are related by at most two twists (through the representative); we do not claim that one twist always suffices between two non-representative members.

**Theorem C (Seifert links).** The exteriors of the 20 Seifert links of [1] fall into exactly 10 homeomorphism classes:

* {T(2,4), P(−2,2,3), P(−2,2,5), P(−2,2,7), P(−2,2,9)};
* {T(2,6), T(3,2) ∪ axis, T(3,4) ∪ axis};
* {T(3,3), P(−2,2,4), P(−2,2,6), P(−2,2,8), P(−2,2,10)};
* the singletons T(2,2), T(2,8), T(2,10), T(2,12), T(2,14), T(3,6) and T(4,4).

Theorem C is proved by hand in Section 6; the computer is used only as a cross-check.

**Corollaries and observations.**

* (Remark 1 of [1] in context; Section 5.3.) UL11-3-01 lies in a class of 8 table links, UL12-2-01 in a class of 4 and UL12-3-01 in a class of 11. In all three cases the link is obtained from its Hoste–Thistlethwaite partner by a single twist along an unknotted component.
* (Observation 5.2.) In each of the 5,710 classes with two or more links, at most one link is alternating. In 1,135 of these classes exactly one link is alternating, and in the other 4,575 none is. We have no proof that this holds beyond the table.
* (Observation 5.1.) Every link that occurs in a completed certificate (as representative or member) has an unknotted component. This covers every link of the 5,710 classes except possibly the three open members 3L14nh_86, 3L14nh_87 and 5L14nh_129, for which we make no claim. The first members of the largest classes are listed in Table 3.

The JSJ-type links of [1] are not treated here. Their exteriors have no canonical triangulation that we could compare in the same way (Section 7).

---

## 2. Twisting along unknotted components

Let L = K_1 ∪ ... ∪ K_m be a link in S^3. On the i-th boundary torus of E(L) we write μ_i for the meridian and λ_i for the homological (preferred) longitude. A *slope* is an unoriented isotopy class of essential simple closed curves on a boundary torus. In the basis (μ_i, λ_i) it is written ±(a, b), meaning ±(aμ_i + bλ_i).

**Twisting.** Suppose K_i is unknotted, and let D be a disk it bounds; D meets the other components transversally. Cut S^3 − K_i along D and reglue with n full twists. This defines a self-homeomorphism τ^n of S^3 − K_i. The link L^{(i,n)} = K_i ∪ τ^n(L − K_i) is said to be *obtained from L by n twists along K_i*. Its exterior is E(L) itself. The meridians of the components other than the i-th are the same curves as before. The meridian of the i-th component is the slope μ_i + nλ_i of E(L), or μ_i − nλ_i, depending on the convention for the direction of twisting. In general L^{(i,n)} differs from L. For example, the linking numbers of the other components change by n·lk(K_i,K_j)·lk(K_i,K_k).

**Lemma 2.1 (one changed meridian).** Let L and L' be m-component links, and let h : E(L) → E(L') be a homeomorphism taking the torus of K_k to the torus of K'_{σ(k)}. Suppose h(μ_k) = μ'_{σ(k)} as slopes for every k ≠ i, but h(μ_i) ≠ μ'_{σ(i)}. Write K' = K'_{σ(i)}. Then:

* K' is unknotted;
* h(μ_i) = μ' + nλ' for some n ≠ 0;
* L is obtained from L' by n twists along K', up to mirror image.

*Proof.* Fill every boundary torus of E(L) along its meridian. The result is S^3. The map h extends to a homeomorphism from this S^3 to the manifold obtained from E(L') by filling along μ' on every component except K', and along h(μ_i) on K'. That manifold is the Dehn surgery K'(h(μ_i)) on S^3. By Gordon–Luecke [3], a nontrivial surgery on a nontrivial knot never gives S^3. So K' is unknotted.

Then E(K') is a solid torus whose meridian disk is bounded by λ'. Filling it along a slope gives S^3 exactly when the slope meets λ' once, that is, when h(μ_i) = μ' + nλ'. Now compose h with the inverse of the twisting homeomorphism E(L'^{(σ(i),n)}) = E(L'). The composite carries every meridian to a meridian. It therefore extends over the filling solid tori to a homeomorphism of S^3 that carries L onto a twist of L'. This homeomorphism may reverse orientation, which is allowed because we work up to mirror image. □

We now fix one compact 3-manifold X, whose boundary consists of tori T_1, ..., T_m. Let s = (s_1, ..., s_m) be a tuple of slopes such that the Dehn filling X(s) is S^3. The cores of the filling solid tori then form a link L_s ⊂ S^3 with E(L_s) = X, and the meridians of L_s are the slopes s_t.

**Lemma 2.2 (twist moves).** Fix a cusp t. Let X_t be the manifold obtained from X by filling along s_k for every k ≠ t, and let ℓ_t be the slope on T_t that is null-homologous in X_t. Suppose π_1(X_t) ≅ Z. Then the t-th component of L_s is unknotted. Moreover, for every integer n, the tuple s' with s'_t = s_t + nℓ_t and s'_k = s_k for k ≠ t defines the link L_{s'} obtained from L_s by n twists along that component; in particular X(s') ≅ S^3.

*Proof.* X_t is the exterior of the t-th component K of L_s, and ℓ_t is the longitude of K. Since π_1(X_t) ≅ Z, the knot K is unknotted by Dehn's lemma. The remaining statements are the definition of twisting, written in the coordinates of the fixed manifold X. □

**Corollary 2.3 (certificates).** Let L and R be links. Let h : E(L) → E(R) be a homeomorphism, and let s be the tuple of slopes on E(R) given by the images of the meridians of L. Suppose there is a sequence of moves as in Lemma 2.2 that starts from the meridians of R and ends at s. Then L is obtained from R, up to mirror image, by the corresponding sequence of twists along unknotted components.

*Proof.* By Lemma 2.2, each intermediate tuple defines a link in S^3, and each step is a twist along an unknotted component. The last tuple s defines the link with exterior E(R) and meridians h(μ(L)). Pulling back by h identifies this link with L, because meridian-preserving homeomorphisms of exteriors extend to S^3. □

---

## 3. Computation of the exterior classes

**Input.** We used `LinkTable.csv` from the release `NEW_LINK_TABLE_CSV_PUB387.zip` of [2], with SHA-256 `220ebfd9…580cc`, as published in the repository. It contains the formal names and PD codes of the 115,702 links. A link is hyperbolic in [1] when its name has the letter `h`; there are 114,796 such links.

**Signatures.** For each hyperbolic link we built the exterior with SnapPy 3.3.2 [13] (`Link(pd).exterior()`, then `simplify()`). We computed two signatures:

* `isometry_signature()`, which encodes the canonical (Epstein–Penner) cell decomposition and ignores peripheral curves;
* `isometry_signature(of_link=True)`, which also records the meridians and longitudes.

If the kernel failed to find the canonical decomposition, the triangulation was randomized and the computation repeated. None of the 114,796 links failed in the end.

Two consistency checks hold:

* the 114,796 decorated signatures are pairwise distinct, as Kishimoto's Theorem 1 predicts;
* grouping the links by undecorated signature gives the classes of Theorem A.

**Verified signatures.** SnapPy can compute these signatures with `verified=True`, using interval arithmetic [11, 14]. This needs Sage. We used the modular Sage distribution *passagemath* 10.5.49 together with a small import shim (`code/snappy_env.py`). We recomputed both signatures with `verified=True` for all 14,022 links that lie in classes with two or more links. This took about 40 minutes on two cores. For non-tetrahedral canonical cells SnapPy uses exact arithmetic, which needed `fpylll`. 14,018 computations succeeded and agreed exactly with the unverified signatures. The four failures are 2L14nh_18097, 2L14nh_18098, 2L14nh_18120 and 2L14nh_18121; for these the exact computation did not finish. Their class membership is still certified by Section 4. `verify.py` repeats the verified computation for 798 links, including 150 random single-member links. We did not run the verified computation on the other 100,624 single-member links, which would take about one more hour on two cores; Section 9 gives the command.

**What the signatures prove.** Suppose two links have the same signature, verified or not. The triangulation encoded by the signature is obtained from each exterior by explicit retriangulation moves. So the two exteriors are homeomorphic, whether or not the computed cell decomposition is really the canonical one. Equality of signatures therefore proves homeomorphism. We nevertheless certify the homeomorphisms separately (Section 4).

Now suppose the two signatures differ. This proves that the exteriors are *not* homeomorphic only if both decompositions really are canonical, which is what the verified computation certifies. Unverified signatures could in principle be wrong, and a wrong pair would split one true class into two. A wrong signature could never merge two classes.

---

## 4. Certificates for the coincidences (proof of Theorem B)

For each class with two or more links we take as representative R the first member in table order. For every other member L we do the following.

1. We compute the isometries E(L) → E(R) with `is_isometric_to(..., return_isometries=True)`. Each isometry is reported as a combinatorial isomorphism between triangulations obtained from the two exteriors by Pachner moves. Its action on the peripheral homology is therefore an exact integer matrix, read with respect to the meridian–longitude bases inherited from the PD codes.
2. Among these isometries we choose one with the fewest *changed* cusps, meaning cusps where the image s_t of a meridian of L is not the meridian of R.
3. We search breadth-first for a sequence of moves of Lemma 2.2. At each step the code:
   * fills the other cusps;
   * requires the SnapPy presentation of the fundamental group to be exactly ⟨x | ⟩, which certifies that the core is unknotted;
   * computes the homological longitude ℓ_t exactly;
   * replaces s_t by s_t + nℓ_t, with |n| ≤ 4.

   The search first uses only the changed cusps, with depth at most 2c+1 for c changed cusps.

A path was found for 8,309 of the 8,312 non-representative members.

For the remaining three members the search found no path. In each of them the certified isometry changes several cusps at once:

* for 3L14nh_86 and 3L14nh_87 the images of the meridians are λ and ±(2μ ± λ) on two cusps, and the corresponding two components of the representative do *not* form a Hopf link;
* for 5L14nh_129 the meridians of four components are sent to longitudes.

Whether these three coincidences come from twisting (perhaps through longer sequences, or with larger twist parameters) or from another mechanism is left open. By Corollary 2.3, this proves Theorem B.

**Lemma 2.1 in the data.** Whenever exactly one cusp changes, the recorded image of the meridian has the form ±(μ + nλ), as Lemma 2.1 predicts; the verification script checks this for all members. For two-component links, every coincidence in the table falls in this case.

**Multi-cusp coincidences.** There are 942 non-representative members whose chosen isometry changes more than one cusp: 876 change exactly two cusps (874 with a completed certificate and 2 open, 3L14nh_86 and 3L14nh_87), 65 change three cusps, and one (5L14nh_129, open) changes four. Among the 874 completed two-cusp certificates:

* 350 consist of two independent twists, one on each of two components that do not form a Hopf link;
* 113 use two twists on the two components of a Hopf sublink;
* all 411 whose certificate has length three involve a Hopf sublink. In 396 of them both meridians go to longitudes, the pattern (λ, λ).

We tested for a Hopf sublink by checking that the two-cusped filling has fundamental group presented as ⟨a, b | [a, b]⟩, which forces it to be the Hopf link exterior T^2 × I.

The mechanism is as follows. Suppose two components of R form a Hopf link H, so that E(H) = T^2 × I. Each homeomorphism of T^2 × I of the form A × id with A ∈ GL_2(Z) carries the link to another link with the same exterior. SL_2(Z) is generated by the two elementary shears, and these shears are the twists along the two components of H. So such a coincidence factors into twists. For example, the exchange of meridian and longitude, given by the matrix with rows (0, 1) and (−1, 0), is a product of three shears; this accounts for the certificates of length three. This factorization explains the recorded paths; it does not give a lower bound on the number of twists. The 65 certificates changing three cusps (of length 3 or 4) combine both phenomena.

**Exactness.** Every step of a certificate is an exact integer or combinatorial computation:

* isomorphisms of triangulations;
* actions on peripheral homology;
* Tietze-simplified presentations of fundamental groups;
* homology.

The certificates do not depend on floating-point accuracy, and the same is true of the Hopf test. Their correctness depends on the correctness of the SnapPea kernel's retriangulation and peripheral-curve bookkeeping, which is the usual assumption in computer-assisted 3-manifold topology. The equality of the undecorated signatures inside each class confirms the homeomorphisms independently.

---

## 5. Statistics and examples

### 5.1 Where the coincidences are

Table 1 counts the hyperbolic links by crossing number c.

**Table 1.** Hyperbolic links by crossing number c.

| c | links | in a class with ≥2 links | share exterior with a link of smaller c |
|---|---|---|---|
| 5 | 1 | 1 | 0 |
| 6 | 4 | 4 | 0 |
| 7 | 8 | 8 | 1 |
| 8 | 25 | 22 | 3 |
| 9 | 78 | 63 | 10 |
| 10 | 277 | 195 | 28 |
| 11 | 986 | 629 | 89 |
| 12 | 4,208 | 2,082 | 295 |
| 13 | 18,082 | 2,969 | 1,072 |
| 14 | 91,127 | 8,049 | 4,267 |

Every hyperbolic link with at most 7 crossings, and 22 of the 25 hyperbolic links with 8 crossings, share their exterior with another link of the table. The proportion falls as c grows, to 9% at 14 crossings. This decline is partly an effect of the cutoff: links obtained by twisting low-crossing links tend to have more crossings than the table allows.

Table 2 counts the classes by number of components m.

**Table 2.** Exterior classes by number of components m.

| m | links | classes | classes with ≥2 links |
|---|---|---|---|
| 2 | 74,136 | 70,900 | 2,537 |
| 3 | 32,542 | 28,973 | 2,347 |
| 4 | 7,038 | 5,803 | 692 |
| 5 | 1,000 | 746 | 122 |
| 6 | 76 | 58 | 12 |
| 7 | 4 | 4 | 0 |

**Observation 5.1.** Every link that occurs in a completed certificate has an unknotted component: twisting along an unknotted component C leaves C in the resulting link, and C is unknotted there, so both the representative (first move) and the member (last move) have an unknotted component. This applies to all links of the 5,710 classes except possibly 3L14nh_86, 3L14nh_87 and 5L14nh_129, which we have not checked independently.

### 5.2 Alternating links

**Observation 5.2.** No computed class contains two alternating links. Under the separation assumption of Theorem A, alternating hyperbolic links of the table are pairwise not exterior-equivalent. Of the 5,710 classes with two or more links, 1,135 contain exactly one alternating link and 4,575 contain none.

This is consistent with the heuristic that twisting an alternating link along a component usually produces a non-alternating diagram. Within the table, the statement also depends on the class lower bound of Theorem A, since an unverified signature that split a true class could hide two alternating links with the same exterior.

### 5.3 Kishimoto's Remark 1 in context

Table 4 places each of the three links of Remark 1 in its class.

**Table 4.** Classes containing the three links of [K, Remark 1]. HT names are given where they exist.

| new link of [1] | HT partner | class size | other members (HT names) |
|---|---|---|---|
| 3L11nh_140 (UL11-3-01) | L11n353 = 3L11nh_136 | 8 | L13n8547, L13n8912, L13n8934, L13n8899, L14n51416, L14n51427 |
| 2L12nh_702 (UL12-2-01) | L12n95 = 2L12nh_701 | 4 | L13n95, L14n501 |
| 3L12nh_218 (UL12-3-01) | L9a53 = 3L9ah_12 | 11 | L11n384, L12n1750, L12n1810, L13n8915, L14n49723, L14n51358, L14n51473, L14n51514, L14n51517 |

In all three cases the certificate is a single twist: for example, UL11-3-01 = 3L11nh_140 has an isometry to E(L11n353) that sends its meridians to (μ_1 + λ_1, μ_2, μ_3). So, by Lemma 2.1, UL11-3-01 is obtained from L11n353 by one full twist along an unknotted component, and similarly for the other two pairs. This gives a structural explanation of Remark 1 of [1].

### 5.4 Largest and smallest classes

The largest class has 22 links. Its first member in table order is 4L10nh_8 (L10n100). The classes of the hyperbolic links with at most 6 crossings are:

* the Whitehead link L5a1 = 2L5ah_1 together with L7n2, L8n2, L9n3, L10n9, L11n15, L12n55, L13n155 and L14n507. These are twisted Whitehead links, all with the exterior of the Whitehead link.
* L6a1 = 2L6ah_2 with L8n1, L9n1, L10n10, L11n19, L12n199, L13n579 and L14n3014;
* L6a5 = 3L6ah_1 with L8n4, L9n21, L9n23, L10n74, L11n276, L11n278, L11n323, L12n1656, L12n1951, L13n7293, L13n7289, L13n7841 and L14n46783 (14 links).

**Table 3.** The first members of the largest classes (full lists in `data/classes.json.xz`).

| size | first members (new names) |
|---|---|
| 22 | 4L10nh_8, 4L10nh_9, 4L10nh_10, 4L11nh_3, 4L11nh_4, 4L12nh_18, … |
| 16 | 3L9nh_8, 3L10nh_21, 3L11nh_56, 3L11nh_57, 3L11nh_58, 3L12nh_55, … |
| 15 | 4L10nh_13, 4L11nh_9, 4L12nh_54, 4L12nh_55, 4L12nh_56, 4L13nh_36, … |
| 14 | 3L6ah_1, 3L8nh_1, 3L9nh_1, 3L9nh_2, 3L10nh_1, 3L11nh_1, … |
| 14 | 4L8nh_1, 4L10nh_1, 4L10nh_2, 4L10nh_3, 4L12nh_1, 4L12nh_2, … |

---

## 6. The Seifert links (proof of Theorem C)

**Homeomorphisms.** Let β be a p-strand braid and A its braid axis. The axis A is unknotted and bounds a disk meeting the closure β̂ in p points. One full twist along this disk replaces β by βΔ², where Δ² is the full twist. Hence the exteriors of β̂ ∪ A and of (βΔ^{2n})^ ∪ A are homeomorphic for every n.

By [K, §3.2] and [BGH, §3], P(−2,2,n) = T(2,n) ∪ A, where T(2,n) is the closure of σ_1^n. Therefore:

* for odd n, the exterior of P(−2,2,n) is homeomorphic to that of σ̂_1 ∪ A;
* for even n, it is homeomorphic to that of (σ_1^2)^ ∪ A.

Similarly, T(3,q) ∪ A is the closure of (σ_1σ_2)^q together with its axis, and its exterior is homeomorphic to that of (σ_1σ_2)^{q−3k} ∪ A. For q = 4 we take k = 1 and reach q = 1. For q = 2 we take k = 1 and reach q = −1.

Now write S^3 = V ∪ W as a union of two solid tori, with A the core of V. A closed p-braid lies in W = S^3 − A and winds p times around A. For the braids σ_1, σ_1σ_2 and σ_1^2, the closure can be isotoped onto ∂V as, respectively:

* one curve of type (1,2), running once along V and twice around it;
* one curve of type (1,3);
* two parallel curves of type (1,1).

The core A can be pushed within V to a parallel copy of these curves on a smaller concentric torus. Hence:

* σ̂_1 ∪ A = T(2,4), with linking number 2;
* (σ_1σ_2)^ ∪ A = T(2,6), with linking number 3;
* (σ_1^2)^ ∪ A = T(3,3), with all pairwise linking numbers 1.

For q = −1 we obtain the mirror image of T(2,6), whose exterior is homeomorphic to that of T(2,6) by an orientation-reversing map. This proves all the homeomorphisms claimed in Theorem C.

**Non-homeomorphisms.** Let d = gcd(p,q). The exterior of T(p,q) is Seifert fibred over a sphere with d holes, with cone points of orders p/d and q/d; cone points of order 1 are omitted. This gives:

| class | Seifert structure |
|---|---|
| T(2,2) | T^2 × I |
| T(2,2k), k ≥ 2 | annulus with one cone point of order k |
| T(3,3) | pair of pants × S^1 |
| T(3,6) | pair of pants with one cone point of order 2 |
| T(4,4) | four-holed sphere × S^1 |

None of these manifolds except T^2 × I is a solid torus, T^2 × I or the twisted I-bundle over the Klein bottle. Their Seifert fibrations are therefore unique up to isotopy [9, 10]. So the number of boundary components and the multiset of cone orders are homeomorphism invariants, and these invariants separate the classes. T^2 × I is the only exterior with abelian fundamental group. □

*Computer cross-check.* For each of the 20 links we computed the multiset of first homology groups of all connected covers of degree 2 to 4 of the exterior. These fingerprints agree within each of the 10 classes and differ between any two classes (`code/seifert_check.py`, part of `verify.py`).

---

## 7. Limitations

* **Distinctness of classes.** 106,484 is a rigorous upper bound on the number of exterior classes. It is the exact number under the separation assumption of Theorem A (correctness of the unverified signatures of the 100,624 single-member links and of the four links in the two unverified two-member groups). Interval-arithmetic verification of these (about one hour on two cores) is the obvious next step. Theorem B has three open cases.
* **JSJ-type links.** The 886 type-j links are not treated. Twisting along unknotted components certainly produces coincidences among them; [K, Example 1], for instance, is built from parallels of the Hopf link. But their exteriors have no canonical triangulation, and a census would need a different method, for example JSJ decompositions with canonical pieces as in [8] or Regina's recognition routines. We also make no claim about coincidences *between* types: these are impossible, since geometric type is a homeomorphism invariant.
* **Scope.** All statements concern the links of [1] and depend on its correctness, in particular on the completeness of the table and its h/s/j labels. Intermediate links in the twist sequences of Theorem B may have more than 14 crossings, and we do not identify them.
* **Observation 5.2** is a finite check, not a theorem about alternating links in general.

---

## 8. Related work and novelty

* **Gordon–Luecke and related theory.** Gordon–Luecke [3] and the subsequent theory (see Gordon's survey [4]) explain twisting along unknotted components as the basic mechanism. Mangum–Stanford [5] proved that it is the only mechanism for homologically trivial Brunnian links. Lemma 2.1 is a standard consequence of [3], and we claim no originality for it.
* **Kishimoto's table.** [1] observes three coincidences (Remark 1) and states that peripheral data are necessary to separate the links of the table.
* **Searches.** We searched arXiv, alphaXiv, the general web and the rStation r/math listing (all 144 papers as of 12 December 2026) for:
  * works citing or commenting on arXiv:2612.16549;
  * censuses of links with homeomorphic exteriors in the Hoste–Thistlethwaite or other link tables.

  We found no citing work or comment, which is not surprising for a paper posted two days earlier. We also found no earlier table-wide classification of exterior coincidences.

  Sullivan and Zahoransky von Worlik [6] classify small links in the unmarked solid torus modulo homeomorphisms and Dehn twists, a closely related classification in a different ambient setting; our census concerns links in S^3 and their exteriors.

  Dunfield, Obeidin and Rudd [12] reconstruct link diagrams from exteriors and use the census in the opposite direction.
* **Scope of our claim.** We claim only the following: the classification of the hyperbolic and Seifert links of [1] up to exterior homeomorphism, and the twist certificates.

---

## 9. Reproducibility

The supplement (`supplement.zip`) contains `verify.py`, the code and the data described below; the tables can be regenerated from them. Running `python3 -I verify.py` takes under two minutes on one core. It requires SnapPy (tested with 3.3.2); passagemath is optional. Without passagemath, signatures are recomputed without interval verification (the script says so), and the homological longitude of an unknotted core is computed exactly from the exponent sums of the peripheral words in the presentation ⟨x | ⟩ instead of by SnapPy's Sage routine; all checks, including the certificate replay, then run with SnapPy alone. It performs the following checks:

* the data checksums;
* the class counts and their consistency with the twist certificates;
* a recomputation of the signatures for a sample of links. The signatures are recomputed with `verified=True` when passagemath is installed. The sample consists of every class whose representative has at most 9 crossings, 60 random further classes, the classes containing the Remark 1 links, and 150 random links whose class has only one member;
* a replay of the twist certificates for the sampled classes;
* the Seifert cross-check.

To regenerate everything from [2], run:

```sh
python3 code/run_all.py LinkTable.csv sigs.tsv fast 2
python3 code/analyze.py LinkTable.csv sigs.tsv classes.json
python3 code/twist.py LinkTable.csv classes.json twist.json
python3 code/run_all.py LinkTable.csv verified.tsv verified 2
```

On two cores, the unverified pass takes about 40 minutes, the certificates about 20 minutes, and the verified pass about 40 minutes for the 14,022 class members and about two hours for all links. `code/twist_retry.py` and `code/hopf_check.py` reproduce the open cases and the Hopf statistics.

---

## References

* [1] K. Kishimoto, *A New Table of Prime Non-Split Links and Their Geometric Classification*, arXiv:2612.16549v1 (2026).
* [2] K. Kishimoto, *New Link Table*, data and verification materials, v1.0.0, https://github.com/kengokishimoto-math/new-link-table (CC BY 4.0).
* [3] C. McA. Gordon and J. Luecke, Knots are determined by their complements, J. Amer. Math. Soc. 2 (1989), 371–415.
* [4] C. McA. Gordon, Links and their complements, in *Topology and Geometry: Commemorating SISTAG*, Contemp. Math. 314, Amer. Math. Soc., 2002, 71–82.
* [5] B. Mangum and T. Stanford, Brunnian links are determined by their complements, Algebr. Geom. Topol. 1 (2001), 143–152.
* [6] J. M. Sullivan and M. Zahoransky von Worlik, Classification of small links in the unmarked solid torus, arXiv:2306.09110.
* [7] S. Boyer, C. McA. Gordon and Y. Hu, Cyclic branched covers of Seifert links and properties related to the ADE link conjecture, J. London Math. Soc. 111 (2025), e70178.
* [8] R. Budney, JSJ-decompositions of knot and link complements in S^3, Enseign. Math. 52 (2006), 319–359.
* [9] W. Jaco and P. Shalen, Seifert fibered spaces in 3-manifolds, Mem. Amer. Math. Soc. 220 (1979).
* [10] K. Johannson, Homotopy equivalences of 3-manifolds with boundaries, Lecture Notes in Math. 761, Springer, 1979.
* [11] N. Dunfield, N. Hoffman and J. Licata, Asymmetric hyperbolic L-spaces, Heegaard genus, and exceptional surgeries, Math. Res. Lett. 22 (2015), 1679–1698 (verified canonical cell decompositions).
* [12] N. Dunfield, M. Obeidin and C. Rudd, Computing a link diagram from its exterior, SoCG 2022, LIPIcs 224, 37:1–37:24; arXiv:2112.03251.
* [13] M. Culler, N. Dunfield, M. Goerner and J. Weeks, SnapPy, a computer program for studying the geometry and topology of 3-manifolds, version 3.3.2, http://snappy.computop.org.
* [14] SnapPy documentation, *Verified computations*, https://snappy.computop.org/verify.html.
