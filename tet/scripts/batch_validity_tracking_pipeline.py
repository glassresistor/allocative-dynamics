"""
Automated Validity Tracking Instance Generation Pipeline — Week 11 Day 1-2
Extend Week 8 Day 3-4 FieldBridgeConditionExtractor prototype to handle multi-model batch processing 
enabling programmatic population of validity_tracking_instances.yaml entries from FieldBridge output 
directories without manual intervention including error handling for schema validation failures and 
graceful degradation when variant-specific fields cannot be auto-populated requiring human review flagging.

BUG FIX APPLIED: found_path variable scoping issue resolved by initializing with primary path before 
existence check to prevent UnboundLocalError when card_json_path exists at expected location.
"""
import json
import sys  # BUGFIX Q3 M6b: __main__ block calls sys.exit(0) but module never imported sys
from typing import Dict, List, Any, Optional, Tuple
from pathlib import Path

# --- v1.3 schema constants (mirror schemas/validity_tracking_schema_v1_3.json;
#     regression_suite.py cross-checks JSON-vs-constants agreement so drift breaks loudly) ---
SCHEMA_VERSION = "validity-tracking/v1.3"  # M14b enactment per docs/q6_m14b decision record; v1.2 SUPERSEDED (lineage precedent)
# M14b (Q6): materials_science added per Candidate A of the v1.3 decision record — n=2 assessed
# instances with inspected formulations (Preisach M10, SMA M14) satisfied the M13 revisit condition.
ALLOWED_DOMAINS = {"neuroscience", "engineering_physics", "biological_ecology", "physical_chemistry",
                   "interdisciplinary_synthesis", "materials_science", "unclassified"}
ALLOWED_LEVELS = {"single_cell", "population", "unclassified"}
# M9 (Q4): two evidenced values added per v1.2 decision record — transport_mediated_memory (Brusselator/BZ,
# Week 8 emergent refinement) and rate_independent_hysteresis_operator (M7 materials verification; enum-present
# but mapping-absent until M10 adds an assessed fixture with inspected-formulation provenance).
ALLOWED_NONLOC = {"none", "discrete_events", "implicit_memory", "explicit_delays", "implicit_delay_architecture",
                  "transport_mediated_memory", "rate_independent_hysteresis_operator", "unclassified"}

# Deterministic equation_class -> domain mapping per Week 8-12 assessment attributions.
DOMAIN_MAP = {
    "smooth_conductance_based_ode": "neuroscience",
    "smooth_ode_geometric_abstraction": "neuroscience",
    "smooth_bursting_ode": "neuroscience",
    "hybrid_discontinuous_system": "neuroscience",
    "population_mean_field_description": "neuroscience",
    "implicit_delay_neural_mass": "neuroscience",
    "explicit_delay_differential_equation": "interdisciplinary_synthesis",  # DDE territory, Week 8 Lang-Kobayashi precedent
    "delayed_feedback_dynamical_system": "engineering_physics",            # laser, Week 8 assessment
    "population_delay_dynamical_system": "biological_ecology",              # predator-prey, Week 8 assessment
    # Q3 M6b: ecological resilience thresholds domain (docs/q3_m6_*.md)
    "population_memory_free_ode": "biological_ecology",                     # Scheffer shallow-lake bistability class
    "population_explicit_delay_dynamical_system": "biological_ecology",      # TD-LEE delayed-feedback lake class
    "algebraic_state_response_relation": "interdisciplinary_synthesis",      # GMM hysteresis relation; not an ODE/DDE system at all
    "reaction_diffusion_pde_system": "physical_chemistry",                   # Brusselator/BZ class, Q3 M8 corpus-gap fill (Week 8 assessment)
    # Q4 M10: classical Preisach operator. Under v1.2 this wore interdisciplinary_synthesis as honest
    # degradation (no materials value existed; canonical treatment spans ferromagnetism -> general
    # hysteresis theory -> soil/SMA/geophysical applications).
    # M14b DOCUMENTED reclassification per docs/q6_m14b_schema_v1_3_candidates_decision.md Candidate A:
    # domain now materials_science (v1.3). Pre-v1.3 artifacts stay unrelabeled per condition C1' extended.
    "rate_independent_hysteresis_operator_class": "materials_science",
    # Q6 M14: SMA internal-variable constitutive model (Boyd-Lagoudas lineage, arXiv:1812.10466).
    # Same v1.2 degradation history as Preisach; reclassified to materials_science under the same
    # M14b decision record and v1.3 changelog (documented in three places before effect).
    "sma_internal_variable_hysteresis_ode": "materials_science",
}

# Two-feature triage inputs per cross_model_synthesis_condition_failure.md Section 2.
TRIAGE_FEATURES = {
    "smooth_conductance_based_ode": ("single_cell", "none"),
    "smooth_ode_geometric_abstraction": ("single_cell", "none"),
    "smooth_bursting_ode": ("single_cell", "none"),
    "hybrid_discontinuous_system": ("single_cell", "discrete_events"),       # spike threshold crossing, Week 9/12
    "population_mean_field_description": ("population", "implicit_memory"),  # Wilson-Cowan per Week 12 table
    "implicit_delay_neural_mass": ("population", "implicit_delay_architecture"),  # Jansen-Rit distinction, Week 12
    "explicit_delay_differential_equation": ("single_cell", "explicit_delays"),
    "delayed_feedback_dynamical_system": ("single_cell", "explicit_delays"),  # cavity round-trip; single-component level
    # RESOLVED Q2 M4 W1 Condition 2 (docs/q2_m4_w1_condition2_triage_resolution.md): predator-prey
    # maturation lag is an explicit point/distributed delay written in the equation itself
    # (D(λ)=λ+d−e·c̄N*·e^{−λτ}); the "analogous to Jansen-Rit" phrasing applies only at ontological
    # level, not to delay treatment. Mapping locked: population/explicit_delays.
    "population_delay_dynamical_system": ("population", "explicit_delays"),
    # Q3 M6b Step 2B branch-3 resolutions (docs/q3_m6b_full_assessment.md):
    # memory-free population-level bistable dynamics -> direct transfer with domain-vocabulary substitution
    "population_memory_free_ode": ("population", "none"),                   # Scheffer class: hysteresis = state path-dependence, not temporal nonlocality
    "population_explicit_delay_dynamical_system": ("population", "explicit_delays"),  # TD-LEE: explicit lags in feedback loops
    # GMM is an algebraic response relation x=f(Y) with no time argument — F1/F2 features do not apply;
    # recorded as unclassified/unclassified so the schema degrades honestly instead of forcing a wrong label.
    "algebraic_state_response_relation": ("unclassified", "unclassified"),
    # Q3 M8: Brusselator/BZ reaction-diffusion. F1=population (spatially distributed concentrations,
    # not single-cell mechanistic). Under v1.1 the handbook's emergent 'transport-mediated effective memory'
    # category had no enum value, so it degraded honestly to unclassified + LOW flag.
    # M9 (Q4) DOCUMENTED reclassification per docs/q3_m8 decision record Section 2 + v1.2 changelog:
    # F2 now transport_mediated_memory — temporal nonlocality is spatial via the Laplacian coupling,
    # NOT time-lagged arguments (explicit_delays would be wrong). Pre-v1.2 artifacts stay unrelabeled
    # per condition C1' (supersession lineage, not retroactive edit).
    "reaction_diffusion_pde_system": ("population", "transport_mediated_memory"),
    # Q4 M10: first user of the v1.2 rate_independent_hysteresis_operator value, per condition C2'
    # (formulation directly inspected: Preisach 1935 relay hysteron R_(alpha,beta) history-dependent
    # output; continuous superposition y(t)=∬ mu(alpha,beta) R x(t); no ODE drift exists — the memory
    # state IS the constitutive law). F1=population is a schema-compression approximation: macroscopic
    # response aggregated over a distribution of hysterons/domains matches the handbook's population-level
    # definition (collective variables replacing explicit unit description), though M7 noted the ideal
    # category would be a dedicated materials row — flagged for future handbook update, not forced here.
    "rate_independent_hysteresis_operator_class": ("population", "rate_independent_hysteresis_operator"),
    # Q6 M14: second user of the v1.2 rate_independent_hysteresis_operator value, per condition C1'''
    # (formulation directly inspected: Xu/Solomou/Lagoudas arXiv:1812.10466 — G(sigma,T,Υ) with
    # Υ={eps_t, eps_p, beta, xi}; eps_t-dot = Lambda*xi_dot switching forward/reverse on sign of
    # xi_dot; smooth hardening f(xi) regularizes the transformation plateau WITHOUT introducing rate
    # dependence; no time-lagged arguments, no memory kernels over time integrals, no transport terms).
    # F1=population: same documented schema-compression approximation as Preisach (macroscopic continuum
    # response aggregated over microstructure/variants); candidate B evaluation queued with candidate A.
    "sma_internal_variable_hysteresis_ode": ("population", "rate_independent_hysteresis_operator"),
}

class BatchValidityTrackingPipeline:
    """Multi-model batch processing pipeline with graceful degradation and human review flagging."""
    
    def __init__(self):
        self.validation_errors_log: List[Dict[str, Any]] = []
        self.human_review_flags: List[Dict[str, Any]] = []
        # v1.1: record which schema version governed this run; unreadable file is noted not fatal
        # (built-in constants above mirror the JSON and regression suite enforces agreement)
        self.schema_version_in_use = SCHEMA_VERSION
        try:
            schema_path = Path(__file__).resolve().parent.parent / "schemas" / "validity_tracking_schema_v1_3.json"
            with open(schema_path, "r", encoding="utf-8") as f:
                loaded = json.load(f)
            self.schema_version_in_use = loaded.get("schema_version", SCHEMA_VERSION)
        except (OSError, json.JSONDecodeError):
            self.human_review_flags.append({"model": "__pipeline__",
                                            "reason": "Schema file unreadable; using built-in schema constants",
                                            "severity": "low"})
        
    def validate_against_schema(self, instance_data: Dict[str, Any], model_name: str) -> Tuple[bool, Optional[str]]:
        """Validate generated instance against schema requirements with graceful degradation."""
        required_top_level = ["model_metadata", "three_level_inquiry_status", 
                              "transfer_assessment_verdicts", "toolchain_compatibility_status"]
        missing_fields = [f for f in required_top_level if f not in instance_data or instance_data[f] is None]
        
        if missing_fields:
            error_msg = f"{model_name}: Missing required top-level fields {missing_fields}"
            self.validation_errors_log.append({"model": model_name, "error_type": "missing_field", "details": error_msg})
            for field in missing_fields:
                instance_data[field] = {"_PLACEHOLDER_MISSING": True, "_REQUIRES_HUMAN_REVIEW": True}
            self.human_review_flags.append({"model": model_name, "reason": f"Missing fields: {missing_fields}", "severity": "high"})
            return False, error_msg
        
        level_keys = ["level_1_approximate_law_failure", "level_2_numerical_test_gap", "level_3_abandonment_rule_evaluation"]
        for level_key in level_keys:
            if level_key not in instance_data["three_level_inquiry_status"]:
                error_msg = f"{model_name}: Missing inquiry level '{level_key}'"
                self.validation_errors_log.append({"model": model_name, "error_type": "missing_nested_field", "details": error_msg})
                instance_data["three_level_inquiry_status"][level_key] = {"_PLACEHOLDER_MISSING": True, "_REQUIRES_HUMAN_REVIEW": True}
                self.human_review_flags.append({"model": model_name, "reason": f"Missing level: {level_key}", "severity": "medium"})

        # --- v1.1 non-neuronal extension checks (graceful degradation: LOW severity, never hard failure) ---
        domain = instance_data.get("domain_classification")
        if domain not in ALLOWED_DOMAINS:
            self.validation_errors_log.append({"model": model_name, "error_type": "v1_1_extension_invalid",
                                               "details": f"domain_classification '{domain}' not in schema enum"})
            instance_data["domain_classification"] = {"_PLACEHOLDER_INVALID": True, "_REQUIRES_HUMAN_REVIEW": True}
            self.human_review_flags.append({"model": model_name, "reason": "Invalid domain_classification", "severity": "low"})
        elif domain == "unclassified":
            # Valid escape-hatch value but signals source card lacked equation_class — flag honestly
            self.human_review_flags.append({"model": model_name,
                                            "reason": "domain unclassified (source card lacks equation_class)",
                                            "severity": "low"})

        triage = instance_data.get("triage_rule_features") or {}
        for subkey, allowed in (("ontological_description_level", ALLOWED_LEVELS),
                                ("temporal_nonlocality_treatment", ALLOWED_NONLOC)):
            val = triage.get(subkey)
            if val not in allowed:
                self.validation_errors_log.append({"model": model_name, "error_type": "v1_1_extension_invalid",
                                                   "details": f"triage_rule_features.{subkey} '{val}' not in schema enum"})
                instance_data.setdefault("triage_rule_features", {})[subkey] = {"_PLACEHOLDER_INVALID": True}
                self.human_review_flags.append({"model": model_name, "reason": f"Invalid triage feature {subkey}", "severity": "low"})

        # symbolic_layer_audit: if-present-then-check only — extractor-side concern; absence is the
        # documented normal state when extractor not run (schema changelog), so no flag fabricated here
        audit = instance_data.get("symbolic_layer_audit")
        if audit is not None and "drift_source" not in audit:
            self.human_review_flags.append({"model": model_name,
                                            "reason": "symbolic_layer_audit present but missing drift_source",
                                            "severity": "low"})

        return True, None
    
    def process_single_model_directory(self, model_dir: Path) -> Optional[Dict[str, Any]]:
        """Process single FieldBridge output directory attempting automatic field population."""
        # BUG FIX: Initialize found_path before existence check to prevent UnboundLocalError
        card_json_path = model_dir / "build" / "card.json"
        found_path = card_json_path  # Always initialize with primary path first
        
        if not card_json_path.exists():
            alt_paths = [model_dir / "card.json", model_dir / "output" / "card.json"]
            found_path = None
            for alt in alt_paths:
                if alt.exists():
                    found_path = alt
                    break
            if not found_path:
                self.validation_errors_log.append({"model": str(model_dir.name), "error_type": "missing_input", 
                                                   "details": f"No card.json found in {model_dir}"})
                return None
        
        try:
            with open(found_path, 'r', encoding='utf-8') as f:
                card_data = json.load(f)
            model_name = model_dir.name
            result = self._build_schema_compliant_instance(model_name, card_data)
            is_valid, _ = self.validate_against_schema(result, model_name)
            return result
        except json.JSONDecodeError as e:
            self.validation_errors_log.append({"model": str(model_dir.name), "error_type": "json_parse_failure", "details": str(e)})
            self.human_review_flags.append({"model": str(model_dir.name), "reason": f"Invalid JSON: {e}", "severity": "high"})
            return None
        except Exception as e:
            self.validation_errors_log.append({"model": str(model_dir.name), "error_type": "unexpected_error", "details": str(e)})
            self.human_review_flags.append({"model": str(model_dir.name), "reason": f"Processing error: {e}", "severity": "high"})
            return None
    
    def _build_schema_compliant_instance(self, model_name: str, card_data: Dict[str, Any]) -> Dict[str, Any]:
        """Build schema-compliant instance from FieldBridge card.json data."""
        # Q2 M4 (gate Condition 1): provenance pickup — cards may carry class-level
        # source_provenance; propagate it instead of leaving a silent placeholder.
        # When absent, keep the honest placeholder AND raise a LOW flag so the gap is
        # measurable rather than invisible (content-gap census in process_batch).
        prov = card_data.get("source_provenance") if isinstance(card_data, dict) else None
        citation = prov if isinstance(prov, str) and prov.strip() else "[TO BE POPULATED]"
        result = {
            "model_metadata": {"model_name": model_name, "citation_reference": citation,
                               "equation_structure_type": "smooth_conductance_based_ode", 
                               "structural_distinctiveness_markers": [],
                               "baseline_reference_frame_comparison": f"{model_name} vs HH baseline"},
            "three_level_inquiry_status": {
                "level_1_approximate_law_failure": {"content_reframing_required_flag": False, 
                                                     "failure_mode_taxonomy_description": "", "transfer_verdict": "direct_transfer"},
                "level_2_numerical_test_gap": {"discriminating_measurement_specification": "", 
                                                "adaptation_complexity_rating": 1, "transfer_verdict": "direct_transfer"},
                "level_3_abandonment_rule_evaluation": {"graduated_confidence_calibration_applicability_flag": True,
                                                         "framework_extension_necessity_indicator": "none_required", "transfer_verdict": "direct_transfer"}
            },
            "transfer_assessment_verdicts": {"overall_generalizability_classification": "", "meta_framework_invariant_identification": ""},
            "toolchain_compatibility_status": {"native_support_availability": "full_smooth_ode_support",
                                                "alternative_encoding_strategy_viability": {"external_event_handling_layer_feasibility": None,
                                                                                             "protocol_p_creative_encoding_assessment": "unnecessary_native_support_exists"},
                                                "manual_methodology_permanence_designation": False},
            "honesty_boundary_notes": f"{model_name} batch extraction — model-level methodological transfer assessment only per Option A framing"
        }

        # --- v1.1 non-neuronal extension population (deterministic maps defined at module top) ---
        eq_class = card_data.get("equation_class", "unknown") if isinstance(card_data, dict) else "unknown"
        result["model_metadata"]["equation_structure_type"] = eq_class  # honesty fix: literal above was hardcoded
        result["domain_classification"] = DOMAIN_MAP.get(eq_class, "unclassified")
        ont_level, temp_nonloc = TRIAGE_FEATURES.get(eq_class, ("unclassified", "unclassified"))
        result["triage_rule_features"] = {
            "ontological_description_level": ont_level,
            "temporal_nonlocality_treatment": temp_nonloc,
            "source_equation_class": eq_class,
        }
        
        try:
            if "structure" in card_data and "predictions" in card_data["structure"]:
                result["three_level_inquiry_status"]["level_1_approximate_law_failure"]["failure_mode_taxonomy_description"] = \
                    card_data["structure"]["predictions"].get("write", "")
            if "card" in card_data and "construct" in card_data["card"]:
                events = card_data["card"]["construct"].get("events", [])
                if events:
                    ev = events[0]
                    result["three_level_inquiry_status"]["level_2_numerical_test_gap"]["discriminating_measurement_specification"] = \
                        f"Write point: α={ev.get('value', 'N/A')}, mode: {ev.get('mode', 'N/A')}"
                    if "kappa_slope" in ev:
                        result["model_metadata"]["structural_distinctiveness_markers"].append(f"kappa_slope: {ev['kappa_slope']}")
            if "comparison" in card_data:
                consistent = card_data["comparison"].get("all_consistent", False)
                result["transfer_assessment_verdicts"]["overall_generalizability_classification"] = \
                    "direct_transfer_confirmed" if consistent else "semantic_reframing_required_but_structural_slots_preserved"
        except (KeyError, IndexError, TypeError) as e:
            self.validation_errors_log.append({"model": model_name, "error_type": "partial_extraction", "details": str(e)})
            self.human_review_flags.append({"model": model_name, "reason": f"Partial extraction: {e}", "severity": "low"})
        if citation == "[TO BE POPULATED]":
            self.human_review_flags.append({"model": model_name,
                                            "reason": "citation_reference placeholder: card carries no source_provenance",
                                            "severity": "low"})
        return result

    def attach_symbolic_audits(self, batch_results: Dict[str, Any], surfaces_path) -> int:
        """Q2 M4 (gate Condition 1): merge extractor symbolic_layer_audit entries into instances.

        For every model present in the extractor output, copy status/drift_proxy/drift_source
        onto the instance so drift provenance lands where it is available. Models without an
        entry (categorical exclusions, extraction errors) simply get no audit block — absence
        remains the documented normal state per schema changelog; validate_against_schema's
        present-but-missing-drift_source check now has real data to police.
        Returns number of instances wired."""
        try:
            with open(surfaces_path, "r", encoding="utf-8") as f:
                surfaces = json.load(f).get("results", {})
        except (OSError, json.JSONDecodeError) as e:
            self.human_review_flags.append({"model": "__pipeline__",
                                            "reason": f"surfaces file unreadable: {e}", "severity": "low"})
            return 0
        wired = 0
        for model_name, entry in surfaces.items():
            if model_name not in batch_results:
                continue
            # Extractor emits drift_proxy on the synthetic-fallback path and drift_note on the
            # fixture_payload path; accept either as the proxy field, require status+source.
            required = {k: entry.get(k) for k in ("symbolic_layer_status", "drift_source")}
            missing = [k for k, v in required.items() if v is None]
            if missing:
                self.human_review_flags.append({"model": model_name,
                                                "reason": f"extractor entry missing {missing}; audit not wired",
                                                "severity": "low"})
                continue
            proxy = entry.get("drift_proxy") or entry.get("drift_note") or None
            batch_results[model_name]["symbolic_layer_audit"] = {
                "symbolic_layer_status": required["symbolic_layer_status"],
                "drift_source": required["drift_source"],
                "drift_proxy": proxy,
            }
            wired += 1
        return wired

    @staticmethod
    def content_gap_census(batch_results: Dict[str, Any]) -> Tuple[int, Dict[str, int]]:
        """Count leaf fields that are empty strings or contain [TO BE POPULATED].

        Measured per gate Condition 1 / NO-GO trigger #3: automation that structurally passes
        while semantically stagnating is drift — this census makes the residual manual surface
        a tracked number instead of an impression."""
        def walk(o):
            if isinstance(o, dict):
                for v in o.values():
                    yield from walk(v)
            elif isinstance(o, list):
                for v in o:
                    yield from walk(v)
            else:
                yield o
        total = 0
        per_model = {}
        for model_name, inst in batch_results.items():
            n = sum(1 for v in walk(inst) if v == "" or (isinstance(v, str) and "TO BE POPULATED" in v))
            per_model[model_name] = n
            total += n
        return total, per_model
    
    def process_batch(self, input_directories: List[Path], output_path: Path) -> Dict[str, Any]:
        """Process multiple model directories generating consolidated JSON/YAML instance file."""
        batch_results = {}
        successful_extractions = 0
        for model_dir in input_directories:
            result = self.process_single_model_directory(model_dir)
            if result is not None:
                batch_results[model_dir.name] = result
                successful_extractions += 1
        gap_total, gap_per_model = self.content_gap_census(batch_results)
        summary = {"total_models_processed": len(input_directories), "successful_extractions": successful_extractions,
                   "failed_extractions": len(input_directories) - successful_extractions,
                   "validation_errors_count": len(self.validation_errors_log),
                   "human_review_flags_count": len(self.human_review_flags),
                   # Q2 M4: tracked content-gap count (gate NO-GO trigger #3 depends on this)
                   "content_gap_count": gap_total, "content_gaps_per_model": gap_per_model}
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump({"batch_summary": summary, "models": batch_results}, f, indent=2)
            return {"status": "success", "output_file": str(output_path), "summary": summary,
                    "validation_errors_log": self.validation_errors_log, "human_review_flags": self.human_review_flags}
        except Exception as e:
            return {"status": "failure", "error": f"Write failed: {e}", "summary": summary,
                    "validation_errors_log": self.validation_errors_log, "human_review_flags": self.human_review_flags}

# Q2 M4: the --fixtures/--out CLI below is the reproducible driver for
# fixtures/pipeline_output.json, which previously existed only as an ad-hoc session command.


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1] if __doc__ else "")
    ap.add_argument("--fixtures", help="FieldBridge fixture directory (e.g. fixtures/fieldbridge)")
    ap.add_argument("--out", help="batch output JSON path")
    ap.add_argument("--surfaces", help="extractor symbolic_surfaces.json to merge as symbolic_layer_audit")
    args = ap.parse_args()

    if args.fixtures and args.out:
        dirs = sorted(p for p in Path(args.fixtures).iterdir() if p.is_dir())
        pipeline = BatchValidityTrackingPipeline()
        result = pipeline.process_batch(dirs, Path(args.out))
        wired = 0
        if args.surfaces:
            data = json.loads(Path(args.out).read_text())
            wired = pipeline.attach_symbolic_audits(data["models"], args.surfaces)
            # re-write with audits merged (process_batch already serialized pre-merge state)
            result_out = {"batch_summary": result["summary"], "models": data["models"]}
            gap_total, _ = BatchValidityTrackingPipeline.content_gap_census(data["models"])
            result_out["batch_summary"]["symbolic_audits_wired"] = wired
            result_out["batch_summary"]["content_gap_count_post_merge"] = gap_total
            Path(args.out).write_text(json.dumps(result_out, indent=2))
        print(json.dumps({k: v for k, v in result.items() if k != "models"}, indent=2)[:1500])
        sys.exit(0)

    # default: self-test with tempdir fixtures (unchanged behavior)
    import tempfile
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        # Create test models including previously failing cases
        for i, (name, card_content) in enumerate([
            ("toggle_switch", {"structure":{"predictions":{"write":"pitchfork at α=2.0"}},
                               "card":{"construct":{"events":[{"value":2.0,"mode":[0.707,-0.707],"kappa_slope":-0.25}]}},
                               "comparison":{"all_consistent":True}}),
            ("partial_failure", {"structure":{"predictions":{}}, "card":{"construct":{"events":[]}}, "comparison":{"all_consistent":False}}),
        ]):
            model_dir = temp_path / name
            build_dir = model_dir / "build"
            build_dir.mkdir(parents=True, exist_ok=True)
            with open(build_dir / "card.json", 'w') as f:
                json.dump(card_content, f)
        
        pipeline = BatchValidityTrackingPipeline()
        result = pipeline.process_batch([temp_path / "toggle_switch", temp_path / "partial_failure"], 
                                        temp_path / "output.json")
        print(json.dumps(result["summary"], indent=2))
        print(f"Status: {result['status']}")
        for err in result["validation_errors_log"]:
            print(f"  [{err['error_type']}] {err['model']}: {err['details'][:60]}")