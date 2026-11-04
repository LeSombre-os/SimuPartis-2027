"""Bootstrap d'incertitude sur les elasticites economiques du modele."""

import math
import random

from data.calibration import COEFFICIENTS as C
from engine.simulator import simuler_multiples


_ELASTICITIES = ("okun_coeff", "multiplicateur_demande", "phillips_coeff")


def _original_values():
    return {k: C[k]["valeur"] for k in _ELASTICITIES}


def _percentile(values, q):
    vals = sorted(v for v in values if isinstance(v, (int, float)))
    if not vals:
        return None
    if len(vals) == 1:
        return vals[0]
    pos = (len(vals) - 1) * q
    lo = math.floor(pos)
    hi = math.ceil(pos)
    if lo == hi:
        return vals[lo]
    return vals[lo] + (vals[hi] - vals[lo]) * (pos - lo)


def uncertainty_band(programmes, annees, n_samples=50, seed=42) -> dict:
    """Bootstrap : perturbe les elasticites okun/multiplicateur/phillips de +-15%.

    Retourne pour chaque partie pid : {"p5": {indicateurs}, "p50": {...}, "p95": {...}}.
    """
    rng = random.Random(seed)
    originals = _original_values()
    samples = {pid: [] for pid in (programmes or {}) if pid != "tendanciel"}

    try:
        for _ in range(max(1, int(n_samples))):
            for key in _ELASTICITIES:
                factor = 1.0 + rng.uniform(-0.15, 0.15)
                C[key]["valeur"] = originals[key] * factor

            resultats, _, _, _ = simuler_multiples(programmes, annees)
            for pid in samples:
                hist = (resultats or {}).get(pid)
                if hist:
                    samples[pid].append(hist[-1])
    finally:
        for key, val in originals.items():
            C[key]["valeur"] = val

    out = {}
    for pid, finals in samples.items():
        indicators = list(finals[0].keys()) if finals else []
        p5, p50, p95 = {}, {}, {}
        for ind in indicators:
            vals = [f.get(ind) for f in finals]
            p5[ind] = _percentile(vals, 0.05)
            p50[ind] = _percentile(vals, 0.50)
            p95[ind] = _percentile(vals, 0.95)
        out[pid] = {"p5": p5, "p50": p50, "p95": p95}
    return out
