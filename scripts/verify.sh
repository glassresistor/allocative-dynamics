#!/usr/bin/env bash
# =============================================================================
# Verification gate — Allocative Dynamics corpus
#
# Runs (1) the Lean proof build and (2) every cheap deterministic simulation,
# each writing its tracked artifacts IN PLACE, then diffs ONLY those artifact
# paths against HEAD. Nothing regressed -> byte-identical reproduction -> no diff.
# Something regressed            -> changed numbers show up as modified files,
#                                    clearly visible in `git status` / CI logs.
#
# Usage:  bash scripts/verify.sh [--no-lean] [--no-sims] [--require-lean]
# Exit:   0 = all checks passed; 1 = at least one FAIL; 2 = bad usage.
# =============================================================================
set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT" || exit 2
PYTHON="${PYTHON:-python3}"

RUN_LEAN=1; RUN_SIMS=1; REQUIRE_LEAN=0
for arg in "$@"; do
  case "$arg" in
    --no-lean)       RUN_LEAN=0 ;;
    --no-sims)       RUN_SIMS=0 ;;
    --require-lean)  REQUIRE_LEAN=1 ;;
    -h|--help)       sed -n '2,16p' "${BASH_SOURCE[0]}"; exit 0 ;;
    *) echo "verify.sh: unknown flag '$arg'" >&2; exit 2 ;;
  esac
done

FAILURES=0; WARNINGS=0; FAILED_NAMES=""
LOGFILE="$(mktemp)"
cleanup() { rm -f "$LOGFILE"; }
trap cleanup EXIT

pass() { printf '  [PASS] %-46s %ss\n' "$1" "${2:-}"; }
warn() { WARNINGS=$((WARNINGS+1)); printf '  [WARN] %s\n' "$1"; }
skip() { printf '  [SKIP] %-46s (%s)\n' "$1" "$2"; }
fail() {
  FAILURES=$((FAILURES+1)); FAILED_NAMES="${FAILED_NAMES}$1, "
  printf '  [FAIL] %-46s %ss (exit %d)\n' "$1" "${2:-}" "$3"
  echo "---- $1 output ----"; tail -30 "$LOGFILE"; echo "------------------------"
}

# run_check <name> <cmd...>
run_check() {
  local name="$1"; shift
  local t0=$SECONDS
  "$@" >"$LOGFILE" 2>&1
  local rc=$?
  if [ $rc -eq 0 ]; then pass "$name" "$((SECONDS-t0))"
  else fail "$name" "$((SECONDS-t0))" $rc; fi
}

echo "== Verification gate @ $(date '+%Y-%m-%d %H:%M:%S') =="

# ---------------------------------------------------------------- Lean proofs
if [ "$RUN_LEAN" = 1 ]; then
  if command -v lake >/dev/null 2>&1; then
    run_check "lean: lake build (proofs compile)" bash -c 'cd formal && lake build'
  elif [ -x "$REPO_ROOT/.leanenv/bin/lake" ] && [ -d "$REPO_ROOT/.elan/toolchains" ]; then
    export ELAN_HOME="$REPO_ROOT/.elan"
    export PATH="$REPO_ROOT/.leanenv/bin:$PATH"
    run_check "lean: lake build (proofs compile)" bash -c 'cd formal && lake build'
  elif [ "$REQUIRE_LEAN" = 1 ]; then
    fail "lean: proofs compile" 0 2; echo "      --require-lean given but no lake on PATH" >&2
  else
    skip "lean: lake build (proofs compile)" "no lake on PATH"
  fi
fi

# ------------------------------------------------------------ corpus link gate (cheap, always)
run_check "corpus: internal links resolve (check_corpus.py)" "$PYTHON" scripts/check_corpus.py
run_check "ledger: claims.yaml matches its sources"          "$PYTHON" scripts/build_claims.py --check
run_check "notation: one meaning per symbol (docs/42 §1)"    "$PYTHON" scripts/check_notation.py corpus
run_check "paths: merged-layout ref audit (link_audit.py)"   "$PYTHON" formal/timescale_coupling/scripts/link_audit.py
run_check "artifacts: committed PDFs carry current notation"  "$PYTHON" scripts/check_notation.py --artifacts

# ------------------------------------------------- formal: nesting/type framework
run_check "formal: nesting type framework (A–I)"   "$PYTHON" formal/nesting_type_framework.py
run_check "formal: threshold-formula audit"        "$PYTHON" formal/audit_threshold_formulas.py

# ------------------------------------------------------- cheap deterministic sims
if [ "$RUN_SIMS" = 1 ]; then
  run_check "sim: digital twin (digital_maps.py)"            "$PYTHON" digital_maps.py
  run_check "sim: U6 discriminator harness"                  "$PYTHON" u6_discriminator/u6_harness.py
  run_check "sim: symbolic verification (sympy)"             "$PYTHON" formal/symbolic_verification.py
  run_check "formal: W2-basin minority lemma (deterministic, no artifacts)" "$PYTHON" formal/scad_w2_basin_lemma.py
  run_check "formal: classical-sampling feasibility envelope (no artifacts)" "$PYTHON" formal/scad_classical_sampling_feasibility.py
  run_check "sim: study 26 interleaved-trace phase diagram (fixed seeds)" "$PYTHON" formal/scad_trace_interleaving.py
  run_check "sim: study 27 ownership-aware gating falsifier (fixed seeds)" "$PYTHON" formal/scad_ownership_gating.py
  run_check "formal: window-closure exact-rational bound (Claim A)" "$PYTHON" formal/scad_window_closure_bound.py
  run_check "formal: singularity/degenerate-limit audit [EXPLORATORY]" "$PYTHON" formal/scad_singularities_audit.py
  run_check "sim: study 28 gate-removal ablation (fixed seeds, consistency-gated)" "$PYTHON" formal/scad_study28_gate_removal.py
  run_check "sim: study 29 gate-mechanism decomposition (fixed seeds)" "$PYTHON" formal/scad_study29_gate_mechanism.py
  run_check "sim: stage B body+NSN learning arms (~4-15 s)"   "$PYTHON" scad_life/experiments/run_stage_b.py
  run_check "sim: study 7b provenance sensitivity (fixed seed)" "$PYTHON" falsification_studies/study7b_provenance_sensitivity.py
  run_check "sim: study 13a drift-shape testbed (<2 s, fixed seeds)" "$PYTHON" falsification_studies/study13a_drift_shape.py
  run_check "sim: study 13b WBE non-discrimination demo (fixed seed)" "$PYTHON" falsification_studies/study13b_wbe_nondiscrimination.py
  run_check "sim: study 14 alpha joint parametric fit (committed data)" "$PYTHON" falsification_studies/study14_alpha_joint_fit.py
  run_check "sim: study 20 fragment separation dry run (exact rationals, deterministic)" "$PYTHON" falsification_studies/study20_fragment_separation.py
  run_check "sim: study 21 aggregate-substitution map (Theorem B inversion, deterministic)" "$PYTHON" falsification_studies/study21_aggregate_substitution.py
  run_check "sim: study 23 RG fixed-ray + defect-mass invariants (<1 s, deterministic)" "$PYTHON" falsification_studies/study23_rg_fixed_ray_defect_class.py
  run_check "sim: study 24 channel-fidelity identity + DPI under nesting (~1 s, deterministic)" "$PYTHON" falsification_studies/study24_channel_fidelity.py
  run_check "sim: study 25 reflection-error sweep on truncated hierarchies (<1 s, exact rationals)" "$PYTHON" falsification_studies/study25_reflection_error.py
fi

# ------------------------------------- regression gate vs committed artifacts ----
# Only the paths these sims write are compared — unrelated edits elsewhere in
# the tree (e.g. docs being drafted) must never masquerade as regressions.
GATE_PATHS=(results digital_maps_trace.png u6_discriminator)
if [ "$RUN_SIMS" = 1 ]; then
  changed="$(git diff --name-only -- "${GATE_PATHS[@]}" || true)"
  data_drift="$(echo "$changed" | grep -E '\.(csv|json|md)$' || true)"
  png_drift="$(echo "$changed" | grep -E '\.png$' || true)"
  untracked_new="$(git ls-files --others --exclude-standard "${GATE_PATHS[@]}" 2>/dev/null | grep -E '\.(csv|json|md)$' || true)"

  if [ -n "$data_drift" ]; then
    fail "regression gate: data drift vs committed artifacts" 0 1
    echo "$data_drift" | sed 's/^/      M /'
    echo "      inspect with: git diff -- <file>"
  elif [ -n "$png_drift" ]; then
    warn "regression gate: plot bytes differ (rendering noise?) — not a failure"
    echo "$png_drift" | sed 's/^/      M /'
  else
    pass "regression gate: sims reproduce committed artifacts" 0
  fi
  if [ -n "$untracked_new" ]; then
    echo "note: new untracked result files (not a failure):"
    echo "$untracked_new" | sed 's/^/      + /'
  fi
fi

echo
echo "== Summary =="
if [ $FAILURES -gt 0 ]; then
  echo "VERIFICATION FAILED — $FAILURES failing check(s), $WARNINGS warning(s)"
  echo "failed: ${FAILED_NAMES%, }"
  echo "regressions are visible in git status / the diff lines above"
  exit 1
fi
echo "ALL CHECKS PASSED${WARNINGS:+ ($WARNINGS warning(s))}"
exit 0
