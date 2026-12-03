# Exact verification

- `witness-graph.json` is the original integer-capacity facet witness.
- `witness-entropies.json` stores the complete 128-entry mask-indexed vector, with zero in the empty-set position.
- `reference-graphs.json`, `reference-contraction.tsv`, and `reference-inequalities.txt` come from the pinned Hippeläinen companion data. [Source commit](https://github.com/ahippelainen/unscaled-contraction-public/tree/8ec61d91d6f62b469822fe5cd6d776abf19da435/certificates)
- `verify.py` recomputes the exact min-cuts and ranks and verifies the realizable-domain contraction.

Vertices 0 through 6 denote terminals A through G. Vertex 7 is the purifier. Edge entries are `[u, v, capacity]` with positive integer capacities. Entropy coordinate \(m\) is the minimum cut separating the named terminal set encoded by mask \(m\) from its complement.

From the repository root, run `python3 verification/verify.py`. [Replay instructions](../REPRODUCIBILITY.md)
