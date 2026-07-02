COEFFICIENTS = {
    # ---- Ménages ----
    "mpc": {
        "valeur": 0.75,
        "source": "Jappelli & Pistaferri (2010) — propension marginale à consommer (revenu permanent)",
    },
    "mpc_bas_revenus": {
        "valeur": 0.90,
        "source": "Carroll et al. (2017) — ménages modestes: MPC plus élevée",
    },
    "mpc_hauts_revenus": {
        "valeur": 0.40,
        "source": "Dynan et al. (2004) — ménages aisés: MPC plus faible",
    },
    "elasticite_offre_travail": {
        "valeur": 0.10,
        "source": "Chetty (2012) — élasticité extensive de l'offre de travail",
    },

    # ---- Entreprises ----
    "elasticite_investissement_profit": {
        "valeur": 0.40,
        "source": "Chirinko (1993), Hassett & Hubbard (2002) — I/K élasticité au coût du capital ~ -0.25 à -0.5",
    },
    "elasticite_emploi_salaire": {
        "valeur": -0.30,
        "source": "Hamermesh (1993) — élasticité-prix de la demande de travail ~ -0.3",
    },
    "elasticite_emploi_production": {
        "valeur": 0.50,
        "source": "Okun (1962) / Ball et al. (2017) — emploi suit PIB avec coeff ~0.5",
    },
    "markup_moyen": {
        "valeur": 0.30,
        "source": "Insee (2023) — taux de marge des entreprises françaises ~30%",
    },
    "part_capital_cobb_douglas": {
        "valeur": 0.33,
        "source": "Cobb-Douglas standard: α ≈ 1/3 pour le capital",
    },
    "depreciation_capital": {
        "valeur": 0.06,
        "source": "Comptabilité nationale — taux de dépréciation annuel du capital fixe ~6%",
    },
    "taux_investissement_tendanciel": {
        "valeur": 0.22,
        "source": "Insee — FBCF/PIB ~22% en France (moyenne 2015-2025)",
    },

    # ---- Fiscalité ----
    "elasticite_base_is_taux": {
        "valeur": -0.30,
        "source": "Devereux (2007) — élasticité de la base IS au taux: -0.3",
    },
    "elasticite_base_isf_taux": {
        "valeur": -0.40,
        "source": "Lefebvre & al. (2023) — élasticité patrimoine au taux ISF: -0.3 à -0.5",
    },
    "delocalisation_capital_taux": {
        "valeur": 0.08,
        "source": "De Mooij & Ederveen (2008) — semi-élasticité: +1pt d'IS = +8% sorties de capitaux",
    },
    "taux_moyen_is_ue": {
        "valeur": 0.215,
        "source": "UE (2025) — taux moyen IS dans l'Union Européenne (hors France)",
    },
    "taux_effectif_cs_employeur": {
        "valeur": 0.40,
        "source": "Urssaf — taux moyen cotisations employeur (hors allégements)",
    },
    "taux_effectif_cs_salarie": {
        "valeur": 0.11,
        "source": "Urssaf — taux moyen cotisations salarié",
    },

    # ---- Macro ----
    "okun_coeff": {
        "valeur": -0.35,
        "source": "Okun (1962) — 1% ΔPIB → -0.35pt Δchômage",
    },
    "phillips_coeff": {
        "valeur": -0.25,
        "source": "Blanchard (2016) — courbe de Phillips: -0.25 pour la France",
    },
    "nairu": {
        "valeur": 7.5,
        "source": "OCDE (2025) — NAIRU France estimé ~7-8%",
    },
    "inertie_inflation": {
        "valeur": 0.70,
        "source": "Blanchard & Cerutti (2014) — inertie prix: 0.6-0.8",
    },
    "multiplicateur_fiscal_court_terme": {
        "valeur": 0.80,
        "source": "Blanchard & Leigh (2013) — multiplicateur budgétaire 0.5-1.5",
    },
    "taux_interet_long_terme": {
        "valeur": 0.035,
        "source": "Banque de France (2026) — OAT 10 ans ~3.5%",
    },

    # ---- Commerce extérieur ----
    "propension_importer": {
        "valeur": 0.30,
        "source": "Insee — importations/PIB France ~30%",
    },
    "elasticite_export_taux_change": {
        "valeur": 0.50,
        "source": "M/L conditions — élasticité prix des exportations ~ -0.5",
    },
    "croissance_marche_exterieur": {
        "valeur": 0.03,
        "source": "FMI (2026) — croissance prévue des marchés à l'export ~3%/an",
    },

    # ---- Dette ----
    "taux_interet_emprunt": {
        "valeur": 0.035,
        "source": "Banque de France (2026) — OAT 10 ans",
    },

    # ---- CO2 / Énergie ----
    "elasticite_co2_pib": {
        "valeur": 0.70,
        "source": "Pindyck (2021) — élasticité CO₂/PIB ~0.7 (découplage partiel)",
    },
    "elasticite_co2_prix_energie": {
        "valeur": -0.15,
        "source": "Labandeira et al. (2017) — élasticité-prix court terme CO₂: -0.1 à -0.2",
    },
    "cout_transition_verte_pib": {
        "valeur": 0.005,
        "source": "Pisani-Ferry (2025) — la transition coûte ~0.5% PIB/an en investissement",
    },

    # ---- Croissance ----
    "croissance_tendance": {
        "valeur": 0.015,
        "source": "Insee — croissance potentielle France ~1.5%/an (moyenne 2010-2025)",
    },
    "multiplicateur_demande": {
        "valeur": 0.50,
        "source": "Modèle semi-structurel: 1% d'écart de demande → +0.5% de croissance conjoncturelle",
    },
    "demande_residuelle_pib": {
        "valeur": 0.12,
        "source": "Comptabilité nationale: logement (6%) + investissement public (3%) + stocks (0.5%) + divers (2.5%)",
    },
}
