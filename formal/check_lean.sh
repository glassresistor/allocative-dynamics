#!/usr/bin/env bash
# Helper: compile a standalone Lean file against the repo's cached Mathlib oleans.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
lp=$(find "$root/.lake/packages" -maxdepth 5 -type d -path '*/.lake/build/lib' | paste -sd:)
export LEAN_PATH="$lp:$root/formal/.lake/build/lib"
exec "$root/lean_local" "$@"
