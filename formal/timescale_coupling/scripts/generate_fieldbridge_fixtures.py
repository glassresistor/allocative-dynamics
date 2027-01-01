"""
FieldBridge Fixture Generator — Month 1 Week 1 (Q1 Automation Deepening)

Generates realistic multi-class FieldBridge output directory structures for batch validity tracking pipeline validation.
Fixtures span the eight assessed model classes plus error-injection cases to exercise graceful degradation paths.

Usage: python scripts/generate_fieldbridge_fixtures.py [output_dir]
Default output: fixtures/fieldbridge/
"""
import json
import sys
from pathlib import Path


# Q2 M4 (gate Condition 1): class-level provenance so citation_reference gaps shrink
# honestly instead of silently staying [TO BE POPULATED]. Format is deliberately
# conservative: author+year only where the exact venue is not certain, and every entry
# states that the fixture payload is an approximation of the canonical model.
MODEL_SOURCE = {
    "Hodgkin-Huxley allocative variant":
        "HH class: Hodgkin & Huxley 1952 (J. Physiol.); fixture is an allocative reparameterization, not full HH",
    "Morris-Lecar pilot case":
        "ML class: Morris & Lecar 1981 (Biophys. J.); fixture payload is cubic-order truncation around rest",
    "FitzHugh-Nagumo reframed":
        "FHN class: FitzHugh 1961 / Nagumo-Arata-Yoshimura-Zabusky 1962; standard FHN cubic nonlinearity",
    "Izhikevich spiking model":
        "IZH class: Izhikevich 2003 (IEEE Trans. Neural Netw.); fixture uses truncated quadratic payload",
    "Wilson-Cowan population model":
        "WC class: Wilson & Cowan 1973; mean-field E-I population description",
    "Jansen-Rit neural mass":
        "JR class: Jansen & Rit 1981 (Brain Res.); canonical JR is a nonlinear ODE system with implicit delay structure",
    "Semiconductor laser with delayed feedback":
        "Laser-DDE class: Lang & Kobayashi 1990 (IEEE J. Quantum Electron.); fixture uses single round-trip delay term",
    "Predator-prey maturation delay model":
        "Stage-structured DDE ecology class (Gourley/Kuang line of work); point-delay reduction, no age kernel in payload",
    # Q3 M6b additions: ecological resilience thresholds domain (docs/q3_m6_*.md)
    "Shallow-lake alternative equilibria model":
        "Scheffer class: Scheffer et al. 1993 line of work; nutrient-algal-turbidity feedback bistability, plain ODE no memory terms",
    "Time-delayed lake eutrophication ecosystem (TD-LEE)":
        "Delayed-feedback ecology class: stochastic TD-LEE formulation with explicit lags in feedback loops (2017); payload is delay-free core structure",
    "Generalized mechanism model for ecosystem hysteresis":
        "Hao/Wang/Liu et al. 2025 preprint rs-5799734 -> Advanced Science 2026 doi:10.1002/advs.202509008; algebraic state-response relation, no dynamics in formulation",
    # Q3 M8 addition: chemical oscillator corpus gap (Week 8 assessment existed as doc only)
    "Brusselator reaction-diffusion system":
        "Prigogine & Lefever Brusselator class; BZ-reaction literature line; diffusive coupling transport-mediated effective memory per Week 8 Day 1-2 emergent refinement category",
    # Q4 M10 addition: materials rate-independent hysteresis operator (binds M7 verification to corpus)
    "Classical Preisach hysteresis operator":
        "Preisach class: Preisach 1935 (Z. Phys. 94:277-302, 'Ueber die magnetische Nachwirkung'); relay hysteron R_(alpha,beta) with history-dependent output; continuous model y(t)=double-integral_{alpha>=beta} mu(alpha,beta)*R_(alpha,beta)x(t); Mayergoyz 1991/2003 mathematical treatment; formulation directly inspected per Q4 condition C2'",
    # Q6 M14 addition: second assessed materials instance (satisfies M13 n>=2 revisit condition)
    "SMA transformation internal-variable constitutive model":
        "Boyd-Lagoudas lineage SMA class: Xu/Solomou/Lagoudas arXiv:1812.10466 (AIAA); Gibbs free energy G(sigma,T,Υ) with Υ={transformation strain, TRIP strain, internal stress beta, martensite fraction xi}; eps_t-dot = Lambda*xi_dot switching forward/reverse on sign of xi_dot; smooth hardening f(xi) regularizes plateau without rate terms; formulation directly inspected per Q6 condition C1'''",
    "FitzHugh-Nagumo with discrete delay":
        "FHN-DDE class: FHN base above plus explicit u(t-tau) lag; routed to categorical exclusion per Week 9/12 DDE standing",
    "Hindmarsh-Rose bursting model":
        "HR class: Hindmarsh & Rose 1984 (Philos. Trans. R. Soc. B); fixture x-equation is the exact HR cubic form",
    "Chay pancreatic beta-cell model":
        "Chay class: Chay 1983 line of work; payload is cubic-order truncation around rest, not full five-variable system",
}


def make_card(model_name, equation_class, write_point=None, events=None,
              comparison_consistent=True, extra_structure=None):
    """Build a FieldBridge-style card.json payload."""
    prov = MODEL_SOURCE.get(model_name)
    return {
        "model": model_name,
        "equation_class": equation_class,
        **({"source_provenance": prov} if prov else {}),
        "structure": {
            "predictions": {"write": write_point or f"pitchfork bifurcation at alpha=2.0 ({model_name})"},
            **(extra_structure or {})
        },
        "card": {
            "construct": {
                "events": events if events is not None else [
                    {"value": 2.0, "mode": [0.707, -0.707], "kappa_slope": -0.25,
                     "description": f"write point for {model_name}"}
                ]
            }
        },
        "comparison": {
            "all_consistent": comparison_consistent,
            "method": "symbolic_vs_numeric_agreement"
        }
    }


def write_model(root: Path, name: str, card: dict, layout="build"):
    d = root / name
    sub = d / layout if layout == "build" else d
    sub.mkdir(parents=True, exist_ok=True)
    (sub / "card.json").write_text(json.dumps(card, indent=2))
    return str(d)


BUNDLE_ROOT = Path(__file__).resolve().parent.parent  # formal/timescale_coupling/


def main(out_dir=None):
    root = Path(out_dir) if out_dir else BUNDLE_ROOT / "fixtures" / "fieldbridge"
    if root.exists():
        import shutil; shutil.rmtree(root)
    root.mkdir(parents=True)

    def with_drift(card, variable, expression, note):
        """Attach realistic drift payload consumed by symbolic_condition_extractor (M1 W3)."""
        card["drift_expressions"] = {"variable": variable, "expression": expression, "note": note}
        return card

    generated = []

    # --- Class 1-2: smooth conductance-based ODE (HH-family) with cubic-order drift payloads ---
    generated.append(write_model(root, "hh_baseline",
        with_drift(make_card("Hodgkin-Huxley allocative variant", "smooth_conductance_based_ode"),
                   variable="V",
                   expression="-a*V**3 + b*V**2 - c*V + I_ext",
                   note="cubic-order Taylor truncation of conductance terms around rest (honesty: not full HH)")))
    generated.append(write_model(root, "morris_lecar_pilot",
        with_drift(make_card("Morris-Lecar pilot case", "smooth_conductance_based_ode",
                             write_point="Hopf bifurcation at V=-40 mV (ML pilot)"),
                   variable="V",
                   expression="-p*V**3 + q*V",
                   note="cubic-order truncation around rest; completes Morris-Lecar pilot validity instance")))

    # --- Class 3: geometric abstraction (FHN-family) ---
    generated.append(write_model(root, "fhn_geometric",
        with_drift(make_card("FitzHugh-Nagumo reframed", "smooth_ode_geometric_abstraction",
                             write_point="canard explosion boundary"),
                   variable="u",
                   expression="g*(u - u**3) + v",
                   note="standard FHN cubic nonlinearity; g is the failure-surface parameter")))

    # --- Class 4: hybrid discontinuous (Izhikevich-family) ---
    generated.append(write_model(root, "izhikevich_hybrid",
        make_card("Izhikevich spiking model", "hybrid_discontinuous_system",
                  events=[{"value": 2.0, "mode": [0.707, -0.707], "kappa_slope": -0.1,
                           "description": "spike threshold crossing (reset dynamics)"}])))

    # --- Class 5: population mean-field (Wilson-Cowan-family) ---
    generated.append(write_model(root, "wilson_cowan_meanfield",
        make_card("Wilson-Cowan population model", "population_mean_field_description",
                  write_point="oscillation onset via Hopf in E-I balance plane")))

    # --- Class 6: implicit-delay collective (Jansen-Rit-family) — expected partial extraction ---
    generated.append(write_model(root, "jansen_rit_dde",
        make_card("Jansen-Rit neural mass", "implicit_delay_neural_mass",
                  write_point="alpha rhythm emergence via delay-induced Hopf")))

    # --- Class 7-8: non-neuronal extensions (laser / predator-prey) ---
    generated.append(write_model(root, "laser_delay_feedback",
        make_card("Semiconductor laser with delayed feedback", "delayed_feedback_dynamical_system",
                  write_point="LOB instability at tau=20 ns cavity round-trip")))
    generated.append(write_model(root, "predator_prey_maturation",
        make_card("Predator-prey maturation delay model", "population_delay_dynamical_system",
                  write_point="maturation-delay-induced Hopf in Lotka-Volterra plane")))

    # --- Q3 M6b: ecological resilience thresholds classes (Step 2B branch-3 first users) ---
    # Class 13: Scheffer shallow-lake alternative equilibria — population-level, F2=none.
    # First fixture exercising the new Step 2B branch 3 (memory-free bistable dynamics).
    generated.append(write_model(root, "scheffer_lake_bistability",
        make_card("Shallow-lake alternative equilibria model", "population_memory_free_ode",
                  write_point="saddle-node fold pair in nutrient loading; hysteresis loop via positive turbidity feedback")))
    # Class 14: time-delayed lake eutrophication (TD-LEE) — population-level, explicit delays.
    generated.append(write_model(root, "td_lee_delayed_lake",
        make_card("Time-delayed lake eutrophication ecosystem (TD-LEE)", "population_explicit_delay_dynamical_system",
                  write_point="delay-induced regime-shift bifurcation in delayed feedback loop")))
    # Class 15: Generalized Mechanism Model — algebraic state-response relation, not an ODE system.
    generated.append(write_model(root, "gmm_ecosystem_hysteresis",
        make_card("Generalized mechanism model for ecosystem hysteresis", "algebraic_state_response_relation",
                  write_point="irreversible potential K vs dimensionless critical constant; forward/backward tipping points")))

    # --- Q3 M8: chemical oscillator corpus gap fill (Week 8 doc-only class gets a fixture) ---
    # Class 16: Brusselator reaction-diffusion — PDE class, transport-mediated effective memory.
    generated.append(write_model(root, "brusselator_reaction_diffusion",
        make_card("Brusselator reaction-diffusion system", "reaction_diffusion_pde_system",
                  write_point="Turing/pattern onset via wavenumber-dependent dispersion lambda(k); Du/Dv ratio critical")))

    # --- Q4 M10: materials rate-independent hysteresis operator (first user of v1.2 enum value) ---
    # Class 17: classical Preisach operator — no ODE drift exists; the constitutive law IS the memory state.
    generated.append(write_model(root, "preisach_hysteresis_operator",
        make_card("Classical Preisach hysteresis operator", "rate_independent_hysteresis_operator_class",
                  write_point="major/minor loop family via relay superposition; wiping-out property of Preisach plane")))

    # --- Q6 M14: second assessed materials instance — SMA internal-variable constitutive model ---
    # Class 18: Boyd-Lagoudas lineage. History carried by {xi, eps_t, eps_p, beta}; direction-switching
    # Lambda on sign of xi_dot is the rate-independent hysteresis signature; no delay/transport terms.
    generated.append(write_model(root, "sma_transformation_hysteresis",
        make_card("SMA transformation internal-variable constitutive model", "sma_internal_variable_hysteresis_ode",
                  write_point="stress-induced forward/reverse transformation hysteresis loop; TRIP strain accumulation under cycling")))

    # --- M1 W3 expansion: classes #9-#12 (Morris-Lecar completion via drift payload above) ---
    # Class 9: FHN with explicit delay — routes to categorical exclusion per Week 9/12 DDE standing
    generated.append(write_model(root, "fhn_explicit_delay",
        make_card("FitzHugh-Nagumo with discrete delay", "explicit_delay_differential_equation",
                  write_point="delay-induced Hopf; u(t-tau) represented symbolically as v_lagged")))
    # Class 10: Hindmarsh-Rose bursting — genuine polynomial drift, no truncation needed
    generated.append(write_model(root, "hindmarsh_rose",
        with_drift(make_card("Hindmarsh-Rose bursting model", "smooth_bursting_ode",
                             write_point="burst-onset via saddle-node on invariant circle"),
                   variable="x",
                   expression="y - a*x**3 + b*x**2 + c*x + d - z",
                   note="exact HR x-equation; cubic coefficient -a vanishes iff a=0 (quadratic regime)")))
    # Class 12: Chay neuron — HH-type conductance family
    generated.append(write_model(root, "chay_neuron",
        with_drift(make_card("Chay pancreatic beta-cell model", "smooth_conductance_based_ode",
                             write_point="bursting via torus canard in (V,C) plane"),
                   variable="V",
                   expression="c1*V**3 - c2*V + I_app",
                   note="cubic-order truncation of Chay conductance terms around rest")))

    # --- Error-injection cases exercising graceful degradation ---
    # Case A: card.json at alternative location (output/ instead of build/)
    d = root / "alt_location_model"
    (d / "output").mkdir(parents=True, exist_ok=True)
    (d / "output" / "card.json").write_text(json.dumps(
        make_card("Alt-location model", "smooth_conductance_based_ode"), indent=2))
    generated.append(str(d))

    # Case B: malformed JSON -> json_parse_failure path
    d = root / "malformed_json_model"
    (d / "build").mkdir(parents=True, exist_ok=True)
    (d / "build" / "card.json").write_text("{ this is not valid json")
    generated.append(str(d))

    # Case C: missing card.json entirely -> missing_input path
    d = root / "no_card_model"
    d.mkdir(parents=True, exist_ok=True)
    generated.append(str(d))

    # Case D: valid JSON but missing expected nested keys -> partial_extraction path
    d = root / "sparse_keys_model"
    (d / "build").mkdir(parents=True, exist_ok=True)
    (d / "build" / "card.json").write_text(json.dumps({"model": "sparse", "structure": {}}, indent=2))
    generated.append(str(d))

    # Case E: comparison.all_consistent=False -> semantic reframing classification path
    d = root / "inconsistent_model"
    (d / "build").mkdir(parents=True, exist_ok=True)
    (d / "build" / "card.json").write_text(json.dumps(
        make_card("Inconsistent model", "population_mean_field_description",
                  comparison_consistent=False), indent=2))
    generated.append(str(d))

    print(f"Generated {len(generated)} fixture directories under {root}:")
    for g in sorted(p.name for p in root.iterdir() if p.is_dir()):
        print(f"  - {g}")
    return len(generated)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else None
    main(out)
