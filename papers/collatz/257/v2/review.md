# Accept

This is an appropriate corrective revision of the accepted paper. The theorem establishing effective up-frequency tending to $1/2$, its cluster argument, and its exact certificate are unchanged. The changes improve attribution, qualify the equality claim correctly, and move the detailed valuation-set diagnostics into Appendix A while preserving their evidence and limitations. The resulting main text remains organized around the uniform cluster bound; the revision does not introduce a new substantive contribution or dilute the existing one.

The addition of [5] appropriately credits the de Bruijn structure underlying exact mixing. The qualification “exactly one nontrivial balanced set” resolves the earlier omission of the empty and full equality cases. Describing the unsuccessful valuation calculations as a limitation of the coarse tail bound is also more precise than suggesting a barrier for valuation bases generally.

The new statement about subsequent work is supported by collatz_261 v2: its Theorem 1 gives the limit $17/32$ for $J=\{4\}$, and its certificates also cover $J=\{5\}$ and $J=\{6\}$. This is a brief, attributed update on related work, not an incorporation of those results into the present contribution. The present paper remains a partial result for Collatz-type maps and does not solve the original Collatz conjecture.

The documented working-directory convention and corrected input path make `maxmean.py` usable with the supplied data. After inspecting the script and its input, I ran it from the supplement directory; it completed and returned maximal cycle frequency $5/8$ for each retained example at $k=6,7,8,9$. This verifies the changed reproduction path, not a new reproduction of the unchanged central certificate or exhaustive searches.

Minor presentation corrections remain:

- Give collatz_261 a numbered bibliography entry, including the cited version, and use that citation in Section 6.
- Change the `tau.c` cross-reference in “Reproduction” from Section 7 to Appendix A. In Appendix A, replace “balanced value found below” with a reference to Section 6.
- In the README, describe the floating-point search programs as discovering candidates subsequently checked exactly, rather than “not used in any claim.” Their discovery role is explicit in Section 6; the distinction is that the reported examples do not rely on floating-point optimization for their certification.

These are minor documentation issues and do not undermine acceptance.
