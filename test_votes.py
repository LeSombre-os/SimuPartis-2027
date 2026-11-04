import sys; sys.path.insert(0, '.')
from data.votes_assemblee import VOTES, get_votes, position_parti
from data.registry import get_partis_disponibles

assert get_votes() is VOTES
assert len(VOTES) >= 1
for v in VOTES:
    assert v["positions"]
    pids = set(get_partis_disponibles())
    assert set(v["positions"]).issubset(pids), v["id"]
    for pid in pids:
        assert isinstance(position_parti(v, pid), str)

print(f"OK: {len(VOTES)} votes, {len(get_partis_disponibles())} partis")
