# The seven-party inequality \(V_7'\) defines a facet

This answers the question about \(V_7'\) in Remark 5.8 of Antti Hippeläinen’s *Holographic Entropy Inequalities Without Unscaled Contraction Proofs*. The cone is the static holographic entropy cone in its weighted graph formulation, with seven named terminals and one purifier. The question about \(V_7\) is separate. [Original question](https://hexagonmath.org/pdf/2611.00252v1#page=17)

## Certificate and proof

For a finite undirected weighted graph \(G\), let \(s_G(X)\) be the minimum weight of a cut separating the terminals in \(X\) from the other terminals. We index the coordinates by the 127 nonempty subsets of the seven named terminals. The purifier is always on the complementary side of each cut. This is the graph model of the holographic entropy cone. [Bao et al., *The Holographic Entropy Cone*](https://arxiv.org/abs/1505.07839)

Write \(Q=V_7'\) in the sign convention \(Q\cdot s\ge 0\). Hippeläinen supplies an integer contraction map for \(Q\). The verifier checks the 10,032 words of its realizable domain, the eight terminal boundary conditions, the output ranges, and all 54,208 single-bit edges with the weights of the published inequality. To see why the edges suffice, a realizable word is an upward-closed family of pairwise intersecting left-side terminal sets. From a word \(x\) one may delete inclusion-minimal members of \(x\setminus y\) until reaching \(x\cap y\). Any member of \(y\) contained in a deleted set would force that set into \(y\). Reverse the corresponding deletion from \(y\) to \(x\cap y\) to complete a path of weighted Hamming length \(d(x,y)\). The edge checks therefore imply contraction on every pair of realizable words.

Here is the validity argument for the realizable domain. Choose the inclusion-minimal source side of each left-side minimum cut. Intersections of minimum source sides with the same pinning are minimum by cut submodularity, so inclusion-minimal choices are unique. For nested terminal sets, applying submodularity to intersection and union gives nested minimum source sides by inclusion-minimality. For disjoint terminal sets, applying posimodularity to the two set differences gives disjoint minimum source sides. Each vertex’s membership word is therefore realizable. The contraction output for an entropy term of weight \(\beta\) is an integer in \([0,\beta]\). Its \(\beta\) threshold sets are cuts separating the prescribed terminals by the boundary conditions. On each graph edge the number of crossed output thresholds is the sum of absolute changes in the output counts. It is bounded by the weighted number of crossed input cuts. Summing over graph edges proves \(Q\cdot s_G\ge 0\), hence validity on the cone.

Hippeläinen provides 125 independent tight graph entropy vectors. The graph in `witness-graph.json` has 4,743 vertices and 15,270 edges with positive integer weights. Its exact graph entropy vector satisfies

\[
Q\cdot s_G = 0,\qquad ((BF)(CG)Q-Q)\cdot s_G = 2{,}808{,}750{,}051{,}872.
\]

Here \((BF)(CG)\) relabels the named terminals while fixing the purifier. The linear functional \((BF)(CG)Q-Q\) gives zero on each of the 125 reference vectors. Thus \(s_G\) is outside their real span. The verifier also recomputes the ranks directly. The 125 reference vectors have rank 125 and the augmented matrix has rank 126 modulo each of 101, 103, and 107. A nonzero minor over any of these prime fields is a nonzero integer minor. The verifier checks full dimension 127 by taking all 127 nonempty even subsets of the eight terminals and forming a unit-capacity star on each subset. The 127 star entropy vectors have rank 127 modulo 101.

Consequently the supporting hyperplane of \(Q\) intersects the 127-dimensional cone in a face of dimension exactly 126. This proves that \(V_7'\) defines a facet.

## Worked min-cut example

Join terminals \(E,F,G\) and the purifier to one bulk vertex with unit-capacity edges, and leave \(A,B,C,D\) isolated. For any named set \(X\), let \(k=|X\cap\{E,F,G\}|\). Placing the bulk vertex on either side of the cut gives capacities \(k\) and \(4-k\), so \(s(X)=\min(k,4-k)\). In particular, \(s(E)=1\), \(s(EF)=2\), and \(s(EFG)=1\). Substitution in the printed inequality gives left and right sides of 46 and 42. This is a strict point of the supporting inequality and, together with the 126 tight vectors, also certifies ambient dimension 127.

## Replay

Run `python3 verification/verify.py` from the repository root. It uses the Python standard library and integer arithmetic. It checks file hashes, the contraction map, the star-basis rank, and all 127 minimum cuts of the new graph and of each reference graph. The graph alone suffices for replay, independently of the numerical search that produced it.

The reference coefficients, contraction map, and 125 graph models are unmodified files from Hippeläinen’s companion repository at commit `8ec61d91d6f62b469822fe5cd6d776abf19da435`. The reference repository license is included. ChatGPT 6.2 Astra constructed the exact witness. Claude 5.5 Opus independently checked the published graphs, all 127 new graph min-cuts, the rank increase, and all 50,315,496 unordered distinct pairs for the published realizable-domain contraction. [Companion repository](https://github.com/ahippelainen/unscaled-contraction-public/tree/8ec61d91d6f62b469822fe5cd6d776abf19da435) · [Claude replay](../audits/claude-v7-prime-replay.json)
