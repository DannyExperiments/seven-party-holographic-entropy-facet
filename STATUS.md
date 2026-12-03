# Status

| Item | Evidence |
| --- | --- |
| Statement | \(V_7'\) defines a facet of \(\mathrm{HEC}_7\) in the weighted graph formulation. |
| Validity | Replayed the published contraction on 10,032 words and 54,208 weighted single-bit edges. |
| Facetness | Exact \(V_7'=0\) on the new graph. Augmented rank 126 modulo 101, 103, and 107. Verified ambient rank 127. |
| Independent computational audit | Independent BigInt max-flow and matching cut capacities agreed on all 127 witness coordinates. Separate scope and source checks passed. |
| Claude replay | Passed. All 127 integer min-cuts matched, the augmented rank was 126 under three primes, and all 50,315,496 distinct unordered contraction-domain pairs passed. [Replay receipt](audits/claude-v7-prime-replay.json) |
| Priority | Public-source search through 3 December 2026 found no earlier proof for \(V_7'\). The audit records the exact coefficient comparisons and coverage. [Prior-art audit](audits/LITERATURE_PRIORITY_AUDIT.md) |
| Lean | Lean 4.30.0 checks the two witness dot products and proves the general scaled-integer separation lemma. [Scope and replay](formalization/README.md) |
| Peer review and release | Expert peer review and public release approval are pending. Zenodo has reserved `10.5281/zenodo.24765863` for the unpublished draft. [DOI status](release/DOI_DEPOSIT.md) |

The separate questions about \(V_7\), full-cube contraction, and Klein-bottle tessellations are outside this theorem. The exact original question appears in the cited paper. [Remark 5.8](https://hexagonmath.org/pdf/2611.00252v1#page=17)
