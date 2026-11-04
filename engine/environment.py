# Pure extraction (no behavior change) from engine/simulator.py (CO2/ENR/quality_air block).
# Source of truth: engine/simulator.py.

"""Environment (CO2/ENR/air quality) helpers extracted from the simulator."""

from data.calibration import COEFFICIENTS as C


def apply_environment(etat, params, croissance_pib, croissance=None):
    """Apply the CO2/ENR/air-quality block. Returns (possibly updated) croissance.

    Pure extraction of the simulator block #12 (environment part).
    """
    if croissance is None:
        croissance = 0.0
    etat["co2_mt"] *= (1 + C["elasticite_co2_pib"]["valeur"] * croissance_pib)
    if params.get("renovation_thermique_mds", 0) > 0:
        etat["co2_mt"] *= (1 - 0.015 * params["renovation_thermique_mds"])
    if params.get("co2_taux_plancher", 0) > 0:
        etat["co2_mt"] *= (1 - 0.01 * params["co2_taux_plancher"] / 50)
    etat["part_enr_pct"] += 1.0 + params.get("enr_subventions", 0) * 100
    if params.get("nationalisation_energie"):
        etat["part_enr_pct"] += 3.0
    # Cost of green transition: reduces growth when ENR investment is high
    if etat["part_enr_pct"] > 30:
        cout_transition = C["cout_transition_verte_pib"]["valeur"] * (etat["part_enr_pct"] - 30) / 50
        croissance -= cout_transition
    etat["qualite_air"] = 100 - (etat["co2_mt"] / 364 - 1) * 20 + (etat["part_enr_pct"] - 27) * 0.5
    return croissance


# Convenience aliases for any naming convention.
update_environment = apply_environment
compute_environment = apply_environment
environment_block = apply_environment

apply_environment_block = apply_environment

_apply_environment = apply_environment
_environment_block = apply_environment
