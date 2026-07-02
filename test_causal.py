import sys; sys.path.insert(0, '.')
from engine.simulator import simuler_multiples, simuler
from data.policies_lfi import LFI_POLICY
from data.policies_rn import RN_POLICY
from data.regions import REGIONS

print("=== Test simulation causale v2 ===")
programmes = {'lfi': LFI_POLICY, 'rn': RN_POLICY}
resultats, regions, details = simuler_multiples(programmes, 5)

for pid in resultats:
    if pid == 'tendanciel':
        print(f"\n--- Tendanciel ---")
    else:
        print(f"\n--- {pid} ---")
    for an, snap in enumerate(resultats[pid]):
        if an in [0, 1, 3, 5]:
            print(f"  An {an}: PIB={snap['pib']:.0f}, Chomage={snap['chomage']:.2f}%, "
                  f"Inflation={snap['inflation']:.2f}%, Dette={snap['dette_publique']:.1f}%, "
                  f"Deficit={snap['deficit_public']:.2f}%")

print("\n=== Regional ===")
for pid in regions:
    if pid == 'tendanciel':
        continue
    print(f"\n--- {pid} Region An 5 ---")
    for code, r in regions[pid][5].items():
        if code in ['11', '84', '93']:
            print(f"  {r['nom']:30s}: PIB={r['pib_mds']:.0f}Mds, Chomage={r['chomage']:.1f}%, Croissance={r['croissance_pct']:+.2f}%")

print("\nOK")
