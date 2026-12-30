#!/bin/bash
# bash lean.sh   (colle exemple.lean a la suite de ../lean/Volcano.lean, puis verifie)
D="$(cd "$(dirname "$0")" && pwd)"; export PATH=~/.elan/toolchains/leanprover--lean4---v4.27.0/bin:$PATH
T=$(mktemp -d); cat "$D/../lean/Volcano.lean" "$D/exemple.lean" > "$T/Tout.lean"
cd "${MATHLIB:-$HOME/mathlib}" && lake env lean "$T/Tout.lean" | sed "s#$T/##"
