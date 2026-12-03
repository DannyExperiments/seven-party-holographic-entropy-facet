#!/bin/sh
set -eu

cd -- "$(dirname -- "$0")"
lean_bin=${LEAN_BIN:-${ELAN_HOME:-"$HOME/.elan"}/toolchains/leanprover--lean4---v4.30.0/bin/lean}
if [ ! -x "$lean_bin" ]; then
  printf 'Point LEAN_BIN at an installed Lean 4.30.0 executable.\n' >&2
  exit 1
fi
version=$("$lean_bin" --version)
case "$version" in
  "Lean (version 4.30.0,"*) printf '%s\n' "$version" ;;
  *) printf 'Expected Lean 4.30.0. Found %s\n' "$version" >&2; exit 1 ;;
esac

python3 generate_data.py --check
build=$(mktemp -d)
trap 'rm -f "$build/CertificateData.olean"; rmdir "$build"' 0
"$lean_bin" -DwarningAsError=true -j1 -o "$build/CertificateData.olean" CertificateData.lean
LEAN_PATH="$build" "$lean_bin" -DwarningAsError=true -j1 FacetWitness.lean
