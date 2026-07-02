RN_POLICY = {
    "nom": "La France selon nous 2027",
    "params_an1": {
        "tva_energie": 0.055,
        "tva_std": 0.20,
        "cvae_taux": 0.0,
        "cs_employeur_allege": True,
        "smic_brut": 1950,
        "cotisations_salariales_baisse": 0.02,
        "age_retraite": 62,
        "retraite_carriere_longue_age": 60,
        "age_retraite_carriere_longue": 60,
        "police_effectifs": 15000,
        "gendarmerie_effectifs": 5000,
        "justice_effectifs": 2000,
        "immigration_quotas": -0.40,
        "immigration_objectif": "restrictif",
        "depenses_defense_pib": 0.030,
        "gel_loyers": True,
        "taxe_transactions_financieres": 0.003,
        "taxe_transactions_base": 0.50,
        "lutte_fraude_sociale_mds": 2.0,
        "depenses_education_pib": 0.090,
        "baisse_depenses_agences_pct": 0.20,
        "contribution_ue_baisse_pct": 0.20,
        "logements_sociaux_an": 50000,
    },
    "params_an2": {
        "tva_std": 0.18,
        "cs_employeur_allege_taux": 0.05,
        "depenses_defense_pib": 0.032,
        "police_effectifs": 25000,  # cumul 2 ans
    },
    "params_an3": {
        "depenses_defense_pib": 0.035,
        "police_effectifs": 30000,  # cumul 3 ans
    },
}
