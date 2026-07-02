from data.policies_baseline import POLICY_BASELINE


_MAP_CAP = {
    "smic_net": "smic_brut",
    "depenses_sante": "depenses_sante_pib",
    "depenses_education": "depenses_education_pib",
    "depenses_defense": "depenses_defense_pib",
    "logements_sociaux": "logements_sociaux_an",
    "effectifs_police": "police_effectifs",
    "part_enr": "enr_subventions",
}

_MAP_UNIT = {
    "depenses_sante_pib": lambda v: v / 100,
    "depenses_education_pib": lambda v: v / 100,
    "depenses_defense_pib": lambda v: v / 100,
    "smic_brut": lambda v: v / 0.78,
    "enr_subventions": lambda v: v / 100,
}


def convertir(programme):
    if not isinstance(programme, dict) or "mesures" not in programme:
        return programme

    mesures = programme.get("mesures", [])
    max_ans = programme.get("annees", 5)
    by_an = {}

    for an in range(1, max_ans + 1):
        key = f"params_an{an}"
        if key not in by_an:
            by_an[key] = {}

    for m in mesures:
        an = m.get("annee_effet", 1)
        recurrent = m.get("recurrent", False)
        end_an = max_ans if recurrent else an

        for target_an in range(an, end_an + 1):
            key = f"params_an{target_an}"
            cible = m.get("cible")
            typ = m.get("type", "set")
            val = m.get("valeur")

            if cible in _MAP_CAP:
                p_key = _MAP_CAP[cible]
                conv = _MAP_UNIT.get(p_key)
                p_val = conv(val) if conv else val
                if typ != "set":
                    p_val = POLICY_BASELINE.get(p_key, 0) + p_val
                by_an[key][p_key] = p_val
            else:
                if "_ajustements" not in by_an[key]:
                    by_an[key]["_ajustements"] = []
                by_an[key]["_ajustements"].append(m)

    return by_an
