"""Outils d'évaluation des résultats de simulation (hors UI Streamlit)."""

import statistics as stats

import pandas as pd

from data.baseline import BASELINE, PARAM_DEFINITIONS
from data.registry import PARTIS
from engine.simulator import simuler_multiples


def norm_score(vals_dict, param, sens):
    if sens not in ("+", "-"):
        return 50
    if param not in vals_dict or param not in BASELINE:
        return 50
    bv = BASELINE[param]["valeur"]
    if bv == 0:
        return 50
    ratio = vals_dict[param] / bv
    raw = ratio if sens == "+" else 1 / ratio
    return max(0, min(100, raw * 50))


def params_par_categorie(cat):
    return [p for p, i in PARAM_DEFINITIONS.items() if i["groupe"] == cat]


def compute_scores(resultats, weights=None, uncertainty=None, **kwargs):
    if uncertainty is None:
        for k in ("uncertainty_band", "uncertainty_result", "band", "band_result", "result"):
            if k in kwargs:
                uncertainty = kwargs[k]
                break
    # allow passing uncertainty as the (weights) positional arg
    if isinstance(weights, dict) and weights and all(
        isinstance(v, dict) and any(k in v for k in ("p5", "p50", "p95"))
        for v in weights.values()
    ):
        uncertainty = weights
        weights = None
    if weights is None:
        weights = {"economie": 0.35, "social": 0.25, "environnement": 0.25, "securite": 0.15}
    tend_final = resultats["tendanciel"][-1]
    total_raw = sum(max(0.01, v) for v in weights.values())
    weights_norm = {c: max(0.01, w) / total_raw for c, w in weights.items()}
    scores = {}
    for pid, hist in resultats.items():
        final = hist[-1]
        sc = {}
        total = 0.0
        for cat in weights:
            cat_score = 0.0
            for param in params_par_categorie(cat):
                if param not in final or param not in BASELINE:
                    continue
                sens = BASELINE[param]["sens"]
                pval = final[param]
                tval = tend_final.get(param, BASELINE[param]["valeur"])
                if tval == 0:
                    continue
                diff = (pval - tval) / tval
                sign = 1 if sens == "+" else (-1 if sens == "-" else 0)
                norm = diff * sign
                cat_score += norm
            n = max(1, len(params_par_categorie(cat)))
            sc[cat] = cat_score / n
            total += weights_norm[cat] * sc[cat]
        sc["total"] = total
        if uncertainty and isinstance(uncertainty, dict) and pid in uncertainty:
            sc["uncertainty"] = uncertainty.get(pid)
            sc["uncertainty_band"] = uncertainty.get(pid)
        scores[pid] = sc
    return scores


def calculer_robustesse(programmes, annees):
    pid_list = [p for p in programmes if p != "tendanciel"]
    rank_history = {pid: [] for pid in pid_list}
    for sev in [0.5, 1.0, 1.5, 2.0]:
        try:
            r_tmp, _, _, _ = simuler_multiples(programmes, annees, stress_enabled=True, stress_severity=sev)
            sc_tmp = compute_scores(r_tmp)
            order_tmp = sorted(pid_list, key=lambda p: sc_tmp.get(p, {}).get("total", 0), reverse=True)
            for pos, pid in enumerate(order_tmp):
                rank_history[pid].append(pos + 1)
        except Exception:
            pass
    robustesse = {}
    for pid in pid_list:
        ranks = rank_history.get(pid, [])
        if not ranks:
            continue
        std_r = stats.pstdev(ranks) if len(ranks) > 1 else 0.0
        nb = max(1, len(pid_list) / 3)
        robustesse[pid] = {
            "ranks": ranks,
            "etendue_rang": (max(ranks) - min(ranks)) if ranks else 0,
            "robustesse": max(0.0, min(100.0, 100.0 - (std_r / nb) * 100.0)),
        }
    return robustesse