# Pure extraction (no behavior change) from engine/simulator.py::_ajustements_to_params.
# Source of truth: engine/simulator.py.

"""Fiscal/ajustement helpers extracted from the simulator."""


def ajustements_to_params(ajustements, params):
    if not ajustements:
        return
    croissance_rec = 0.0
    croissance_once = 0.0
    for m in ajustements:
        if m.get("cible") != "pib" or m.get("type") != "pct_add":
            continue
        if m.get("recurrent"):
            croissance_rec += m["valeur"] / 100
        else:
            croissance_once += m["valeur"] / 100
    if croissance_rec:
        prev = params.get("_croissance_recurrente", 0.0)
        params["_croissance_recurrente"] = max(-0.05, min(0.05, prev + croissance_rec))
    if croissance_once:
        params["_croissance_once"] = max(-0.02, min(0.02, params.get("_croissance_once", 0.0) + croissance_once))


_ajustements_to_params = ajustements_to_params
