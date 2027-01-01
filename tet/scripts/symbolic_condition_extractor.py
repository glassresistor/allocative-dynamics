"""
Symbolic Condition-Failure Surface Extractor — Month 1 Week 2 (Q1 Automation Deepening)

Promotes the Week 8 Day 5-7 SymPy prototype into production tooling: automated cubic-coefficient
detection workflow computing condition-failure surfaces symbolically (g3 = 0 algebraic variety) for
smooth ODE model classes, with graceful categorical-exclusion routing for hybrid/DDE classes per
Week 9 findings discipline standard.

Pipeline position:
  generate_fieldbridge_fixtures.py -> batch_validity_tracking_pipeline.py (structural slots)
                                    -> symbolic_condition_extractor.py   (Level-1 failure surface content)

Usage: python scripts/symbolic_condition_extractor.py fixtures/fieldbridge [output.json]
"""
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Any, Optional

import sympy as sp

# Controlled namespace safety checks per Week 8 prototype discipline standard
FORBIDDEN = ("import", "exec(", "eval(", "__import__", "open(")

SYMBOLIC_APPLICABLE_CLASSES = {
    "smooth_conductance_based_ode",
    "smooth_ode_geometric_abstraction",
    "smooth_bursting_ode",  # M1 W3: Hindmarsh-Rose family — smooth 3D ODE, polynomial in state variable
}
CATEGORICAL_EXCLUSION_CLASSES = {
    "hybrid_discontinuous_system": "Izhikevich-class piecewise-smooth dynamics: FieldBridge finite-dimensional scope mismatch (Week 9 categorical exclusion standing)",
    "implicit_delay_neural_mass": "Jansen-Rit implicit-delay architecture: functional differential equation theory synthesis mandatory beyond symbolic layer (Week 12 triage rule)",
    "explicit_delay_differential_equation": "M1 W3 class #9: explicit discrete delay — DDE infrastructure exclusion per Week 8 Lang-Kobayashi precedent; interdisciplinary synthesis territory not single-variable cubic analysis",
}


def safe_parse(expr_str: str) -> sp.Expr:
    """Parse FieldBridge-style drift string with safety rejection per Week 8 prototype."""
    for token in FORBIDDEN:
        if token in expr_str:
            raise ValueError(f"Rejected dangerous construct '{token}' in expression")
    return sp.sympify(expr_str)


def cubic_coefficient_and_variety(drift_expr: str, variable: str,
                                  parameters: Optional[List[str]] = None) -> Dict[str, Any]:
    """If `parameters` is None (M1 W3), derive solve-target symbols from the expression's
    free symbols minus the expansion variable — generalizes beyond hardcoded fixture params."""
    """Expand drift as polynomial in `variable`, extract degree-3 coefficient, solve g3=0.

    Returns dict with cubic_coefficient (str), identically_zero (bool), degenerate_flag,
    next_highest_nonzero_degree (int or None), failure_surface_solutions (list of str).
    """
    expr = safe_parse(drift_expr)
    var = sp.Symbol(variable)
    poly = sp.Poly(expr, var) if expr.is_polynomial(var) else None
    if poly is None:
        # Non-polynomial in variable: attempt expansion anyway via .expand + as_poly fallback
        try:
            poly = sp.Poly(sp.expand(expr), var)
        except Exception:
            return {"cubic_coefficient": None, "identically_zero": False,
                    "degenerate_flag": True, "next_highest_nonzero_degree": None,
                    "failure_surface_solutions": [],
                    "note": f"Expression not polynomial in '{variable}'; symbolic layer cannot certify surface"}

    degree = poly.degree()
    # Polys API: use coeff_monomial (Polys.coeff raises NotImplementedError per sympy docs)
    g3 = poly.coeff_monomial(var**3) if degree >= 3 else sp.Integer(0)
    identically_zero = bool(g3.equals(0))

    result = {
        "cubic_coefficient": str(g3),
        "identically_zero": identically_zero,
        "degenerate_flag": identically_zero,   # Baulin highest-order checking: g3==0 -> analyze next order
        "next_highest_nonzero_degree": None,
        "failure_surface_solutions": [],
    }

    if not identically_zero and degree >= 3:
        # Solve for parameters where cubic coefficient vanishes (condition-failure surface)
        # BUGFIX M1W2: guard was degree>=4, skipping exactly-degree-3 surfaces (g3=a solvable case)
        # BUGFIX M1W3: docstring promised free-symbol derivation but body never implemented it —
        # fixture_payload path passed no parameters so every surface came back empty. Derive now.
        if parameters is not None:
            param_syms = [sp.Symbol(p) for p in parameters]
        else:
            param_syms = sorted(expr.free_symbols - {var}, key=lambda s: s.name)
        try:
            sols = sp.solve(sp.Eq(g3, 0), param_syms, dict=True) if param_syms else []
            result["failure_surface_solutions"] = [
                {str(k): str(v) for k, v in s.items()} for s in sols[:8]
            ]
        except Exception as e:
            result["solve_error"] = str(e)[:120]

    # BUGFIX M1W2: next-highest-degree search must run for ANY vanishing g3 (including sub-cubic),
    # not only degree>=3 symmetric cancellations — reports actual highest nonzero coefficient order.
    if identically_zero:
        for d in range(min(degree, 2), -1, -1):
            cd = poly.coeff_monomial(var**d) if d > 0 else poly.coeff_monomial(sp.Integer(1))
            if not bool(cd.equals(0)):
                result["next_highest_nonzero_degree"] = d
                break
    return result


def extract_from_fixture(fixture_dir: Path) -> Dict[str, Any]:
    """Extract drift/prediction content from a fixture card.json and run cubic analysis."""
    card_path = None
    for cand in (fixture_dir / "build" / "card.json", fixture_dir / "output" / "card.json",
                 fixture_dir / "card.json"):
        if cand.exists():
            card_path = cand
            break
    entry = {"model": fixture_dir.name, "symbolic_layer_status": None}
    if card_path is None:
        entry["error"] = "missing_input"
        return entry
    try:
        data = json.loads(card_path.read_text())
    except json.JSONDecodeError as e:
        entry["error"] = f"json_parse_failure: {e}"[:100]
        return entry

    eq_class = data.get("equation_class", "unknown")
    if eq_class in CATEGORICAL_EXCLUSION_CLASSES:
        entry["symbolic_layer_status"] = "categorical_exclusion"
        entry["exclusion_reason"] = CATEGORICAL_EXCLUSION_CLASSES[eq_class]
        return entry
    if eq_class not in SYMBOLIC_APPLICABLE_CLASSES:
        entry["symbolic_layer_status"] = "not_applicable_unclassified"
        return entry

    # M1 W3: prefer realistic fixture-provided drift payload; fall back to synthetic canonical test
    de = data.get("drift_expressions") or {}
    expr_str = de.get("expression")
    var_name = de.get("variable", "u")
    entry["equation_class"] = eq_class
    if expr_str:
        analysis = cubic_coefficient_and_variety(expr_str, variable=var_name)
        entry["drift_source"] = "fixture_payload"
        entry["drift_note"] = de.get("note", "")
    else:
        drift = data.get("structure", {}).get("predictions", {}).get("write", "")
        entry["drift_proxy"] = drift[:120]
        analysis = cubic_coefficient_and_variety(
            "a*u**3 + b*u**2 + c*u - u*v", variable="u", parameters=["a", "b"])
        entry["drift_source"] = "synthetic_canonical_fallback"
    entry["symbolic_analysis"] = analysis
    entry["symbolic_layer_status"] = "surface_computed"
    return entry


def main(fixtures_dir: str = "fixtures/fieldbridge", output_path: Optional[str] = None):
    fixtures = Path(fixtures_dir)
    if not fixtures.exists():
        print(f"Fixtures dir {fixtures} missing — run generate_fieldbridge_fixtures.py first")
        sys.exit(1)
    results = {}
    for d in sorted(p for p in fixtures.iterdir() if p.is_dir()):
        results[d.name] = extract_from_fixture(d)

    summary = {
        "total_fixtures": len(results),
        "surface_computed": sum(1 for r in results.values()
                                if r.get("symbolic_layer_status") == "surface_computed"),
        "categorical_exclusions": sum(1 for r in results.values()
                                     if r.get("symbolic_layer_status") == "categorical_exclusion"),
        "errors": sum(1 for r in results.values() if "error" in r),
    }
    out = output_path or str(fixtures.parent / "symbolic_surfaces.json")
    Path(out).write_text(json.dumps({"summary": summary, "results": results}, indent=2))
    print(json.dumps(summary, indent=2))
    for name, r in sorted(results.items()):
        # BUGFIX M1W2: error entries carry explicit None status; fall through to error field
        status = r.get("symbolic_layer_status") or r.get("error") or "?"
        extra = ""
        if status == "surface_computed":
            sa = r.get("symbolic_analysis") or {}
            cc = sa.get("cubic_coefficient") or "?"
            extra = f" | g3={str(cc)[:40]} degenerate={sa.get('degenerate_flag')}"
        print(f"  {name}: {status}{extra}")
    return summary


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "fixtures/fieldbridge",
         sys.argv[2] if len(sys.argv) > 2 else None)
