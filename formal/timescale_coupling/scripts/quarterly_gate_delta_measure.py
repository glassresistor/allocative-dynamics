"""
Quarterly Gate Delta Measure — Q1 M3 (Automation Deepening gate)

Measures whether the automated toolchain actually reduces manual effort versus the Week 8-12
manual assessment baseline, using PRE-REGISTERED criteria fixed below BEFORE any measurement run.
No post-hoc threshold shopping: if a criterion fails, the gate document records NO-GO/defer rather
than adjusting constants after seeing results (verification-first discipline standard).

Usage: python scripts/quarterly_gate_delta_measure.py [output_json]
Default output: docs/q1_m3_gate_measurements.json
"""
import json
import sys
import tempfile
import time
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
BUNDLE = SCRIPTS.parent                      # formal/timescale_coupling/
CORPUS_DOCS = BUNDLE.parent.parent / "docs"  # repo-root docs/ (merged corpus)
sys.path.insert(0, str(SCRIPTS))

import generate_fieldbridge_fixtures as gen
import batch_validity_tracking_pipeline as bvp

# ---- PRE-REGISTERED GATE CRITERIA (fixed before measurement run) ----
MIN_AUTO_FIELD_RATE = 0.70      # fraction of leaf fields not requiring human review markers
MAX_HIGH_FLAGS_FROM_SCHEMA = 0  # HIGH-severity flags attributable to schema validation alone
                                 # (input-error fixtures malformed_json_model/no_card_model excluded)
MAX_SECONDS_PER_FIXTURE = 5.0   # wall-clock batch processing budget per fixture directory

# Baseline proxy: manual assessment artifacts authored across Week 8-12 sessions.
# Explicit list (was a docs/*transfer_assessment* glob when this program lived in its
# own directory): keeps the baseline set frozen against corpus growth — e.g. the
# cross-system doc 56_phase_c_transfer_assessment.md must NOT enter this census.
BASELINE_DOCS = sorted(CORPUS_DOCS / n for n in [
    "chemical_oscillator_diffusive_coupling_transfer_assessment.md",
    "izhikevich_transfer_assessment.md",
    "jansen_rit_transfer_assessment.md",
    "laser_delay_feedback_transfer_assessment.md",
    "predator_prey_maturation_delay_transfer_assessment.md",
    "wilson_cowan_transfer_assessment.md",
]) + [CORPUS_DOCS / "cross_model_synthesis_condition_failure.md"]

PROXY_CAVEAT = ("lines/bytes are a directional proxy for manual authoring effort, not a time measurement; "
                "Week 8-12 assessments were hand-written across multiple sessions with interactive review")


def walk_leaves(obj):
    if isinstance(obj, dict):
        for v in obj.values():
            yield from walk_leaves(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from walk_leaves(v)
    else:
        yield obj


def count_review_markers(node):
    """Count dict subtrees flagged _REQUIRES_HUMAN_REVIEW (each = one field slot needing human attention)."""
    n = 0
    if isinstance(node, dict):
        if node.get("_REQUIRES_HUMAN_REVIEW") is True:
            n += 1
        for v in node.values():
            n += count_review_markers(v)
    elif isinstance(node, list):
        for v in node:
            n += count_review_markers(v)
    return n


def content_gap_fields(instance):
    """Leaf strings that are structurally populated but semantically empty — honest residual manual surface."""
    gaps = 0
    for leaf in walk_leaves(instance):
        if isinstance(leaf, str) and (leaf == "" or leaf.startswith("[TO BE POPULATED]")):
            gaps += 1
    return gaps


def main():
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else CORPUS_DOCS / "q1_m3_gate_measurements.json"

    with tempfile.TemporaryDirectory() as tmp:
        fixtures_dir = Path(tmp) / "fieldbridge"
        n_fixtures = gen.main(str(fixtures_dir))
        dirs = sorted(p for p in fixtures_dir.iterdir() if p.is_dir())

        t0 = time.perf_counter()
        result = bvp.BatchValidityTrackingPipeline().process_batch(dirs, Path(tmp) / "batch_output.json")
        elapsed = time.perf_counter() - t0

        batch_data = json.loads((Path(tmp) / "batch_output.json").read_text())
        models = batch_data["models"]

    total_leaves = sum(sum(1 for _ in walk_leaves(m)) for m in models.values())
    total_markers = sum(count_review_markers(m) for m in models.values())
    total_gaps = sum(content_gap_fields(m) for m in models.values())
    auto_rate = 1.0 - (total_markers / max(1, total_leaves))

    known_input_errors = {"malformed_json_model", "no_card_model"}
    high_from_schema = [f for f in result["human_review_flags"]
                        if f.get("severity") == "high" and f.get("model") not in known_input_errors]
    low_flags = sum(1 for f in result["human_review_flags"] if f.get("severity") == "low")

    sec_per_fixture = elapsed / max(1, n_fixtures)

    baseline_lines = 0
    baseline_bytes = 0
    baseline_files = 0
    for p in BASELINE_DOCS:
        if p.exists():
            baseline_files += 1
            baseline_lines += sum(1 for _ in open(p, encoding="utf-8", errors="replace"))
            baseline_bytes += p.stat().st_size

    measurements = {
        "automation": {
            "fixtures_processed": n_fixtures,
            "successful_extractions": result["summary"]["successful_extractions"],
            "total_leaf_fields_across_instances": total_leaves,
            "human_review_marker_count": total_markers,
            "auto_field_rate_proxy": round(auto_rate, 4),
            "content_gap_fields_empty_or_todo": total_gaps,
            "high_flags_from_schema_validation": len(high_from_schema),
            "low_severity_flag_count": low_flags,
            "wall_clock_seconds_total": round(elapsed, 3),
            "seconds_per_fixture": round(sec_per_fixture, 4),
        },
        "manual_baseline_proxy": {
            "assessment_documents": baseline_files,
            "total_lines": baseline_lines,
            "total_bytes": baseline_bytes,
            "caveat": PROXY_CAVEAT,
        },
        "preregistered_criteria": {
            "min_auto_field_rate": MIN_AUTO_FIELD_RATE,
            "max_high_flags_from_schema": MAX_HIGH_FLAGS_FROM_SCHEMA,
            "max_seconds_per_fixture": MAX_SECONDS_PER_FIXTURE,
        },
    }

    c1 = auto_rate >= MIN_AUTO_FIELD_RATE
    c2 = len(high_from_schema) <= MAX_HIGH_FLAGS_FROM_SCHEMA
    c3 = sec_per_fixture <= MAX_SECONDS_PER_FIXTURE
    measurements["criterion_results"] = {
        "auto_field_rate_pass": c1,
        "schema_high_flags_pass": c2,
        "speed_budget_pass": c3,
        "overall_gate": c1 and c2 and c3,
    }

    out_path.write_text(json.dumps(measurements, indent=2))
    print(json.dumps(measurements, indent=2))
    print(f"\nGATE OVERALL: {'PASS' if measurements['criterion_results']['overall_gate'] else 'FAIL'} "
          f"(measurements written to {out_path})")


if __name__ == "__main__":
    main()
