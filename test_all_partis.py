import sys; sys.path.insert(0, '.')
from engine.simulator import simuler_multiples
from data.registry import PARTIS

programmes = {pid: info['programme'] for pid, info in PARTIS.items()}
resultats, _, _, _ = simuler_multiples(programmes, 5)

print(f'=== Simulation {len(programmes)} partis sur 5 ans ===')
print()

order = ['tendanciel', 'lfi', 'rn', 'ecologistes', 'horizons', 'renaissance', 'lr', 'reconquete', 'pcf']
for pid in order:
    if pid not in resultats:
        continue
    h = resultats[pid]
    r = h[-1]
    nom = PARTIS[pid]['nom'] if pid in PARTIS else 'Tendanciel'
    print(f"{nom:35s} PIB={r['pib']:>7.0f}  Chômage={r['chomage']:>4.1f}%  "
          f"Infla={r['inflation']:>4.1f}%  Dette={r['dette_publique']:>4.1f}%  "
          f"Déficit={r['deficit_public']:>4.1f}%  SMIC={r['smic_net']:>4.0f}€  "
          f"CO2={r['co2']:>4.0f}Mt")
