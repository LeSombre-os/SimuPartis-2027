BASELINE = {
    "pib": {"valeur": 3010, "unite": "Mds €", "sens": "+", "annee": 2026, "source": "INSEE, comptes nationaux 2025, PIB 2991 Mds€ en 2025, croissance quasi-nulle Q1 2026"},
    "chomage": {"valeur": 8.1, "unite": "%", "sens": "-", "annee": 2026, "source": "INSEE, taux de chômage Q1 2026"},
    "inflation": {"valeur": 2.4, "unite": "%", "sens": "-", "annee": 2026, "source": "INSEE, mai 2026, glissement annuel"},
    "dette_publique": {"valeur": 115.6, "unite": "% PIB", "sens": "-", "annee": 2025, "source": "INSEE, dette Maastricht fin 2025"},
    "deficit_public": {"valeur": 5.1, "unite": "% PIB", "sens": "-", "annee": 2025, "source": "INSEE, déficit public 2025 (152,5 Mds€)"},
    "smic_net": {"valeur": 1450, "unite": "€/mois", "sens": "+", "annee": 2026, "source": "Urssaf, SMIC net ~1443€ janv 2026, ~1460€ juin 2026"},
    "pouvoir_achat": {"valeur": 100.0, "unite": "Indice base 100", "sens": "+", "annee": 2026, "source": "Base 100 (référence début mandat)"},
    "gini": {"valeur": 0.30, "unite": "0-1", "sens": "-", "annee": 2025, "source": "INSEE, 0.297 en 2023, tendance haussière"},
    "taux_pauvrete": {"valeur": 15.6, "unite": "%", "sens": "-", "annee": 2025, "source": "INSEE, 15.4% en 2023, tendance haussière"},
    "logements_sociaux": {"valeur": 85000, "unite": "nb/an", "sens": "+", "annee": 2025, "source": "Ministère Logement, ~80-90 000/an (estimation)"},
    "depenses_sante": {"valeur": 12.1, "unite": "% PIB", "sens": "-", "annee": 2024, "source": "DREES, dépenses santé ~12.1% PIB"},
    "depenses_education": {"valeur": 9.5, "unite": "% PIB", "sens": "-", "annee": 2024, "source": "MEN, dépenses éducation ~9.5% PIB"},
    "co2": {"valeur": 364, "unite": "Mt CO₂e", "sens": "-", "annee": 2025, "source": "Citepa, estimation 2025 (hors puits de carbone)"},
    "part_enr": {"valeur": 27.0, "unite": "% mix électrique", "sens": "+", "annee": 2025, "source": "RTE, bilan électrique 2025 (ENR ≈ 27% du mix)"},
    "qualite_air": {"valeur": 100.0, "unite": "Indice base 100", "sens": "+", "annee": 2026, "source": "Base 100 (référence début mandat)"},
    "criminalite": {"valeur": 100.0, "unite": "Indice base 100", "sens": "-", "annee": 2025, "source": "SSMSI, base 100 (homicides 982, violences +5% en 2025)"},
    "effectifs_police": {"valeur": 250000, "unite": "nb", "sens": "+", "annee": 2025, "source": "Ministère Intérieur, estimation ~250 000 policiers+gendarmes"},
    "solde_migratoire": {"valeur": 176000, "unite": "nb/an", "sens": None, "annee": 2025, "source": "INSEE, solde migratoire estimé 2025"},
    "depenses_defense": {"valeur": 2.1, "unite": "% PIB", "sens": "-", "annee": 2025, "source": "Ministère Armées, budget défense ~2.1% PIB (LPM)"},
}

PARAM_DEFINITIONS = {
    "pib": {"label": "PIB", "groupe": "economie", "description": "Produit Intérieur Brut"},
    "chomage": {"label": "Chômage", "groupe": "economie", "description": "Taux de chômage (BIT)"},
    "inflation": {"label": "Inflation", "groupe": "economie", "description": "Taux d'inflation (IPC)"},
    "dette_publique": {"label": "Dette publique", "groupe": "economie", "description": "Dette brute au sens de Maastricht"},
    "deficit_public": {"label": "Déficit public", "groupe": "economie", "description": "Déficit public (% PIB, convention européenne, négatif = déficit)"},
    "smic_net": {"label": "SMIC net", "groupe": "economie", "description": "Salaire minimum net mensuel"},
    "pouvoir_achat": {"label": "Pouvoir d'achat", "groupe": "economie", "description": "Indice du pouvoir d'achat des ménages"},
    "gini": {"label": "Gini", "groupe": "social", "description": "Coefficient d'inégalité des revenus"},
    "taux_pauvrete": {"label": "Taux de pauvreté", "groupe": "social", "description": "Part de la population sous seuil de pauvreté (60% médian)"},
    "logements_sociaux": {"label": "Logements sociaux", "groupe": "social", "description": "Nombre de logements sociaux construits par an"},
    "depenses_sante": {"label": "Dépenses santé", "groupe": "social", "description": "Dépenses de santé en % du PIB"},
    "depenses_education": {"label": "Dépenses éducation", "groupe": "social", "description": "Dépenses d'éducation en % du PIB"},
    "co2": {"label": "CO₂", "groupe": "environnement", "description": "Émissions de CO₂ équivalent (hors puits)"},
    "part_enr": {"label": "Part ENR", "groupe": "environnement", "description": "Part des énergies renouvelables dans le mix électrique"},
    "qualite_air": {"label": "Qualité de l'air", "groupe": "environnement", "description": "Indice de qualité de l'air"},
    "criminalite": {"label": "Criminalité", "groupe": "securite", "description": "Indice de criminalité (homicides, violences, vols)"},
    "effectifs_police": {"label": "Effectifs police", "groupe": "securite", "description": "Effectifs police et gendarmerie"},
    "solde_migratoire": {"label": "Solde migratoire", "groupe": "securite", "description": "Solde migratoire annuel"},
    "depenses_defense": {"label": "Dépenses défense", "groupe": "securite", "description": "Dépenses de défense et sécurité en % du PIB"},
}

GROUPES = {
    "economie": "Économie",
    "social": "Social",
    "environnement": "Environnement",
    "securite": "Sécurité & Immigration",
}


def get_baseline_values():
    return {k: v["valeur"] for k, v in BASELINE.items()}


def get_baseline_info():
    return BASELINE
