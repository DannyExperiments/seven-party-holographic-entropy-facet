# Lean certificate checks

This Lean 4.30.0 development checks the integer arithmetic and the separating-functional argument for Hippeläinen’s seven-party inequality Q = V7′. It uses only the Lean standard library.

| Lean theorem | Verified statement |
| --- | --- |
| `V7Prime.witness_tight` | Q · s = 0 on the frozen witness vector. |
| `V7Prime.witness_separator` | W · s = 2,808,750,051,872, where W = (BF)(CG)Q − Q. |
| `V7Prime.not_in_scaled_integer_span` | A linear form that vanishes on a family and is nonzero on a vector excludes every nonzero integer multiple of that vector from the family's integer span. |

The finite equalities use Lean’s definitional reduction with `rfl` and `decide`. [Axiom transcript](AXIOMS.txt)

[CertificateData.lean](CertificateData.lean) stores the exact integer literals for Q and the witness entropy vector. [generate_data.py](generate_data.py) regenerates these literals from the hashed verification artifacts. Lean takes the witness entropy vector as input. Coordinates 0 through 127 are indexed by subset masks, with the empty set at coordinate 0. The Lean function extends the vector by zero at larger indices.

The 125 reference-vector dot checks, graph-to-entropy computations, contraction validity, rank and the passage to the holographic cone’s facet criterion are covered by the [computational certificate](../verification/README.md) and the [mathematical proof](../proof/PROBLEM_AND_PROOF.md). The formal separation theorem expresses the abstract integer argument used for the rank extension. Clearing denominators to interpret it over the rationals, and the passage from rational to real matrix rank, are mathematical steps outside the Lean development.

## Replay

From the repository root, with Python 3 and the pinned toolchain already installed:

```sh
sh formalization/check.sh
```

The script looks for Lean 4.30.0 in the installed Elan toolchains. Set `LEAN_BIN` to the path of an existing standalone installation if needed. It checks the generated source against the inputs, compiles in a temporary directory and prints the theorem dependencies. The script performs no dependency fetch.
