# A seven-party holographic entropy facet

[![Exact certificate replay](https://github.com/DannyExperiments/seven-party-holographic-entropy-facet/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/seven-party-holographic-entropy-facet/actions/workflows/verify.yml) [![PDF build](https://github.com/DannyExperiments/seven-party-holographic-entropy-facet/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/seven-party-holographic-entropy-facet/actions/workflows/pdf.yml) [![Lean witness algebra](https://github.com/DannyExperiments/seven-party-holographic-entropy-facet/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/seven-party-holographic-entropy-facet/actions/workflows/lean.yml) [![DOI 10.5281/zenodo.24765863](https://zenodo.org/badge/DOI/10.5281/zenodo.24765863.svg)](https://doi.org/10.5281/zenodo.24765863)

Hippeläinen’s inequality \(V_7'\) defines a facet of the seven-party holographic entropy cone. This answers the question about \(V_7'\) in Remark 5.8 of *Holographic Entropy Inequalities Without Unscaled Contraction Proofs*. [Original question](https://hexagonmath.org/pdf/2611.00252v1#page=17)

[Paper (PDF)](paper/manuscript.pdf) · [Proof and worked example](proof/PROBLEM_AND_PROOF.md) · [Manuscript source](paper/manuscript.tex) · [Exact verification](REPRODUCIBILITY.md) · [Status](STATUS.md)

## Why it works

The published contraction map establishes validity. Hippeläinen provides 125 independent graph entropy vectors on the supporting hyperplane. Let \(Q=V_7'\) and \(W=(BF)(CG)Q-Q\), where the permutation relabels the terminals. All 125 published vectors satisfy \(W=0\). The new integer-weighted graph satisfies \(Q=0\) and \(W=2{,}808{,}750{,}051{,}872\), so its entropy vector adds a dimension. The tight vectors have rank 126 in the 127-dimensional cone.

## Explore the proof

![Rotating schematic of the published span and the additional witness in the tight hyperplane](visualization/rank-witness.gif)

[Download the offline 3D guide](visualization/v7-prime-explorer.zip) · [Single-file HTML source](visualization/index.html)

The guide illustrates the rank argument and a small exact min-cut example. The full graph certificate has 4,743 vertices and 15,270 edges. [Witness graph](verification/witness-graph.json)

## Verification and credit

The proof uses exact integer max-flow, cut capacities, and modular rank. Claude independently replayed all 127 witness cuts using two exact max-flow algorithms and recounted the cut capacities. Its entropy vector matches the frozen certificate entry for entry. The mathematical scope is the primed inequality in Remark 5.8. [Audit](audits/README.md) · [Prior-art check](audits/LITERATURE_PRIORITY_AUDIT.md) · [Formalization scope](formalization/README.md)

Lean 4.30.0 checks both exact dot products on the frozen witness and proves the general scaled-integer separation lemma. The Python verifier checks the 125 reference vectors and graph min-cuts. The written argument proves facetness. [Lean replay and scope](formalization/README.md)

The public prior-art search through 3 December 2026 found no earlier facet proof for \(V_7'\). The checks include the final coefficients from 17 scored OpenPhysics-Bench runs. The benchmark’s gated reference catalogue of 85,005 classes remains unchecked, so historical priority remains qualified. [Comparison and search scope](audits/LITERATURE_PRIORITY_AUDIT.md)

ChatGPT 6.2 Astra, via Codex, developed the exact witness and produced the reproducible certificate. Claude 5.5 Opus independently checked the contraction, published tight vectors, witness, and rank. DannyExperiments directed the work. [AI disclosure](AI_DISCLOSURE.md) · [Citation metadata](CITATION.cff) · [Version 1.0.0](release/RELEASE_NOTES.md)

DannyExperiments (2026), *A seven-party holographic entropy facet*, version 1.0.0. [Immutable GitHub release](https://github.com/DannyExperiments/seven-party-holographic-entropy-facet/releases/tag/v1.0.0) · [Version DOI](https://doi.org/10.5281/zenodo.24765863)
