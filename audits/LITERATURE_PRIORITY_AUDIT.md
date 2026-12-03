# Public prior-art check for the \(V_7'\) facet

**Checked through 3 December 2026.** We found no earlier public proof that Hippeläinen’s \(V_7'\) defines a facet. The search establishes what could be found and compared in the cited public record. Unreleased and unindexed work remains outside its coverage.

The OpenPhysics-Bench gated reference catalogue of 85,005 known classes also remains unchecked. The public trajectory comparison below covers the final reported outputs of the scored runs.

## Original question and novelty of the certificate

Remark 5.8 of Antti Hippeläinen’s *Holographic Entropy Inequalities Without Unscaled Contraction Proofs* leaves the facet status of \(V_7'\) and \(V_7\) open. The primed coefficient vector is specified in Appendix C.4. The author’s companion data supply the contraction and 125 independent tight graph vectors. Our addition is an explicit tight graph whose entropy vector lies outside their span. [Remark 5.8](https://hexagonmath.org/pdf/2611.00252v1#page=17) · [Companion data at the checked commit](https://github.com/ahippelainen/unscaled-contraction-public/tree/8ec61d91d6f62b469822fe5cd6d776abf19da435)

The public paper still showed version 1 at the time of the search. Its author’s follow-up treats the general theory of scaling and realizable-domain contraction maps. We found no \(V_7'\) facet proof there. We also checked exact-title and symbol queries across bibliographic and preprint indexes and found no other matching result. [Original record](https://hexagonmath.org/2611.00252v1) · [Author’s follow-up](https://hexagonmath.org/2611.00946v1)

## Distinguishing nearby results

Entropy coordinates are bipartitions of all eight terminals, including the purifier. Relabeling those terminals permutes the 127 coordinates. Thus the numbers of positive and negative coordinates in the primitive coefficient vector are invariant under all such relabelings and positive rescaling. We use the sign convention in which a valid inequality takes nonnegative values on the cone.

| Inequality | Positive coordinates | Negative coordinates |
| --- | ---: | ---: |
| \(V_7'\) | 20 | 23 |
| \(F_7\) | 20 | 24 |
| \(V_7\) | 20 | 26 |

Those differing counts exclude equivalence. The primitive \(V_7'\) vector has a coefficient of absolute value four. Each of the 43 inequalities in the original paper’s Table 6 has primitive coefficients of absolute value at most three. These rows are also distinct. [Original paper and Table 6](https://hexagonmath.org/pdf/2611.00252v1#page=35)

We also compared the nine seven-party candidates listed by M. Drake Stapleton in *Nine Brand-New Genuine 8-Party (N=7) Holographic Entropy Cone Facet Orbits*. Each listed candidate has at most 12 positive entropy coordinates. The separate paper *Extending contraction proofs of holographic entropy inequalities* studies contraction domains and includes results about \(F_7\). We found no assertion there that \(V_7'\) is a facet. [Stapleton’s version record](https://doi.org/10.5281/zenodo.24734549) · [Stapleton’s exact coefficient lists](https://github.com/drakestapleton/omega-principia/blob/1dc6bc9efdd9285f390075412b4ae53065e25517/paper/hec_n7_nine_new_facet_orbits.tex) · [Contraction-domain paper](https://doi.org/10.5281/zenodo.24752793)

Ju and Czech give non-superbalanced facets in Appendix B.3 of *Not All Holographic Entropy Inequalities Are Free of Area Law Ultraviolet Divergences*. The \(V_7'\) vector evaluates to zero on each of the 28 single-Bell-pair entropy vectors, including pairs involving the purifier. Their non-superbalanced facets have a nonzero value on at least one such vector, an invariant distinction under terminal relabeling. [Ju and Czech, Eq. (6) and Appendix B.3](https://arxiv.org/html/2611.21726v1)

## OpenPhysics-Bench outputs

The public run table records other facet findings for the open-ended task `hec-7party`. We inspected the 17 public trajectories attached to scored L3 or L4 runs. Sixteen disclose a complete final accepted candidate set. The remaining run provides a successful checker result for the two candidates it reported at completion. Across these final sets we recovered 95 coefficient records with 46 distinct checker hashes. Every inequality has at most 13 positive and 17 negative coordinates, so the sign-support test excludes equivalence to \(V_7'\). The `m3-hec7-codex-3` and `mm1-hec7-minimax-1` trajectories discuss the original paper and \(V_7'\), and their final certificates concern different inequalities. [Task data](https://github.com/OpenRSI-Foundation/openrsi-physics/blob/496ab28d4ec4f167d96979fc7052beb27ac18274/data/tasks.json) · [Run data](https://github.com/OpenRSI-Foundation/openrsi-physics/blob/496ab28d4ec4f167d96979fc7052beb27ac18274/data/runs.json) · [Public trajectories at the checked revision](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-trajectories-main/tree/afd8014f75189cb583b3b57109931c365f37ca95/steps)
