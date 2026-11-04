"""Caps / bounds for direct policy adjustments applied to engine state."""


def _alias(cible):
    c = str(cible).strip().lower().replace("-", "_").replace(" ", "_")
    aliases = {
        "co2": "co2_mt",
        "deficit": "deficit_public",
        "deficit_pct": "deficit_public",
        "chomage_pct": "chomage",
        "unemployment": "chomage",
        "gini_coeff": "gini",
        "part_enr": "part_enr_pct",
    }
    return aliases.get(c, c)


def clamp_direct_adjustment(cible, val, typ):
    c = _alias(cible)
    typ = str(typ).strip().lower()

    if c == "gini":
        if typ == "set":
            return max(0.20, min(0.60, val))
        return max(-0.01, min(0.01, val))

    if c == "chomage":
        if typ == "set":
            return max(3.0, min(20.0, val))
        return max(-3.0, min(3.0, val))

    if c == "inflation":
        if typ == "set":
            return max(-0.01, min(0.06, val / 100))
        return max(-0.02, min(0.02, val / 100))

    if c == "co2_mt":
        if typ == "set":
            return max(100, min(700, val))
        return max(-0.05, min(0.02, val / 100))

    if c == "deficit_public":
        return max(-1.5, min(1.5, val))

    if c == "taux_pauvrete":
        if typ == "set":
            return max(5.0, min(30.0, val))
        return max(-1.5, min(1.5, val))

    if c == "part_enr_pct":
        if typ == "set":
            return max(0.0, min(100.0, val))
        return max(-50.0, min(50.0, val))

    if c == "qualite_air":
        if typ == "set":
            return max(0.0, min(200.0, val))
        return max(-50.0, min(50.0, val))

    if c == "criminalite":
        if typ == "set":
            return max(0.0, min(200.0, val))
        return max(-50.0, min(50.0, val))

    if c == "solde_migratoire":
        if typ == "set":
            return int(max(-1000000, min(1000000, val)))
        if typ == "pct":
            return max(-50.0, min(50.0, val))
        return max(-50000, min(50000, val))

    if c == "pouvoir_achat":
        if typ == "set":
            return max(0.0, min(500.0, val))
        return max(-50.0, min(50.0, val))

    return val