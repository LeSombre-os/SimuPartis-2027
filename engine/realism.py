# -*- coding: utf-8 -*-
"""Garde-fous de réalisme économique pour le moteur SimuPartis.

But : empêcher le moteur de produire des scénarios physiquement
impossibles (chômage à 2 %, dette à 500 %, etc.) et marquer
quand une sortie sort de la zone de crédibilité.
"""

from __future__ import annotations

# Bornes macroéconomiques pour la France (ordres de grandeur INSEE / BdF)
CHOMAGE_MIN = 3.0   # plein emploi structurel théorique bas
CHOMAGE_MAX = 20.0  # crise majeure
INFLATION_MIN = -0.02
INFLATION_MAX = 0.08
DETTE_MAX_PCT = 250.0  # niveau Japon, jamais dépassé historiquement par la France
DEFICIT_MAX_PCT = 15.0
PIB_MIN_VAR = -0.10   # -10 % sur une année (ordre Covid 2020)
PIB_MAX_VAR = 0.10    # +10 % (reprise post-choc)


def clamp(value: float, minimum: float, maximum: float) -> float:
    return max(minimum, min(maximum, value))


def clamp_chomage(value: float) -> float:
    return clamp(value, CHOMAGE_MIN, CHOMAGE_MAX)


def clamp_inflation(value: float) -> float:
    return clamp(value, INFLATION_MIN, INFLATION_MAX)


def clamp_dette(value: float) -> float:
    return clamp(value, 0.0, DETTE_MAX_PCT)


def clamp_deficit(value: float) -> float:
    return clamp(value, -DEFICIT_MAX_PCT, DEFICIT_MAX_PCT)


def clamp_pib_variation(value: float) -> float:
    return clamp(value, PIB_MIN_VAR, PIB_MAX_VAR)


def validation_etat(etat: dict) -> list[str]:
    """Retourne la liste des dérives détectées sur l'état courant."""
    alertes: list[str] = []
    ch = etat.get("chomage", 0)
    if ch < 4.0:
        alertes.append(f"Chômage anormalement bas ({ch:.1f} %): sous NAIRU structurel")
    if ch > 15.0:
        alertes.append(f"Chômage très élevé ({ch:.1f} %): scénario de crise majeure")
    inf = etat.get("inflation", 0) * 100
    if inf > 5.0:
        alertes.append(f"Inflation élevée ({inf:.1f} %/an): risque de perte de compétitivité")
    dette = etat.get("dette_publique_pct", 0)
    if dette > 130.0:
        alertes.append(f"Dette publique > 130 % PIB ({dette:.1f} %): prime de risque probable")
    deficit = etat.get("deficit_pct", 0)
    if deficit > 8.0:
        alertes.append(f"Déficit > 8 % PIB ({deficit:.1f} %): trajectoire budgétaire fragile")
    return alertes


def fiabilite_message(niveau: str) -> str:
    messages = {
        "mesure": "Donnée mesurée (source statistique)",
        "estimee": "Estimation chiffrée (source institutionnelle)",
        "speculative": "Hypothèse de travail (à vérifier)",
    }
    return messages.get(niveau, "Non documenté")
