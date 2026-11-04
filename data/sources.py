# -*- coding: utf-8 -*-
"""Registre de provenance des données et hypothèses du simulateur."""

SOURCES = {
    "programmes": [
        {"label": "La France Insoumise", "url": "https://programme.lafranceinsoumise.fr/"},
        {"label": "Rassemblement National", "url": "https://rassemblementnational.fr/"},
        {"label": "Les Écologistes", "url": "http://les-ecologistes.fr/"},
        {"label": "Horizons", "url": "https://horizonsleparti.fr/"},
        {"label": "Renaissance", "url": "https://parti-renaissance.fr/"},
        {"label": "Les Républicains", "url": "https://republicains.fr/"},
        {"label": "Reconquête", "url": "https://www.reconquete.com/"},
        {"label": "PCF", "url": "https://pcf.fr/"},
        {"label": "Nouvelle Énergie", "url": "https://fr.wikipedia.org/wiki/Nouvelle_%C3%89nergie"},
    ],
    "votes": [
        "Assemblée nationale — débats et motions publics de 2023 à 2026",
        "https://www.assemblee-nationale.fr/",
    ],
    "macro": [
        "INSEE - comptes nationaux et conjoncture",
        "Banque de France - dette, déficit et taux",
        "Citepa - émissions de CO2",
        "RTE - mix électrique et ENR",
        "OFCE - analyse macroéconomique",
    ],
    "limites": [
        "Simulation comparative et non prédiction",
        "Mesures individuelles appliquées comme paramètres chiffrés",
        "Axes idéologiques dérivés de positions publiques et dispositifs parlementaires",
    ],
}


def get_sources(parti_id):
    return SOURCES["programmes"]


def get_all_sources_text():
    lines = ["Programmes :"]
    for item in SOURCES["programmes"]:
        lines.append(f'- {item["label"]}: {item["url"]}')
    lines.append("\nVotes / sources parlementaires :")
    for item in SOURCES["votes"]:
        lines.append(f'- {item}')
    lines.append("\nMacro :")
    for item in SOURCES["macro"]:
        lines.append(f'- {item}')
    return "\n".join(lines)