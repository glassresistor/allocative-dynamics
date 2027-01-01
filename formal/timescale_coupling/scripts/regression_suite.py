"""
Fixture-driven regression suite — Q1 M2 (validity tracking schema v1.1 binding)

Runs generator -> batch pipeline -> symbolic extractor end-to-end in a temp dir and asserts
expected counts, routing decisions, v1.1 extension validity, and schema/code enum agreement.
Any future toolchain change that breaks these contracts exits non-zero instead of silently drifting.

Usage: python scripts/regression_suite.py
"""
import json
import sys
import tempfile
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
REPO = SCRIPTS.parent                       # formal/timescale_coupling/ bundle root
CORPUS_DOCS = REPO.parent.parent / "docs"   # repo-root docs/ (merged corpus)
sys.path.insert(0, str(SCRIPTS))

import generate_fieldbridge_fixtures as gen
import batch_validity_tracking_pipeline as bvp
import symbolic_condition_extractor as sce

FAILURES = []


def check(label, condition, detail=""):
    status = "PASS" if condition else "FAIL"
    print(f"[{status}] {label}" + (f" — got: {detail}" if detail and not condition else ""))
    if not condition:
        FAILURES.append(label)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        fixtures_dir = root / "fieldbridge"

        # 1. Generator contract
        n = gen.main(str(fixtures_dir))
        check("generator produces 22 fixture dirs (M6b +3 eco; M8 +1 chem; M10 +1 Preisach; M14 +1 SMA)", n == 22, f"got {n}")

        dirs = sorted(p for p in fixtures_dir.iterdir() if p.is_dir())

        # 2. Batch pipeline contract on expanded suite (v1.0 core + v1.1 extensions)
        batch_out = root / "batch_output.json"
        result = bvp.BatchValidityTrackingPipeline().process_batch(dirs, batch_out)
        s = result["summary"]
        check("pipeline processes all fixtures", s["total_models_processed"] == 22, str(s))
        check("pipeline extracts 20/22 (2 designed failures)",
              s["successful_extractions"] == 20 and s["failed_extractions"] == 2, str(s))
        err_types = {e["error_type"] for e in result["validation_errors_log"]}
        check("designed error paths fire (json_parse_failure + missing_input)",
              {"json_parse_failure", "missing_input"} <= err_types, str(err_types))

        batch_data = json.loads(batch_out.read_text())
        models = batch_data["models"]
        check("all instances carry valid domain_classification",
              all(m.get("domain_classification") in bvp.ALLOWED_DOMAINS for m in models.values()))
        check("all instances carry valid triage_rule_features subkeys",
              all(m.get("triage_rule_features", {}).get("ontological_description_level") in bvp.ALLOWED_LEVELS
                  and m.get("triage_rule_features", {}).get("temporal_nonlocality_treatment") in bvp.ALLOWED_NONLOC
                  for m in models.values()))
        low_flags_sparse = [f for f in result["human_review_flags"]
                            if f.get("severity") == "low" and f.get("model") == "sparse_keys_model"]
        check("sparse_keys_model degrades gracefully with LOW flag (unclassified domain)", len(low_flags_sparse) >= 1,
              str(result["human_review_flags"]))
        hr = models.get("hindmarsh_rose", {})
        check("hindmarsh_rose mapped neuroscience/single_cell/none",
              hr.get("domain_classification") == "neuroscience"
              and hr.get("triage_rule_features", {}).get("ontological_description_level") == "single_cell"
              and hr.get("triage_rule_features", {}).get("temporal_nonlocality_treatment") == "none")

        # --- Q2 M4 W1 Condition 2: resolved predator-prey mapping must not drift ---
        pp = models.get("predator_prey_maturation", {})
        check("predator_preyprey triage locked population/explicit_delays (Condition 2 resolution)",
              pp.get("triage_rule_features", {}).get("ontological_description_level") == "population"
              and pp.get("triage_rule_features", {}).get("temporal_nonlocality_treatment") == "explicit_delays",
              str(pp.get("triage_rule_features")))

        # --- Q3 M6b: Step 2B branch-3 mappings locked; must not drift ---
        sch = models.get("scheffer_lake_bistability", {})
        check("scheffer_lake triage locked population/none (Step 2B branch 3, Week 10 hypothesis correction)",
              sch.get("triage_rule_features", {}).get("ontological_description_level") == "population"
              and sch.get("triage_rule_features", {}).get("temporal_nonlocality_treatment") == "none"
              and sch.get("domain_classification") == "biological_ecology",
              str(sch.get("triage_rule_features")))
        tdlee = models.get("td_lee_delayed_lake", {})
        check("td_lee triage locked population/explicit_delays (Step 2B branch 2)",
              tdlee.get("triage_rule_features", {}).get("ontological_description_level") == "population"
              and tdlee.get("triage_rule_features", {}).get("temporal_nonlocality_treatment") == "explicit_delays",
              str(tdlee.get("triage_rule_features")))
        gmm = models.get("gmm_ecosystem_hysteresis", {})
        check("gmm algebraic relation degrades honestly to unclassified/unclassified (no dynamics in formulation)",
              gmm.get("triage_rule_features", {}).get("ontological_description_level") == "unclassified"
              and gmm.get("triage_rule_features", {}).get("temporal_nonlocality_treatment") == "unclassified",
              str(gmm.get("triage_rule_features")))

        # --- Q3 M8 fill + Q4 M9 documented reclassification: Brusselator locked to v1.2 value.
        # History: v1.1 honest degradation (population/unclassified) -> v1.2 transport_mediated_memory
        # per docs/q3_m8 decision record Section 2; this contract records the POST-M9 state so any silent
        # re-reclassification fails loudly (Q5 NO-GO trigger (a)).
        bruss = models.get("brusselator_reaction_diffusion", {})
        check("brusselator locked physical_chemistry/population/transport_mediated_memory (M9 documented v1.2 reclassification)",
              bruss.get("domain_classification") == "physical_chemistry"
              and bruss.get("triage_rule_features", {}).get("ontological_description_level") == "population"
              and bruss.get("triage_rule_features", {}).get("temporal_nonlocality_treatment") == "transport_mediated_memory",
              str(bruss.get("triage_rule_features")))

        # --- Q4 M10: Preisach fixture locks the v1.2 hysteresis-operator mapping (condition C2' met:
        # formulation directly inspected, provenance in card source_provenance). Replaces the M9
        # mapping-absent guard — that guard's job is done once an assessed instance exists.
        # History: M10 bound Preisach as interdisciplinary_synthesis under v1.2 honest degradation;
        # M14b reclassified domain to materials_science (v1.3) per docs/q6_m14b decision record Candidate A.
        preis = models.get("preisach_hysteresis_operator", {})
        check("preisach locked materials_science/population/rate_independent_hysteresis_operator (M10 bind, M14b reclassification)",
              preis.get("domain_classification") == "materials_science"
              and preis.get("triage_rule_features", {}).get("ontological_description_level") == "population"
              and preis.get("triage_rule_features", {}).get("temporal_nonlocality_treatment") == "rate_independent_hysteresis_operator",
              str(preis.get("triage_rule_features")))
        check("preisach provenance wired from inspected formulation (Preisach 1935 citation present)",
              "Preisach 1935" in (preis.get("model_metadata", {}).get("citation_reference") or ""),
              preis.get("model_metadata", {}).get("citation_reference"))

        # --- Q6 M14: SMA fixture locks the SECOND user of rate_independent_hysteresis_operator,
        # satisfying the M13 n>=2 revisit condition (formulation directly inspected per C1''':
        # Xu/Solomou/Lagoudas arXiv:1812.10466, Boyd-Lagoudas lineage internal-variable model).
        # History: M14 bound SMA as interdisciplinary_synthesis under v1.2; reclassified to
        # materials_science by the same M14b decision record (documented in three places before effect).
        sma = models.get("sma_transformation_hysteresis", {})
        check("sma locked materials_science/population/rate_independent_hysteresis_operator (M14 bind, M14b reclassification)",
              sma.get("domain_classification") == "materials_science"
              and sma.get("triage_rule_features", {}).get("ontological_description_level") == "population"
              and sma.get("triage_rule_features", {}).get("temporal_nonlocality_treatment") == "rate_independent_hysteresis_operator",
              str(sma.get("triage_rule_features")))
        check("sma provenance wired from inspected formulation (arXiv:1812.10466 citation present)",
              "1812.10466" in (sma.get("model_metadata", {}).get("citation_reference") or ""),
              sma.get("model_metadata", {}).get("citation_reference"))

        # --- Q2 M4 (gate Condition 1) contracts ---
        check("content_gap_count reported in batch summary",
              isinstance(s.get("content_gap_count"), int) and s["content_gap_count"] >= 0, str(s))
        hh = models.get("hh_baseline", {})
        check("provenance wiring: hh_baseline citation_reference populated from card source_provenance",
              "Hodgkin & Huxley" in (hh.get("model_metadata", {}).get("citation_reference") or ""),
              hh.get("model_metadata", {}).get("citation_reference"))
        sk = models.get("sparse_keys_model", {})
        check("provenance degradation: sparse_keys keeps placeholder + LOW flag",
              sk.get("model_metadata", {}).get("citation_reference") == "[TO BE POPULATED]"
              and any(f.get("severity") == "low" and "source_provenance" in f.get("reason", "")
                      for f in result["human_review_flags"] if f.get("model") == "sparse_keys_model"))

        # 3. Extractor contract on same fixtures
        surfaces_out = root / "surfaces.json"
        summary = sce.main(str(fixtures_dir), str(surfaces_out))
        # Q3 M6b: new ecological classes carry no drift payloads and are not in SYMBOLIC_APPLICABLE_CLASSES,
        # so they route to not_applicable_unclassified — surface/exclusion counts unchanged from Q2.
        check("extractor computes 6 surfaces", summary["surface_computed"] == 6, str(summary))
        check("extractor routes 3 categorical exclusions (incl. explicit-delay DDE)",
              summary["categorical_exclusions"] == 3, str(summary))
        data = json.loads(surfaces_out.read_text())
        results = data["results"]

        # surfaces merge (Q2 M4 Condition 1): extractor output -> instance audits
        merged = bvp.BatchValidityTrackingPipeline().attach_symbolic_audits(models, str(surfaces_out))
        wired_models = [v for v in models.values() if "symbolic_layer_audit" in v]
        check("surfaces merge wires drift_source onto every extractable instance",
              merged == 6 and all(m.get("symbolic_layer_audit", {}).get("drift_source") for m in wired_models),
              f"wired={merged}, models_with_audit={len(wired_models)}")
        excl = results.get("fhn_explicit_delay", {})
        check("fhn_explicit_delay excluded with documented reason",
              excl.get("symbolic_layer_status") == "categorical_exclusion" and bool(excl.get("exclusion_reason")))
        surface_names = [k for k, r in results.items() if r.get("symbolic_layer_status") == "surface_computed"]
        all_have_surface = all(
            (results[n]["symbolic_analysis"]["failure_surface_solutions"]
             or results[n]["symbolic_analysis"].get("next_highest_nonzero_degree") is not None)
            for n in surface_names)
        check("every computed surface has non-empty solutions or degenerate handling", all_have_surface, str(surface_names))
        payload_models = [n for n in surface_names if results[n].get("drift_source") == "fixture_payload"]
        check("5 of 6 surfaces use fixture drift payloads; alt_location uses synthetic fallback",
              len(payload_models) == 5 and results["alt_location_model"]["drift_source"] == "synthetic_canonical_fallback",
              str(payload_models))

    # 4. Schema/code enum agreement — catches JSON-vs-constants drift loudly (the whole point of M2)
    # M9: retargeted to v1.2; M14b: retargeted to v1.3. Superseded versions kept on disk per lineage precedent.
    superseded_path = REPO / "schemas" / "validity_tracking_schema_v1_1_SUPERSEDED.json"
    check("schema v1.1 SUPERSEDED file present (lineage discipline)", superseded_path.exists())
    superseded_v12 = REPO / "schemas" / "validity_tracking_schema_v1_2_SUPERSEDED.json"
    check("schema v1.2 SUPERSEDED file present (M14b lineage, C1' reproducibility anchor)", superseded_v12.exists())
    schema_path = REPO / "schemas" / "validity_tracking_schema_v1_3.json"
    check("schema v1.3 file present", schema_path.exists())
    if schema_path.exists():
        schema = json.loads(schema_path.read_text())
        ext = schema["v1_1_non_neuronal_extensions"]
        check("schema domain enum matches pipeline constants",
              set(ext["domain_classification"]["enum"]) == bvp.ALLOWED_DOMAINS)
        enums = ext["triage_rule_features"]["enums"]
        check("schema level enum matches pipeline constants",
              set(enums["ontological_description_level"]) == bvp.ALLOWED_LEVELS)
        check("schema nonlocality enum matches pipeline constants (7-value + unclassified, M9 v1.2)",
              set(enums["temporal_nonlocality_treatment"]) == bvp.ALLOWED_NONLOC)
        # M9 evidence-bar contracts: both v1.2 F2 values still present in schema AND code under v1.3
        # (v1.3 touched only the domain axis — this check guards against accidental F2 loss during retarget).
        check("v1.2 new F2 values present in both schema and pipeline constants",
              {"transport_mediated_memory", "rate_independent_hysteresis_operator"} <= set(enums["temporal_nonlocality_treatment"])
              and {"transport_mediated_memory", "rate_independent_hysteresis_operator"} <= bvp.ALLOWED_NONLOC)
        # M9 guard retired at M10; count raised to exactly two at M14 (deliberate family growth —
        # this contract exists so any UNplanned third user fails loudly until assessed).
        check("rate_independent_hysteresis_operator used by exactly two equation classes (M14: Preisach + SMA)",
              sum(1 for v in bvp.TRIAGE_FEATURES.values() if v[1] == "rate_independent_hysteresis_operator") == 2)
        check("schema version string matches SCHEMA_VERSION",
              schema.get("schema_version") == bvp.SCHEMA_VERSION, str(schema.get("schema_version")))

    # 5. Q5 M12 doc-vs-schema agreement (condition C1''): the handbook's machine-readable sync block
    # must match schema v1.2 and pipeline constants exactly — the sync cannot itself drift silently.
    import re
    hb_path = CORPUS_DOCS / "condition_failure_discovery_methodology_handbook.md"
    check("handbook carries sync_taxonomy_json block", hb_path.exists())
    if hb_path.exists():
        m_block = re.search(r"```sync_taxonomy_json\s*(\{.*?\})\s*```", hb_path.read_text(), re.S)
        check("handbook sync block parses as JSON", m_block is not None)
        if m_block:
            blk = json.loads(m_block.group(1))
            schema_f2 = set(json.loads(schema_path.read_text())
                            ["v1_1_non_neuronal_extensions"]["triage_rule_features"]["enums"]["temporal_nonlocality_treatment"])
            check("handbook F2 enum == schema v1.2 enum == pipeline ALLOWED_NONLOC",
                  set(blk["f2_enum"]) == bvp.ALLOWED_NONLOC and set(blk["f2_enum"]) == schema_f2,
                  str(blk.get("f2_enum")))
            check("handbook Step 2B branch count == 3 (M6b resolution reflected)", blk.get("step_2b_branches") == 3,
                  str(blk.get("step_2b_branches")))
            check("handbook sync block schema_version matches SCHEMA_VERSION",
                  blk.get("schema_version") == bvp.SCHEMA_VERSION, str(blk.get("schema_version")))
    syn_path = CORPUS_DOCS / "cross_model_synthesis_condition_failure.md"
    check("synthesis doc carries Q5 M12 dated sync note", syn_path.exists()
          and "DATED SYNC NOTE — Q5 M12" in syn_path.read_text())

    print()
    if FAILURES:
        print(f"REGRESSION FAILED: {len(FAILURES)} check(s): {FAILURES}")
        sys.exit(1)
    print("REGRESSION PASSED: all contracts hold")


if __name__ == "__main__":
    main()
