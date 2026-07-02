from data.calibration import COEFFICIENTS as C


def compute_firm_investment(etat, params):
    profit_rate = etat["gos"] / etat["capital"]
    profit_rate_net = profit_rate * (1 - params["taux_is"])
    ecart_profit = profit_rate_net - 0.08
    ecart_taux = params.get("taux_interet_emprunt", 0.035) - 0.035
    i_ratio = (
        C["taux_investissement_tendanciel"]["valeur"]
        + C["elasticite_investissement_profit"]["valeur"] * ecart_profit
        - 0.5 * ecart_taux
    )
    if params.get("taux_superprofits", 0) > 0:
        penalite = params["taux_superprofits"] * 0.3
        i_ratio -= penalite * 0.5
    i_ratio = max(0.08, min(0.32, i_ratio))
    return i_ratio * etat["pib_nominal"]


def compute_firm_pricing(etat, params):
    if etat["emploi"] <= 0 or etat["pib_reel"] <= 0:
        return etat["prix"]
    ulc = etat["salaire_moyen"] * etat["emploi"] / etat["pib_reel"]
    cs_allege = 0.05 if params.get("cs_employeur_allege") else 0
    ulc_ajuste = ulc * (1 + C["markup_moyen"]["valeur"]) * max(0.85, 1 - cs_allege * 0.3)
    tva_eff = _tva_effective(params)
    nouveau_prix = ulc_ajuste / max(0.7, 1 - tva_eff)
    prix_min = etat["prix"] * 0.95
    prix_max = etat["prix"] * 1.15
    return max(prix_min, min(prix_max, nouveau_prix))


def compute_labor_demand(etat):
    delta_y = (etat["pib_reel"] / max(etat.get("pib_reel_prev", etat["pib_reel"]), 1) - 1)
    delta_w = (etat["salaire_reel"] / max(etat.get("salaire_reel_prev", etat["salaire_reel"]), 1) - 1)
    croissance_emploi = (
        C["elasticite_emploi_production"]["valeur"] * delta_y
        + C["elasticite_emploi_salaire"]["valeur"] * delta_w
    )
    croissance_emploi = max(-0.05, min(0.05, croissance_emploi))
    return etat["emploi"] * (1 + croissance_emploi)


def compute_wages(etat, params):
    inflation_attendue = (
        C["inertie_inflation"]["valeur"] * etat.get("inflation", 0.02)
        + (1 - C["inertie_inflation"]["valeur"]) * 0.02
    )
    ecart_chomage = etat["chomage"] - C["nairu"]["valeur"]
    smic_real = params.get("smic_brut", 1823) / (etat.get("prix", 1) / etat.get("prix_base", 1))
    salaire_moyen_real_prev = etat.get("salaire_moyen", 2300) / (etat.get("prix", 1) / max(etat.get("prix_base", 1), 1))

    croissance_salariale = (
        inflation_attendue
        + C.get("productivite_croissance", {}).get("valeur", 0.008)
        + C["phillips_coeff"]["valeur"] * ecart_chomage * 0.01
    )

    # SMIC ratchet: smic is monthly, salaire_moyen is annual → convert to annual (×12)
    smic_annual = smic_real * 12
    seuil_smic = salaire_moyen_real_prev * 0.45
    if smic_annual > seuil_smic and salaire_moyen_real_prev > 0:
        effet_smic = (smic_annual / seuil_smic - 1) * 0.3
        effet_smic = min(0.05, effet_smic)
        croissance_salariale += effet_smic

    croissance_salariale = max(-0.03, min(0.10, croissance_salariale))
    return etat["salaire_moyen"] * (1 + croissance_salariale)


def compute_household_consumption(etat, params):
    revenu_dispo = etat["revenu_brut_ménages"] - etat["impot_revenu"] - etat["cotisations_salariales"] - etat["isf_paye"]
    # MPC différencié par niveau de revenu basé sur le Gini
    gini = etat.get("gini", 0.30)
    part_bas_revenus = max(0.1, min(0.9, 1 - gini * 2))
    mpc = (C["mpc_bas_revenus"]["valeur"] * part_bas_revenus
           + C["mpc_hauts_revenus"]["valeur"] * (1 - part_bas_revenus))
    if etat.get("gini", 0.3) > 0.35:
        mpc += 0.05
    consommation = mpc * max(0, revenu_dispo)
    if params.get("gel_loyers"):
        consommation *= 1.01
    conso_pib_ratio = consommation / max(etat.get("pib_nominal", 1), 1)
    # Ricardian partial: high deficit → households anticipate future taxes
    deficit_structural = etat.get("deficit_pct", 0)
    if deficit_structural > 6.0:
        ricardian_penalty = (deficit_structural - 6.0) * 0.005
        consommation *= (1 - min(0.10, ricardian_penalty))
    conso_pib_min = 0.35
    conso_pib_max = 0.75
    if conso_pib_ratio < conso_pib_min:
        consommation = etat.get("pib_nominal", 1) * conso_pib_min
    elif conso_pib_ratio > conso_pib_max:
        consommation = etat.get("pib_nominal", 1) * conso_pib_max
    return consommation


def compute_capital_relocation(etat, params):
    ecart_is = params["taux_is"] - C["taux_moyen_is_ue"]["valeur"]
    if ecart_is < 0:
        # Inflow: IS below EU average attracts foreign capital
        entree = -C["delocalisation_capital_taux"]["valeur"] * ecart_is * etat["capital"]
        return -entree
    sortie = C["delocalisation_capital_taux"]["valeur"] * ecart_is * etat["capital"]
    return sortie


def _tva_effective(params):
    return params.get("tva_std", 0.20) * 0.6 + params.get("tva_inter", 0.10) * 0.2 + params.get("tva_reduite", 0.055) * 0.2
