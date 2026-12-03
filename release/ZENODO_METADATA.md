# Archive metadata

**Title** · A seven-party holographic entropy facet

**Resource type** · Preprint with accompanying computational evidence

**Citation creator** · DannyExperiments (organization)

**Archive version** · 1.0.0

**Version DOI** · `10.5281/zenodo.24765863`

**Release license** · CC BY 4.0 for the original work. The reference files retain their upstream MIT license.

## Description

This work proves that Hippeläinen’s inequality \(V_7'\) defines a facet of the seven-party holographic entropy cone in the exact weighted-graph model. It answers the primed facetness question in Remark 5.8 of *Holographic Entropy Inequalities Without Unscaled Contraction Proofs*, which provided validity and 125 independent saturating graph vectors.

The contribution is one positive integer-capacity graph with 4,743 vertices and 15,270 edges. Its entropy vector satisfies \(V_7'=0\) while the functional \(W=(BF)(CG)V_7'-V_7'\) is strictly positive. Since \(W\) vanishes on each published graph vector, the new vector raises the tight span to rank 126. The full entropy space has dimension 127. The proof reuses the published realizable-domain contraction and checks exact min-cuts and integer minors using a standard-library verifier. Independent exact max-flow and matching cut certificates reproduced all 127 entries of the witness entropy vector.

The result concerns \(V_7'\). The separate questions about \(V_7\), full-cube contraction, and Klein-bottle tessellations fall outside its scope. Expert peer review is pending. A search of the public literature and benchmark coefficients through 3 December 2026 found no earlier proof of the primed result. The gated benchmark catalogue of 85,005 classes remains unchecked. Lean 4.30.0 checks the two exact witness dot products and the general scaled-integer separation lemma. The graph min-cuts, contraction and ranks are checked by exact computation. The written proof gives the final facet argument.

ChatGPT 6.2 Astra (OpenAI, via Codex) developed the computational approach and exact witness. Claude 5.5 Opus (Anthropic) independently checked the published tight vectors, all 127 exact witness min-cuts, the augmented rank, and every pairwise inequality for the published contraction on its realizable domain. The independent witness values agree entry for entry with the archived certificate.

## Keywords

Holographic entropy cone, seven-party entropy inequalities, quantum information, polyhedral facets, graph entropy, exact min-cut, proof by contraction, computer-assisted proof.

## Planned archive files

- Manuscript PDF
- Matching TeX source
- Bibliography
- Citation metadata
- SHA-256 ledger
- Complete reproducible evidence and source archive
