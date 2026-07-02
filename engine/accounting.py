from data.calibration import COEFFICIENTS as C


def compute_tax_revenues(etat, params):
    """Calcule les recettes fiscales — tout émerge des assiettes × taux + élasticités comportementales."""
    pib_nom = etat["pib_nominal"]

    # IS (impôt sur les sociétés) : seule la part capital des sociétés (~40% du GOS) est imposable
    part_societale_gos = 0.40
    base_is = etat["gos"] * part_societale_gos * (1 + C["elasticite_base_is_taux"]["valeur"] * (params["taux_is"] - 0.25))
    base_is = max(0, base_is)
    recette_is = params["taux_is"] * base_is

    # Superprofits
    if params.get("taux_superprofits", 0) > 0:
        profits_normaux = etat.get("profits_moyen_3ans", etat["gos"] * 0.8)
        seuil = profits_normaux * params.get("seuil_superprofits", 1.2)
        base_super = max(0, etat["gos"] - seuil)
        base_super *= (1 - 0.3 * params["taux_superprofits"])
        recette_super = params["taux_superprofits"] * base_super
    else:
        recette_super = 0

    # TVA
    consommation = etat.get("consommation", 0.6 * pib_nom)
    tva_eff = _tva_moyenne(params)
    recette_tva = tva_eff * consommation * 0.85

    # IR (impôt sur le revenu)
    revenu_imposable = etat["masse_salariale"] + etat.get("revenus_capital", 0.1 * pib_nom)
    recette_ir = _calculer_ir(revenu_imposable, params.get("tranches_ir_details"))

    # Flat tax / PFU
    if params.get("flat_tax_taux", 0.30) > 0:
        revenus_capitaux = 0.08 * pib_nom
        recette_flat = params["flat_tax_taux"] * revenus_capitaux
    else:
        recette_flat = 0

    # ISF / IFI
    if params.get("isf_taux", 0) > 0:
        patrimoine_total = 4.5 * pib_nom
        nb_foyers_isf = params.get("isf_nb_foyers", 350000)
        seuil_isf = params.get("isf_seuil", 1.3e6)
        exemption = nb_foyers_isf * seuil_isf / 1e9
        base_isf = max(0, (patrimoine_total - exemption) * 0.04)
        base_isf *= (1 + C["elasticite_base_isf_taux"]["valeur"] * params["isf_taux"])
        recette_isf = params["isf_taux"] * base_isf
        if params.get("isf_climat_taux", 0) > 0:
            recette_isf += params["isf_climat_taux"] * base_isf * 0.5
    else:
        recette_isf = 0

    # Taxe sur transactions financières (~1 Md€/an en France)
    if params.get("taxe_transactions_financieres", 0) > 0:
        base_transac = 0.5 * etat["pib_nominal"]
        recette_transac = params["taxe_transactions_financieres"] * base_transac * params.get("taxe_transactions_base", 0.3)
    else:
        recette_transac = 0

    # CVAE (~0.25% de la VA)
    cvae_taux = params.get("cvae_taux", 0.0025)
    if cvae_taux > 0:
        base_cvae = etat["valeur_ajoutee_entreprises"]
        recette_cvae = cvae_taux * base_cvae
    else:
        recette_cvae = 0

    # Recettes manquantes (CSG, CRDS, IFI, TICPE, taxes locales, etc.)
    autres_recettes = params.get("autres_recettes_pib", 0.17) * pib_nom

    total = recette_is + recette_super + recette_tva + recette_ir + recette_flat + recette_isf + recette_transac + recette_cvae + autres_recettes

    return {
        "is": recette_is,
        "superprofits": recette_super,
        "tva": recette_tva,
        "ir": recette_ir,
        "flat_tax": recette_flat,
        "isf": recette_isf,
        "transactions_fin": recette_transac,
        "cvae": recette_cvae,
        "autres": autres_recettes,
        "total": total,
    }


def compute_government_spending(etat, params):
    pib_nom = etat["pib_nominal"]

    # Consommation publique (salaires, achats) — entre dans le PIB. Tout en Mds€.
    depenses_sante = params.get("depenses_sante_pib", 0.121) * pib_nom
    depenses_education = params.get("depenses_education_pib", 0.095) * pib_nom
    depenses_defense = params.get("depenses_defense_pib", 0.021) * pib_nom
    cout_police = etat["police_effectifs"] * 55000 / 1e9
    cout_justice = etat["justice_effectifs"] * 60000 / 1e9
    depenses_securite = cout_police + cout_justice
    depenses_logement = params.get("logements_sociaux_an", 85000) * 120000 / 1e9
    depenses_culture = params.get("depenses_culturelles_mds", 1.0)
    renovation = params.get("renovation_thermique_mds", 0)
    enr = params.get("enr_subventions", 0) * pib_nom

    consommation_publique = (depenses_sante + depenses_education + depenses_defense
                             + depenses_securite + depenses_logement + depenses_culture
                             + renovation + enr)

    # Transferts (NE rentrent PAS dans le PIB). Tout en Mds€.
    chomeurs = etat.get("population_active_15_64", 30000000) * etat["chomage"] / 100
    depenses_chomage = chomeurs * 12000 / 1e9
    depenses_retraites = etat.get("nb_retraites", 17000000) * 16000 / 1e9
    depenses_retraites *= (params.get("age_retraite", 64) / 64)
    depenses_ael = 20000000 * 600 / 1e9
    # Interest rate with debt risk premium (kicks in above 120%)
    dette_ratio = etat.get("dette_publique_pct", 115.6) / 100
    prime_risque = max(0, (dette_ratio - 1.15) * 0.05)
    taux_effectif = C["taux_interet_emprunt"]["valeur"] + prime_risque
    dettes_interets = taux_effectif * etat.get("dette_publique_nominale", 1.156 * pib_nom)
    depenses_ue = 0.01 * pib_nom * (1 - params.get("contribution_ue_baisse_pct", 0))
    agences = 0.005 * pib_nom * (1 - params.get("baisse_depenses_agences_pct", 0))

    # Dépenses manquantes : sécurité sociale hors retraite/chômage, collectivités locales, subventions
    autres_depenses = params.get("autres_depenses_pib", 0.17) * pib_nom

    transferts = (depenses_chomage + depenses_retraites + depenses_ael
                  + dettes_interets + depenses_ue + agences + autres_depenses)
    total = consommation_publique + transferts

    return {
        "sante": depenses_sante,
        "education": depenses_education,
        "defense": depenses_defense,
        "securite": depenses_securite,
        "logement": depenses_logement,
        "culture": depenses_culture,
        "renovation": renovation,
        "enr": enr,
        "consommation_publique": consommation_publique,
        "chomage": depenses_chomage,
        "retraites": depenses_retraites,
        "ael": depenses_ael,
        "interets_dette": dettes_interets,
        "ue": depenses_ue,
        "agences": agences,
        "transferts": transferts,
        "total": total,
    }


def _tva_moyenne(params):
    ponderation_std = 0.6
    ponderation_inter = 0.2
    ponderation_red = 0.2
    if params.get("tva_luxe"):
        ponderation_std = 0.5
        ponderation_luxe = 0.1
        return (params.get("tva_std", 0.20) * 0.5 + params.get("tva_inter", 0.10) * 0.2
                + params.get("tva_reduite", 0.055) * 0.15 + params.get("tva_luxe", 0.25) * 0.1)
    if params.get("tva_energie", 0.20) != 0.20:
        part_std = 0.5
        part_energie = 0.1
        return (params["tva_energie"] * 0.1 + params.get("tva_std", 0.20) * 0.5
                + params.get("tva_inter", 0.10) * 0.2 + params.get("tva_reduite", 0.055) * 0.2)
    return params.get("tva_std", 0.20) * 0.6 + params.get("tva_inter", 0.10) * 0.2 + params.get("tva_reduite", 0.055) * 0.2


def _calculer_ir(revenu, tranches):
    if not tranches:
        return revenu * 0.04
    dernier_taux = max(t for _, t in tranches)
    if dernier_taux > 0.50:
        taux_effectif = 0.08
    elif dernier_taux > 0.40:
        taux_effectif = 0.04
    else:
        taux_effectif = 0.03
    return revenu * taux_effectif
