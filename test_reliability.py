import sys; sys.path.insert(0, '.')
from data.registry import get_partis_disponibles
from data.partis_position import PARTIS_POSITIONS
from data.votes_assemblee import VOTES
from metrics import params_par_categorie, compute_scores
from engine.simulator import simuler, simuler_tendanciel

pids = get_partis_disponibles()
assert set(PARTIS_POSITIONS).issuperset(set(pids))
for v in VOTES:
    assert set(v['positions']).issubset(set(pids))

tend = simuler_tendanciel(2)[0]
fallback = simuler(None, 2)[0]
scores = compute_scores({'tendanciel': tend, 'lfi': fallback})
assert isinstance(scores['lfi']['total'], float)
for cat in ('economie','social','environnement','securite'):
    assert params_par_categorie(cat)
print('V2 reliability tests: OK')