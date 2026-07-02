from data.regions import REGIONS


def compute_regional_outcomes(etat_national):
    resultats = {}
    total_pib_national = sum(r["pib_mds"] for r in REGIONS.values())
    for code, reg in REGIONS.items():
        poids_pib = reg["pib_mds"] / total_pib_national

        # Sensibilité régionale : industries exportatrices plus sensibles aux chocs
        sensibilité = 1.0 + 0.5 * (reg["poids_industrie"] - 0.17)

        # Choc national du PIB
        pib_nat_prev = etat_national.get("pib_reel_prev", etat_national["pib_reel"])
        croissance_nat = (etat_national["pib_reel"] / pib_nat_prev) - 1 if pib_nat_prev > 0 else 0

        # Croissance régionale
        croissance_reg = croissance_nat * sensibilité

        # PIB régional
        pib_reg_prev = etat_national.get(f"pib_reg_{code}_prev", reg["pib_mds"])
        pib_reg = pib_reg_prev * (1 + croissance_reg)

        # Emploi régional
        chomage_nat = etat_national["chomage"]
        chomage_reg_base = reg["chomage"]
        écart_chomage = chomage_nat - 8.1
        chomage_reg = chomage_reg_base + écart_chomage * sensibilité
        chomage_reg = max(3.0, min(20.0, chomage_reg))

        # Population active régionale
        pop_active = reg["population"] * 0.48
        emplois_reg = pop_active * (1 - chomage_reg / 100)

        # Revenu par habitant régional
        pib_par_tete = (pib_reg * 1e9) / reg["population"]

        resultats[code] = {
            "nom": reg["nom"],
            "pib_mds": round(pib_reg, 1),
            "croissance_pct": round(croissance_reg * 100, 2),
            "chomage": round(chomage_reg, 2),
            "emplois": round(emplois_reg),
            "population": reg["population"],
            "pib_par_tete": round(pib_par_tete),
        }

    return resultats
