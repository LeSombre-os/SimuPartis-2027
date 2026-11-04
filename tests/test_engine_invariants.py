import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data.registry import PARTIS
from engine.simulator import simuler, simuler_multiples


def test_simulation_five_years_three_random_parties():
    random.seed(42)
    selected = random.sample(list(PARTIS.keys()), 3)
    progs = {pid: PARTIS[pid]["programme"] for pid in selected}
    resultats, regions, details, alertes = simuler_multiples(progs, 5)
    assert len(resultats) >= 3
    for pid, hist in resultats.items():
        if pid == "tendanciel":
            continue
        assert len(hist) == 6, pid
        for snap in hist:
            assert snap["pib"] > 0
        final = hist[-1]
        assert final["dette_publique"] < 250
        assert -5 <= final["inflation"] <= 10

    for pid in selected:
        hist = simuler(PARTIS[pid]["programme"], 5)[0]
        assert len(hist) == 6
        assert hist[-1]["pib"] > 0
