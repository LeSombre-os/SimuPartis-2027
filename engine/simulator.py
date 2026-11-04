from data.baseline import get_baseline_values
from data.policies_baseline import POLICY_BASELINE
from data.calibration import COEFFICIENTS as C
from engine.behaviors import (
    compute_firm_investment,
    compute_labor_demand,
    compute_wages,
    compute_household_consumption,
    compute_capital_relocation,
)
from engine.accounting import compute_tax_revenues, compute_government_spending
from engine.regional import compute_regional_outcomes
from engine.mesures_converter import convertir
from engine.households import compute_households
from engine.measure_caps import clamp_direct_adjustment
from engine.state import init_state
from engine.realism import validation_etat, clamp_chomage, clamp_inflation, clamp_dette, clamp_deficit, clamp_pib_variation
from engine.macro import compute_residual as _compute_residual
from engine.fiscal import ajustements_to_params as _ajustements_to_params
from engine.environment import apply_environment as _environment_block
from engine.migration import apply_migration as _migration_block


def _parametres_annee(policy, annee):
    params = dict(POLICY_BASELINE)
    if policy is None:
        return params

    for a in range(1, annee + 1):
        key = f"params_an{a}"
        if key in policy:
            for k, v in policy[key].items():
                if k == "_ajustements":
                    continue
                if v is not None:
                    params[k] = v

    # Include only current year's ajustements
    cur_key = f"params_an{annee}"
    if policy and cur_key in policy and "_ajustements" in policy[cur_key]:
        params["_ajustements"] = policy[cur_key]["_ajustements"]
    else:
        params.pop("_ajustements", None)

    return params


def _initialiser_etat():
    return init_state()


def _set_or_add(etat, key, val, typ):
    if typ == "set":
        etat[key] = val
    else:
        etat[key] = etat.get(key, 0) + val


def _apply_ajustements(etat, ajustements):
    if not ajustements:
        return
    for m in ajustements:
        cible = m["cible"]
        typ = m["type"]
        val = m["valeur"]
        if cible == "chomage":
            if typ == "set":
                etat["chomage"] = clamp_direct_adjustment(cible, val, typ)
            else:
                etat["chomage"] = max(3.0, min(20.0, etat["chomage"] + clamp_direct_adjustment(cible, val, typ)))
        elif cible == "inflation":
            if typ == "set":
                etat["inflation"] = clamp_direct_adjustment(cible, val, typ)
            else:
                # keep Phillips curve and demand-gap dynamics decisive.
                etat["inflation"] = max(-0.01, min(0.06, etat["inflation"] + clamp_direct_adjustment(cible, val, typ)))
        elif cible == "gini":
            if typ == "set":
                etat["gini"] = clamp_direct_adjustment(cible, val, typ)
            else:
                # direct redistribution effects should remain small relative to census dynamics.
                etat["gini"] = max(0.20, min(0.60, etat["gini"] + clamp_direct_adjustment(cible, val, typ)))
        elif cible == "taux_pauvrete":
            # derive from unemployment/gini, not a direct policy lever alone.
            if typ == "set":
                etat["taux_pauvrete"] = clamp_direct_adjustment(cible, val, typ)
            else:
                etat["taux_pauvrete"] = max(5.0, min(30.0, etat["taux_pauvrete"] + clamp_direct_adjustment(cible, val, typ)))
        elif cible == "co2":
            if typ == "set":
                etat["co2_mt"] = clamp_direct_adjustment("co2", val, typ)
            else:
                # ponytail: policy shocks cannot be assumed linear forever; 5%/yr cap.
                relative = clamp_direct_adjustment("co2", val, typ)
                etat["co2_mt"] *= (1 + relative)
        elif cible == "part_enr":
            val = clamp_direct_adjustment("part_enr", val, typ)
            _set_or_add(etat, "part_enr_pct", val, typ)
        elif cible == "qualite_air":
            val = clamp_direct_adjustment("qualite_air", val, typ)
            _set_or_add(etat, "qualite_air", val, typ)
        elif cible == "criminalite":
            val = clamp_direct_adjustment("criminalite", val, typ)
            _set_or_add(etat, "criminalite", val, typ)
        elif cible == "solde_migratoire":
            if typ == "set":
                etat["solde_migratoire"] = int(val)
            elif typ == "pct":
                etat["solde_migratoire"] = int(etat["solde_migratoire"] * (1 + max(-0.5, min(0.5, val / 100))))
            else:
                etat["solde_migratoire"] += max(-50000, min(50000, int(val)))
        elif cible == "pouvoir_achat":
            _set_or_add(etat, "pouvoir_achat", val, typ)


def _compute_year(etat, params):
    prix_fixe = etat["prix"]
    chomage_prev = etat["chomage"]
    etat["pib_reel_prev"] = etat["pib_reel"]

    # Recompute residual using baseline params (so policy changes create real gaps)
    etat["residual_ratio"] = _compute_residual(etat, POLICY_BASELINE)

    # 1. Labour market (supply side — based on previous year's PIB)
    etat["emploi"] = compute_labor_demand(etat)
    etat["salaire_moyen"] = compute_wages(etat, params)
    etat["masse_salariale"] = etat["salaire_moyen"] * etat["emploi"] / 1e9
    etat["salaire_reel"] = etat["salaire_moyen"] / max(prix_fixe, 1)

    # 2. GOS (profits)
    gos = etat["pib_nominal"] - etat["masse_salariale"]
    gos = max(0.15 * etat["pib_nominal"], min(0.45 * etat["pib_nominal"], gos))
    etat["gos"] = gos

    # 3. Government — compute taxes BEFORE consumption (so disposable income is correct)
    etat["police_effectifs"] = POLICY_BASELINE["police_effectifs"]
    if "police_effectifs" in params:
        etat["police_effectifs"] += params["police_effectifs"]
    recettes = compute_tax_revenues(etat, params)
    recettes_total = recettes["total"]
    depenses = compute_government_spending(etat, params)
    g_ratio = depenses["consommation_publique"] / max(etat["pib_nominal"], 1)
    etat["impot_revenu"] = recettes["ir"]
    etat["isf_paye"] = recettes["isf"]
    etat["cotisations_salariales"] = (0.11 * etat["masse_salariale"]
                                      * (1 - params.get("cotisations_salariales_baisse", 0)))

# 4. Investment & capital
    investissement = compute_firm_investment(etat, params)
    # Crowding out: non-linear above 3% deficit — risk premium grows faster
    deficit_ratio = etat.get("deficit_pct", 0) / 100
    if deficit_ratio > 0.03:
        # Exponential penalty: 3% → 0%, 7% → 7%, 10% → 20%
        crowding = 0.05 * (deficit_ratio - 0.03) + 0.8 * ((deficit_ratio - 0.03) ** 2)
        crowding = min(0.25, crowding)
    else:
        crowding = 0
    investissement *= (1 - crowding)
    i_ratio = investissement / max(etat["pib_nominal"], 1)
    i_ratio = max(0.08, min(0.32, i_ratio))
    investissement = i_ratio * etat["pib_nominal"]
    
    # Calculate household income for consumption
    etat["revenus_capital"] = 0.08 * etat["pib_nominal"]
    etat["revenu_brut_ménages"] = (etat["masse_salariale"] + 0.04 * etat["pib_nominal"]
                                    + etat["revenus_capital"])
    relocation = compute_capital_relocation(etat, params)
    if relocation >= 0:
        relocation = min(relocation, 0.03 * etat["capital"])
    else:
        relocation = max(relocation, -0.02 * etat["capital"])
    etat["capital"] = (etat["capital"] * (1 - C["depreciation_capital"]["valeur"])
                        + investissement - relocation)

    # 5. Consumption (now uses quintile-disaggregated model)
    quintiles, consommation = compute_households(etat, params)
    etat["_quintiles"] = quintiles
    cr = consommation / max(etat["pib_nominal"], 1)
    cr = max(0.35, min(0.75, cr))
    consommation = cr * etat["pib_nominal"]
    etat["consommation"] = consommation

    # 6. Trade balance
    importations = C["propension_importer"]["valeur"] * (consommation + investissement + depenses["consommation_publique"])
    # Base exports: 30% of PIB, adjusted by real exchange rate (r > 1 → domestic stronger → exports down)
    export_base = 0.30 * etat["pib_nominal"] / max(params.get("taux_change_reel", 1.0), 0.001)
    exportations = export_base * (1 + C["croissance_marche_exterieur"]["valeur"])
    nx = exportations - importations
    nx = max(-0.05 * etat["pib_nominal"], min(0.05 * etat["pib_nominal"], nx))
    nx_ratio = nx / max(etat["pib_nominal"], 1)

    # 7. Demand gap → growth (no convergence loop)
    _ajustements_to_params(params.get("_ajustements"), params)
    c_ratio = cr
    residual_ratio = etat.get("residual_ratio", C["demande_residuelle_pib"]["valeur"])
    total_demand_ratio = c_ratio + i_ratio + g_ratio + nx_ratio + residual_ratio
    demand_gap = total_demand_ratio - 1.0

    # Variable multiplier: higher when unemployment is high (Keynesian effect)
    # unemployment gap above NAIRU (7.5%) drives multiplier strength
    chomage_gap = etat["chomage"] - C["nairu"]["valeur"]
    chomage_penalty = max(0, chomage_gap)
    multiplicateur = C["multiplicateur_demande"]["valeur"] * (1 + chomage_penalty * 0.03)
    multiplicateur = max(0.3, min(1.5, multiplicateur))

    croissance = C["croissance_tendance"]["valeur"] + multiplicateur * demand_gap
    # Supply-side: tax cuts boost productivity
    is_bonus = max(0, 0.25 - params.get("taux_is", 0.25)) * 0.15
    cvae_bonus = max(0, 0.0025 - params.get("cvae_taux", 0.0025)) * 5
    offre_bonus = is_bonus + cvae_bonus
    offre_bonus = min(0.02, offre_bonus)
    croissance += offre_bonus
    croissance += params.get("_croissance_recurrente", 0.0)
    croissance += params.get("_croissance_once", 0.0)
    croissance = max(-0.05, min(0.15, croissance))
    # Capacity limit: if unemployment is very low, growth is constrained
    if etat["chomage"] < 4.0:
        penalite_capacite = (4.0 - etat["chomage"]) * 0.3
        plafond_croissance = C["croissance_tendance"]["valeur"] + 0.02 - penalite_capacite
        croissance = min(croissance, max(plafond_croissance, 0))
    etat["pib_reel"] *= (1 + croissance)

    # 8. Inflation (Phillips curve via output gap, anchored at 2%, with inertia)
    # Phillips pressure candidate; smoothed by inertie to avoid year-on-year jumps
    inflation_candidate = 0.02 - C["phillips_coeff"]["valeur"] * demand_gap
    inflation = (C["inertie_inflation"]["valeur"] * etat["inflation"]
                 + (1 - C["inertie_inflation"]["valeur"]) * inflation_candidate)
    inflation = max(-0.01, min(0.06, inflation))
    etat["inflation"] = inflation
    etat["prix"] = prix_fixe * (1 + inflation)
    etat["pib_nominal"] = etat["pib_reel"] * etat["prix"]

    # 9. Government budget (single pass, correct)
    ajust_deficit = sum(
        m["valeur"] for m in params.get("_ajustements", [])
        if isinstance(m, dict) and m.get("cible") == "deficit_public"
    )
    # keep direct policy effects from dominating public financing.
    ajust_deficit = clamp_direct_adjustment("deficit_public", ajust_deficit, "add")
    deficit_nom = depenses["total"] - recettes_total
    deficit_nom += ajust_deficit / 100 * etat["pib_nominal"]
    etat["dette_publique_nominale"] += deficit_nom
    etat["dette_publique_pct"] = (etat["dette_publique_nominale"] / max(etat["pib_nominal"], 1)) * 100
    # Cap debt at 250% of PIB (Japon current ~260%, never exceeded historically)
    etat["dette_publique_pct"] = min(etat["dette_publique_pct"], 250.0)
    etat["deficit_pct"] = (deficit_nom / max(etat["pib_nominal"], 1)) * 100

    # 10. Unemployment (Okun)
    croissance_pib = (etat["pib_reel"] / etat["pib_reel_prev"]) - 1
    etat["chomage"] = chomage_prev + C["okun_coeff"]["valeur"] * croissance_pib * 100
    etat["chomage"] = max(3.0, min(20.0, etat["chomage"]))

    # 11. Derived social variables
    effet_gini_isf = -0.0005 if params.get("isf_taux", 0) > 0 else 0.0002
    etat["gini"] = max(0.20, min(0.60, etat["gini"] + effet_gini_isf))
    # Poverty rate: base from unemployment, reduced by ISF redistribution and SMIC effect
    taux_pauvrete_base = 15.6 + 0.3 * (etat["chomage"] - 8.1)
    # ISF redistribution effect: higher ISF reduces poverty through transfers
    effet_isf = -params.get("isf_taux", 0) * 30  # 1% ISF → -0.3pp poverty
    # SMIC effect: higher minimum wage reduces poverty
    smic_effect = max(0, (etat["smic_net"] - 1450) / 1450) * 2  # 10% SMIC hike → -0.2pp
    etat["taux_pauvrete"] = max(5.0, taux_pauvrete_base + effet_isf - smic_effect)

    # 12. CO2, ENR, environment
    croissance = _environment_block(etat, params, croissance_pib, croissance)
    _migration_block(etat, params)
    etat["criminalite"] = 100 - (etat["police_effectifs"] - 250000) * 0.0003
    etat["smic_net"] = params.get("smic_brut", 1823) * 0.78

    # 13. Apply policy adjustments on top of endogenous computation
    _apply_ajustements(etat, params.get("_ajustements"))

    # 14. Stochastic shock / stress-test
    stress_seed = params.get("_stress_test", None)
    if stress_seed is not None:
        import hashlib
        seed_hash = int(hashlib.md5(f"{stress_seed}".encode()).hexdigest(), 16) % (2**31)
        rng = __import__("random").Random(seed_hash)
        shock_type = rng.choice(["energy", "financial", "supply"])
        shock_magnitude = rng.uniform(0.3, 1.0)  # scaled by severity input
        severity = params.get("_stress_severity", 1.0)

        if shock_type == "energy":
            # Energy shock: inflation jumps, growth loses
            inflation_shock = 0.02 * shock_magnitude * severity
            etat["inflation"] = min(0.08, etat["inflation"] + inflation_shock)
            etat["pib_reel"] *= (1 - 0.01 * shock_magnitude * severity)
        elif shock_type == "financial":
            # Financial crisis: investment and consumption both contract
            credit_penalty = 0.03 * shock_magnitude * severity
            etat["pib_reel"] *= (1 - credit_penalty)
            etat["chomage"] = min(18.0, etat["chomage"] + 1.5 * shock_magnitude * severity)
        elif shock_type == "supply":
            # Supply chain: output loss + inflation (stagflation)
            supply_penalty = 0.015 * shock_magnitude * severity
            etat["pib_reel"] *= (1 - supply_penalty)
            etat["inflation"] = min(0.07, etat["inflation"] + 0.015 * shock_magnitude * severity)
            etat["chomage"] = min(18.0, etat["chomage"] + 0.8 * shock_magnitude * severity)
        # Recompute derived values after shock
        etat["pib_nominal"] = etat["pib_reel"] * etat["prix"]
        etat["dette_publique_pct"] = (etat["dette_publique_nominale"] / max(etat["pib_nominal"], 1)) * 100

    # Garde-fous de réalisme : bornes sur les indicateurs macro clés
    etat["chomage"] = clamp_chomage(etat.get("chomage", 8.1))
    etat["inflation"] = clamp_inflation(etat.get("inflation", 0.024))
    etat["dette_publique_pct"] = clamp_dette(etat.get("dette_publique_pct", 115.6))
    etat["deficit_pct"] = clamp_deficit(etat.get("deficit_pct", 5.1))

    # Variation du PIB réel bornée (évite les chocs de +/- 30 % irréalistes)
    pib_prev = etat.get("pib_reel_prev", etat.get("pib_reel", 3010))
    if pib_prev > 0:
        var = (etat["pib_reel"] - pib_prev) / pib_prev
        var = clamp_pib_variation(var)
        etat["pib_reel"] = pib_prev * (1 + var)
        etat["pib_nominal"] = etat["pib_reel"] * etat.get("prix", 1.0)

    return etat


def _capturer(etat, params=None):
    if params is None:
        params = POLICY_BASELINE
    pib_val = etat.get("pib_reel", etat.get("pib_nominal", 3010))
    state = {
        "pib": round(pib_val, 2),
        "chomage": round(etat.get("chomage", 8.1), 2),
        "inflation": round(etat.get("inflation", 0.024) * 100, 2),
        "dette_publique": round(etat.get("dette_publique_pct", 115.6), 2),
        "deficit_public": round(etat.get("deficit_pct", 5.1), 2),
        "smic_net": round(etat.get("smic_net", 1450), 0),
        "pouvoir_achat": round(etat.get("pouvoir_achat", 100.0), 2),
        "gini": round(etat.get("gini", 0.30), 3),
        "taux_pauvrete": round(etat.get("taux_pauvrete", 15.6), 2),
        "logements_sociaux": int(params.get("logements_sociaux_an", 85000)),
        "depenses_sante": round(params.get("depenses_sante_pib", 0.121) * 100, 2),
        "depenses_education": round(params.get("depenses_education_pib", 0.095) * 100, 2),
        "co2": round(etat.get("co2_mt", 364), 1),
        "part_enr": round(etat.get("part_enr_pct", 27.0), 1),
        "qualite_air": round(etat.get("qualite_air", 100), 1),
        "criminalite": round(etat.get("criminalite", 100), 1),
        "effectifs_police": int(etat.get("police_effectifs", 250000)),
        "solde_migratoire": int(etat.get("solde_migratoire", 176000)),
        "depenses_defense": round(params.get("depenses_defense_pib", 0.021) * 100, 2),
        "alertes": validation_etat(etat),
    }
    if etat.get("_quintiles"):
        for q, data in etat["_quintiles"].items():
            state[f"revenu_q{q}"] = round(data["net"], 2)
            state[f"conso_q{q}"] = round(data["consumption"], 2)
            state[f"part_revenu_q{q}"] = round(data["share_income"] * 100, 1)
    return state


def simuler(policy, annees=5, stress_enabled=False, stress_severity=1.0):
    etat = _initialiser_etat()
    historique = []
    regions_hist = []

    for annee in range(annees + 1):
        if annee == 0:
            historique.append(_capturer(etat, POLICY_BASELINE))
            regions_hist.append(compute_regional_outcomes(etat))
            continue

        params = _parametres_annee(policy, annee)
        # Inject stress-test params if enabled
        if stress_enabled:
            params["_stress_test"] = annee  # seed per year
            params["_stress_severity"] = stress_severity
        etat = _compute_year(etat, params)

        historique.append(_capturer(etat, params))
        regions_hist.append(compute_regional_outcomes(etat))

    return historique, regions_hist


def simuler_tendanciel(annees=5):
    return simuler(None, annees)


def _build_details(policy, annees):
    if not policy:
        return []
    details = []
    for an in range(1, annees + 1):
        key = f"params_an{an}"
        params_an = policy.get(key, {})
        impacts = []
        for k, v in params_an.items():
            if k == "_ajustements":
                for m in v:
                    impacts.append({
                        "nom": m.get("nom", k),
                        "cible": m.get("cible", "ajustement"),
                        "avant": 0,
                        "apres": m.get("valeur", 0),
                        "source": m.get("source", "Ajustement direct"),
                    })
            elif v is not None and k in POLICY_BASELINE:
                avant = POLICY_BASELINE[k]
                if avant != v:
                    impacts.append({
                        "nom": k,
                        "cible": k,
                        "avant": avant,
                        "apres": v,
                        "source": "Programme"
                    })
        details.append({"annee": an, "impacts": impacts, "macro": []})
    return details


def simuler_multiples(programmes, annees=5, groupes_par_parti=None, on_partie=None, stress_enabled=False, stress_severity=1.0):
    resultats = {}
    regions = {}
    details = {}
    alertes = {}

    tend_hist, tend_reg = simuler(None, annees, stress_enabled=stress_enabled, stress_severity=stress_severity)
    resultats["tendanciel"] = tend_hist
    regions["tendanciel"] = tend_reg
    details["tendanciel"] = _build_details(None, annees)
    alertes["tendanciel"] = [a for h in tend_hist for a in h.get("alertes", [])]

    prog_list = list(programmes.items())
    total = len(prog_list)
    for i, (pid, policy) in enumerate(prog_list):
        if on_partie:
            on_partie(i + 1, total, pid)
        converted = convertir(policy)
        hist, reg = simuler(converted, annees, stress_enabled=stress_enabled, stress_severity=stress_severity)
        resultats[pid] = hist
        regions[pid] = reg
        details[pid] = _build_details(converted, annees)
        alertes[pid] = [a for h in hist for a in h.get("alertes", [])]

    return resultats, regions, details, alertes
