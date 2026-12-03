# Reproduce the exact proof certificate

From the repository root, use an existing Python 3.9 or newer interpreter.

```sh
python3 verification/verify.py
```

The verifier uses only the Python standard library. It checks the pinned input bytes, independently regenerates the realizable domain, checks the contraction and full-dimensional star family, and recomputes every exact graph entropy vector used in the rank calculation. It checks rank modulo 101, 103, and 107. Each nonzero modular minor certifies a nonzero integer minor.

The expected final results are `Q = 0`, `W = 2808750051872`, and a rank increase from 125 to 126 modulo all three primes. The main calculation is load-bearing. It does not require the numerical search that discovered the graph. [Witness and verifier](verification/README.md)

Run `bash formalization/check.sh` with an installed Lean 4.30.0 toolchain to replay the linear certificate in Lean. The script regenerates the input literals and reports each checked theorem’s axioms. [Lean scope and inputs](formalization/README.md)

The root `SHA256SUMS.txt` fixes this repository snapshot. The separate list in `verification/SHA256SUMS` fixes the inputs that determine the exact calculation.
