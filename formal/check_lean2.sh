#!/usr/bin/env bash
# Helper: compile a standalone Lean file against the repo's cached Mathlib oleans.
set -euo pipefail
base="$(cd "$(dirname "$0")" && pwd)"   # formal/
root="$base/.."
lb=$(find "$base/.lake/packages" -maxdepth 5 -type d -path '*/.lake/build/lib' | paste -sd:)
export LEAN_PATH="$lb:$base/.lake/build/lib"
if [[ -n "${LEAN_BIN:-}" ]]; then exec "$LEAN_BIN" "$@"; fi
if [[ -x "$root/lean_local" ]]; then exec "$root/lean_local" "$@"; fi
lean_bin=$(find "$root/.elan/toolchains" -maxdepth 4 -type f -path '*/bin/lean' | head -n1)
exec "$lean_bin" "$@"
