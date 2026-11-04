# Pure extraction (no behavior change) reference: helpers/macro logic extracted from engine/simulator.py.
# Source: engine/simulator.py

OKUN_COEFF = -0.35
NAIRU = 7.5
PHILLIPS_COEFF = -0.3
INFLATION_CIBLE = 2.0
INERTIE_INFLATION = 0.7
TAUX_INTERET_MOYEN = 0.025
MULTIPLICATEUR_BUDGETAIRE = 0.2
EFFET_SMIC_PIB = 0.015
EFFET_POLICE_PIB = -1e-6
SEUIL_CHOMAGE_INITIAL = 8.1
EFFET_SMIC_INFLATION = 0.002
EFFET_SMIC_CHOMAGE = 0.001
EFFET_CO2_PIB = 0.05
EFFET_IMMIGRATION_PIB = 0.005
EFFET_PAUVERTE_CHOMAGE = 0.5
EFFET_PAUVERTE_GINI = 0.3


def _compute_okun(parametres, pib_delta_pct):
    delta_chomage_attendu = OKUN_COEFF * pib_delta_pct
    if abs(delta_chomage_attendu) > 0.05:
        parametres["chomage"] += delta_chomage_attendu
        return delta_chomage_attendu
    return 0.0


def _compute_phillips(parametres):
    ecart_chomage = parametres["chomage"] - NAIRU
    pression_inflation = PHILLIPS_COEFF * ecart_chomage * 0.1
    nouvelle_inflation = INERTIE_INFLATION * parametres["inflation"] + (1 - INERTIE_INFLATION) * (INFLATION_CIBLE + pression_inflation)
    parametres["inflation"] = nouvelle_inflation
    return pression_inflation


def _compute_debt_interest(parametres):
    dette_initiale_pct = parametres.get("dette_initiale", parametres["dette_publique"])
    dette_courante_pct = parametres["dette_publique"]
    interets_initiaux = dette_initiale_pct * TAUX_INTERET_MOYEN
    interets_courants = dette_courante_pct * TAUX_INTERET_MOYEN
    surcote_interets = interets_courants - interets_initiaux
    if surcote_interets > 0.01:
        parametres["deficit_public"] += surcote_interets
        return surcote_interets
    return 0.0


def _compute_multiplier(parametres):
    deficit = parametres["deficit_public"]
    deficit_ref = parametres.get("deficit_initial", deficit)
    delta_deficit_pct = deficit - deficit_ref
    delta_capped = min(max(delta_deficit_pct, -3), 5)
    bonus_croissance_pct = delta_capped * MULTIPLICATEUR_BUDGETAIRE * 0.01
    pib_add = bonus_croissance_pct * parametres["pib"]
    parametres["pib"] += pib_add
    if abs(pib_add) > 0.1:
        return pib_add
    return 0.0


def _compute_smic_effects(parametres):
    smic_initial = parametres.get("smic_initial", parametres["smic_net"])
    smic_courant = parametres["smic_net"]
    delta_smic = smic_courant - smic_initial
    if abs(delta_smic) < 10:
        return []
    centaines = delta_smic / 100
    effets = []
    delta_inflation = centaines * EFFET_SMIC_INFLATION * 100
    if delta_inflation > 0.01:
        parametres["inflation"] += delta_inflation
        effets.append({
            "nom": "SMIC → Inflation",
            "cible": "inflation",
            "delta": round(delta_inflation, 2),
            "source": f"+{int(centaines*100)}€ SMIC = +{delta_inflation:.1f}pt inflation (répercussion coûts)"
        })
    delta_chomage = centaines * EFFET_SMIC_CHOMAGE * 100
    if delta_chomage > 0.01:
        parametres["chomage"] += delta_chomage
        effets.append({
            "nom": "SMIC → Chômage",
            "cible": "chomage",
            "delta": round(delta_chomage, 2),
            "source": f"+{int(centaines*100)}€ SMIC = +{delta_chomage:.1f}pt chômage (effet coût)"
        })
    if delta_smic > 50:
        delta_pib = delta_smic * EFFET_SMIC_PIB
        parametres["pib"] += delta_pib
        effets.append({
            "nom": "SMIC → PIB",
            "cible": "pib",
            "delta": round(delta_pib, 2),
            "source": f"+{int(delta_smic)}€ SMIC = +{delta_pib:.1f}Mds€ PIB (consommation accrue)"
        })
    return effets


def _compute_transition_effects(parametres):
    effets = []
    co2_initial = parametres.get("co2_initial", parametres["co2"])
    co2_courant = parametres["co2"]
    delta_co2_pct = ((co2_courant - co2_initial) / co2_initial) * 100 if co2_initial else 0
    if delta_co2_pct < -0.5:
        cout_pib = delta_co2_pct * EFFET_CO2_PIB * 0.01
        parametres["pib"] += cout_pib
        effets.append({
            "nom": "Transition écologique → PIB",
            "cible": "pib",
            "delta": round(cout_pib, 2),
            "source": f"Réduction CO₂ de {delta_co2_pct:.1f}% = coût transition -{abs(cout_pib):.1f}Mds€ PIB"
        })
    solde_initial = parametres.get("solde_initial", parametres["solde_migratoire"])
    solde_courant = parametres["solde_migratoire"]
    delta_solde_pct = ((solde_courant - solde_initial) / solde_initial) * 100 if solde_initial else 0
    if delta_solde_pct < -5:
        cout_pib_imm = delta_solde_pct * EFFET_IMMIGRATION_PIB * 0.01
        parametres["pib"] += cout_pib_imm
        effets.append({
            "nom": "Immigration → PIB",
            "cible": "pib",
            "delta": round(cout_pib_imm, 2),
            "source": f"Solde migratoire -{abs(delta_solde_pct):.0f}% = impact PIB -{abs(cout_pib_imm):.1f}Mds€"
        })
    return effets


def _compute_social_effects(parametres):
    effets = []
    delta_pauvrete_chomage = (parametres["chomage"] - parametres.get("chomage_initial", parametres["chomage"])) * EFFET_PAUVERTE_CHOMAGE
    delta_pauvrete_gini = (parametres["gini"] - parametres.get("gini_initial", parametres["gini"])) * EFFET_PAUVERTE_GINI * 10
    delta_pauvrete = delta_pauvrete_chomage + delta_pauvrete_gini
    if abs(delta_pauvrete) > 0.05:
        parametres["taux_pauvrete"] += delta_pauvrete
        effets.append({
            "nom": "Chômage+Gini → Pauvreté",
            "cible": "taux_pauvrete",
            "delta": round(delta_pauvrete, 2),
            "source": f"Chômage Δ={parametres['chomage']-parametres.get('chomage_initial',parametres['chomage']):+.1f}, Gini Δ={parametres['gini']-parametres.get('gini_initial',parametres['gini']):+.3f}"
        })
    enr_courant = parametres["part_enr"]
    enr_ref = parametres.get("part_enr_initial", enr_courant)
    delta_qualite = min((enr_courant - enr_ref) * 0.5, 15)
    if abs(delta_qualite) > 0.5:
        parametres["qualite_air"] += delta_qualite
        effets.append({
            "nom": "ENR → Qualité air",
            "cible": "qualite_air",
            "delta": round(delta_qualite, 2),
            "source": f"Part ENR +{enr_courant-enr_ref:.1f}% → amélioration qualité air"
        })
    co2_initial = parametres.get("co2_initial", parametres["co2"])
    co2_courant = parametres["co2"]
    if co2_initial and co2_courant < co2_initial * 0.98:
        delta_qualite_co2 = ((co2_courant - co2_initial) / co2_initial) * (-10)
        delta_qualite_co2 = min(delta_qualite_co2, 10)
        if abs(delta_qualite_co2) > 0.5 and delta_qualite < 0.5:
            parametres["qualite_air"] += delta_qualite_co2
            effets.append({
                "nom": "CO₂ → Qualité air",
                "cible": "qualite_air",
                "delta": round(delta_qualite_co2, 2),
                "source": f"Baisse CO₂ de {((co2_courant/co2_initial)-1)*100:.1f}%"
            })
    return effets


def _compute_debt_dynamics(parametres):
    pib = parametres["pib"]
    deficit = parametres["deficit_public"]
    dette_courante_pct = parametres["dette_publique"]
    dette_valeur = dette_courante_pct * (pib / 100)
    nouvelle_dette_valeur = dette_valeur + deficit * (pib / 100)
    parametres["dette_publique"] = round((nouvelle_dette_valeur / pib) * 100, 2)
    return []


def _compute_consumption(parametres):
    chomage_init = parametres.get("chomage_initial", SEUIL_CHOMAGE_INITIAL)
    effet_consommation = -0.15 * (parametres["chomage"] - chomage_init)
    if abs(effet_consommation) > 0.01:
        parametres["pib"] += effet_consommation
        return [{
            "nom": "Consommation",
            "cible": "pib",
            "delta": round(effet_consommation, 2),
            "source": f"Boucle chômage → consommation → PIB (chômage Δ={parametres['chomage']-chomage_init:+.1f}pt)"
        }]
    return []


def appliquer_macro(parametres, annee):
    changements = []

    pib_initial = parametres.get("pib_initial", parametres["pib"])
    pib_courant = parametres["pib"]
    pib_delta_pct = ((pib_courant - pib_initial) / pib_initial) * 100

    okun_delta = _compute_okun(parametres, pib_delta_pct)
    if okun_delta != 0:
        changements.append({
            "nom": "Loi d'Okun",
            "cible": "chomage",
            "delta": round(okun_delta, 2),
            "source": f"Loi d'Okun (coeff {OKUN_COEFF}): PIB Δ={pib_delta_pct:+.1f}% → chômage Δ={okun_delta:+.2f}pt"
        })

    phillips_delta = _compute_phillips(parametres)
    changements.append({
        "nom": "Courbe de Phillips",
        "cible": "inflation",
        "delta": round(phillips_delta, 2),
        "source": f"Phillips (coeff {PHILLIPS_COEFF}): écart chômage-NAIRU={parametres['chomage']-NAIRU:+.1f}pt"
    })

    smic_effets = _compute_smic_effects(parametres)
    changements.extend(smic_effets)

    transition_effets = _compute_transition_effects(parametres)
    changements.extend(transition_effets)

    social_effets = _compute_social_effects(parametres)
    changements.extend(social_effets)

    consommation_effets = _compute_consumption(parametres)
    changements.extend(consommation_effets)

    interets = _compute_debt_interest(parametres)
    if interets > 0.01:
        changements.append({
            "nom": "Charge de la dette",
            "cible": "deficit_public",
            "delta": round(interets, 2),
            "source": f"Intérêts sur dette {TAUX_INTERET_MOYEN*100:.0f}% → +{interets:.2f}pt déficit"
        })

    multiplicateur = _compute_multiplier(parametres)
    if multiplicateur != 0:
        changements.append({
            "nom": "Multiplicateur budgétaire",
            "cible": "pib",
            "delta": round(multiplicateur, 2),
            "source": f"Multiplicateur {MULTIPLICATEUR_BUDGETAIRE}: effet déficit → PIB"
        })

    _compute_debt_dynamics(parametres)

    parametres["chomage"] = round(parametres["chomage"], 2)
    parametres["inflation"] = round(parametres["inflation"], 2)
    parametres["deficit_public"] = round(parametres["deficit_public"], 2)
    parametres["taux_pauvrete"] = round(parametres["taux_pauvrete"], 2)
    parametres["qualite_air"] = round(parametres["qualite_air"], 2)

    return changements


# --- Pure extraction from engine/simulator.py (_compute_residual) -----------------
def compute_residual(etat, params):
    """Residual demand ratio after C+I+G+NX. Pure extraction, no behavior change."""
    from data.calibration import COEFFICIENTS as C
    from engine.behaviors import compute_household_consumption, compute_firm_investment
    from engine.accounting import compute_government_spending

    consommation = compute_household_consumption(etat, params)
    investissement = compute_firm_investment(etat, params)
    depenses = compute_government_spending(etat, params)
    g_public = depenses["consommation_publique"]
    pib = etat["pib_nominal"]

    importations = C["propension_importer"]["valeur"] * (consommation + investissement + g_public)
    export_base = 0.30 * pib / max(params.get("taux_change_reel", 1.0), 0.001)
    exportations = export_base * (1 + C["croissance_marche_exterieur"]["valeur"])
    nx = max(-0.05 * pib, min(0.05 * pib, exportations - importations))

    c_ratio = consommation / max(pib, 1)
    i_ratio = investissement / max(pib, 1)
    g_ratio = g_public / max(pib, 1)
    nx_ratio = nx / max(pib, 1)

    return max(0.0, 1.0 - (c_ratio + i_ratio + g_ratio + nx_ratio))


_compute_residual = compute_residual
