# -*- coding: utf-8 -*-
"""
Repères de votes à l'Assemblée nationale utilisés pour objectiver les
positionnements des partis au-delà des programmes simulés.

Attention : il s'agit d'une synthèse pédagogique à vocation de discussion.
Les positions exactes, les amendements et les votes parlementaires doivent
être vérifiés sur le site de l'Assemblée nationale avant toute
réutilisation institutionnelle.
"""

VOTES = [
    {
        "id": "retraites-2023",
        "date": "2023-03-16",
        "titre": "Réforme des retraites (projet de loi)",
        "objet": "Vote du projet de loi portant réforme des retraites (recours à l'art. 49.3).",
        "resultat": "Adopté",
        "positions": {
            "lfi": "Contre",
            "pcf": "Contre",
            "ecologistes": "Contre",
            "rn": "Contre",
            "lr": "Divisé",
            "renaissance": "Pour",
            "horizons": "Pour",
            "reconquete": "Pour",
        },
        "source": "Assemblée nationale, débats publics de 2023",
        "fiabilite": " Synthèse pédagogique à vérifier",
    },
    {
        "id": "immigration-2023",
        "date": "2023-12-19",
        "titre": "Projet de loi immigration",
        "objet": "Vote final du projet de loi relatif au contrôle de l'immigration",
        "resultat": "Adopté (texte amendé et durci)",
        "positions": {
            "lfi": "Contre",
            "pcf": "Contre",
            "ecologistes": "Contre",
            "rn": "Pour",
            "lr": "Pour",
            "renaissance": "Pour",
            "horizons": "Pour",
            "reconquete": "Pour",
        },
        "source": "Assemblée nationale, débats publics de 2023-2024",
        "fiabilite": "Synthèse pédagogique à vérifier",
    },
    {
        "id": "budget-2025-censure",
        "date": "2024-12-04",
        "titre": "Motion de censure du gouvernement Barnier",
        "objet": "Motion de censure défendue en lien avec le débat budgétaire 2025.",
        "resultat": "Adoptée",
        "positions": {
            "lfi": "Pour censure",
            "pcf": "Pour censure",
            "ecologistes": "Pour censure",
            "rn": "Pour censure",
            "lr": "Divisé",
            "renaissance": "Contre censure",
            "horizons": "Contre censure",
            "reconquete": "Pour censure",
        },
        "source": "Débats publics de 2024",
        "fiabilite": "Synthèse pédagogique à vérifier",
    },
    {
        "id": "budget-2026",
        "date": "2025-12-23",
        "titre": "Budget pour 2026",
        "objet": "Examen du projet de loi de finances pour 2026.",
        "resultat": "Débattu / adoption reportée",
        "positions": {
            "lfi": "Contre",
            "pcf": "Contre",
            "ecologistes": "Contre",
            "rn": "Contre",
            "lr": "Divisé",
            "renaissance": "Pour",
            "horizons": "Pour",
            "reconquete": "Contre",
        },
        "source": "Débats publics de 2025-2026",
        "fiabilite": "Synthèse pédagogique à vérifier",
    },
]


def get_votes():
    return VOTES


def position_parti(vote, parti_id):
    return vote["positions"].get(parti_id, "Non exprimé")
