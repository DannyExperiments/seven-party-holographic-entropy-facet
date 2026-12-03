# Claims and evidence

| Claim | Evidence | Check |
| --- | --- | --- |
| The source asks whether \(V_7'\) is a facet | Remark 5.8 and Appendix C.4 | Source and coefficient audit |
| \(V_7'\) is valid | Published realizable-domain contraction map | Domain, pins, ranges and weighted-edge replay |
| The witness is tight and escapes the known span | New integer graph, \(V_7'=0\), \(W=2{,}808{,}750{,}051{,}872\) | All min-cuts recomputed and independently replayed |
| The tight face has dimension 126 | 125 source vectors plus the new witness | Exact modular rank and full-dimensional star check |
| Claude’s independent replay matches the frozen certificate | [Replay data](audits/claude-v7-prime-replay.json) | 127 coordinate-by-coordinate matches, rank 126 under three primes, all contraction-domain pairs checked |
| Lean checks the witness algebra | [Lean source](formalization/FacetWitness.lean) | Exact witness evaluations and the general scaled-integer separation lemma with Lean 4.30.0 |
| The theorem addresses the primed inequality | Statement and dimension argument | Independent mathematical and scope review |
| No earlier public proof was found through 3 December 2026 | [Prior-art audit](audits/LITERATURE_PRIORITY_AUDIT.md) | Compared exact coefficient signatures where available and logged the search coverage |

[Proof](proof/PROBLEM_AND_PROOF.md) · [Verification](verification/README.md) · [Audit status](STATUS.md)
