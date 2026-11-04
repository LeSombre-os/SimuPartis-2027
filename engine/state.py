# Pure extraction (no behavior change) from engine/simulator.py::_initialiser_etat.
# Source of truth: engine/simulator.py (wrapper retained there).

"""Typed documentation of the engine simulation state (mirrors _initialiser_etat)."""

STATE_SPEC = {
    'pib_reel': int,  # e.g. 3010
    'pib_nominal': int,  # e.g. 3010
    'chomage': float,  # e.g. 8.1
    'inflation': float,  # e.g. 0.024
    'dette_publique_pct': float,  # e.g. 115.6
    'deficit_pct': float,  # e.g. 5.1
    'smic_net': int,  # e.g. 1450
    'gini': float,  # e.g. 0.3
    'taux_pauvrete': float,  # e.g. 15.6
    'co2_mt': int,  # e.g. 364
    'part_enr_pct': float,  # e.g. 27.0
    'qualite_air': float,  # e.g. 100.0
    'criminalite': float,  # e.g. 100.0
    'solde_migratoire': int,  # e.g. 176000
    'capital': float,  # e.g. 15350.999999999998
    'emploi': int,  # e.g. 28000000
    'population_active_15_64': int,  # e.g. 30000000
    'nb_retraites': int,  # e.g. 17000000
    'salaire_moyen': int,  # e.g. 55000
    'prix': float,  # e.g. 1.0
    'prix_base': float,  # e.g. 1.0
    'gos': float,  # e.g. 963.2
    'masse_salariale': float,  # e.g. 1565.2
    'revenu_brut_ménages': float,  # e.g. 2257.5
    'impot_revenu': float,  # e.g. 72.24
    'cotisations_salariales': float,  # e.g. 180.6
    'isf_paye': int,  # e.g. 0
    'consommation': float,  # e.g. 1655.5000000000002
    'valeur_ajoutee_entreprises': float,  # e.g. 2558.5
    'profits_moyen_3ans': float,  # e.g. 752.5
    'dette_publique_nominale': float,  # e.g. 3479.56
    'police_effectifs': int,  # e.g. 250000
    'justice_effectifs': int,  # e.g. 95000
    'revenus_capital': float,  # e.g. 240.8
    'pib_reel_prev': int,  # e.g. 3010
    'salaire_reel': int,  # e.g. 55000
    'salaire_reel_prev': int,  # e.g. 55000
    'chomage_initial': float,  # e.g. 8.1
    'pouvoir_achat': float,  # e.g. 100.0
    'residual_ratio': float,  # e.g. 0.09639374633574338
}


def init_state(baseline_values=None):
    """Build the full initial simulation state.

    Pure extraction of ``_initialiser_etat``. ``baseline_values`` may be passed
    explicitly (dict from ``data.baseline.get_baseline_values``); when ``None``
    it is loaded internally.
    """
    if baseline_values is None:
        from data.baseline import get_baseline_values
        baseline_values = get_baseline_values()
    bv = baseline_values
    etat = {
        "pib_reel": bv["pib"],
        "pib_nominal": bv["pib"],
        "chomage": bv["chomage"],
        "inflation": bv["inflation"] / 100,
        "dette_publique_pct": bv["dette_publique"],
        "deficit_pct": bv["deficit_public"],
        "smic_net": bv["smic_net"],
        "gini": bv["gini"],
        "taux_pauvrete": bv["taux_pauvrete"],
        "co2_mt": bv["co2"],
        "part_enr_pct": bv["part_enr"],
        "qualite_air": bv["qualite_air"],
        "criminalite": bv["criminalite"],
        "solde_migratoire": bv["solde_migratoire"],

        "capital": 5.1 * bv["pib"],
        "emploi": 28000000,
        "population_active_15_64": 30000000,
        "nb_retraites": 17000000,
        "salaire_moyen": 55000,
        "prix": 1.0,
        "prix_base": 1.0,
        "gos": 0.32 * bv["pib"],
        "masse_salariale": 0.52 * bv["pib"],
        "revenu_brut_ménages": 0.75 * bv["pib"],
        "impot_revenu": 0.024 * bv["pib"],
        "cotisations_salariales": 0.06 * bv["pib"],
        "isf_paye": 0,
        "consommation": 0.55 * bv["pib"],
        "valeur_ajoutee_entreprises": 0.85 * bv["pib"],
        "profits_moyen_3ans": 0.25 * bv["pib"],
        "dette_publique_nominale": 1.156 * bv["pib"],
        "police_effectifs": 250000,
        "justice_effectifs": 95000,
        "revenus_capital": 0.08 * bv["pib"],

        "pib_reel_prev": bv["pib"],
        "salaire_reel": 55000,
        "salaire_reel_prev": 55000,
        "chomage_initial": bv["chomage"],
        "pouvoir_achat": 100.0,
    }
    # Lazy imports to avoid circular refs
    from data.policies_baseline import POLICY_BASELINE
    from engine.macro import compute_residual
    etat["residual_ratio"] = compute_residual(etat, POLICY_BASELINE)
    return etat


# Back-compat alias for the original private name.
def _initialiser_etat(baseline_values=None):
    return init_state(baseline_values)

_init_state = init_state
_initialiser_etat = init_state
