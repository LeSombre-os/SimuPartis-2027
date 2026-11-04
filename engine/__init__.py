# -*- coding: utf-8 -*-
from .simulator import simuler, simuler_tendanciel, simuler_multiples

try:
    from metrics import compute_scores
except Exception:
    import os
    import importlib.util

    _root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    _spec = importlib.util.spec_from_file_location("metrics", os.path.join(_root, "metrics.py"))
    _mod = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    compute_scores = _mod.compute_scores

__all__ = ["simuler", "simuler_tendanciel", "simuler_multiples", "compute_scores"]
