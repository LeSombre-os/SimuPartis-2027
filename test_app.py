from engine.simulator import simuler_multiples
from data.registry import PARTIS, get_partis_disponibles
from data.baseline import BASELINE

progs = {k: v['programme'] for k, v in PARTIS.items()}
resultats, _, _, _ = simuler_multiples(progs, 5)

SCORE_W = {
    'economie': {'poids': 0.35, 'label': 'Économie',
        'params': {'pib': 0.30, 'chomage': 0.25, 'inflation': 0.20, 'dette_publique': 0.15, 'deficit_public': 0.10}},
    'social': {'poids': 0.25, 'label': 'Social',
        'params': {'smic_net': 0.25, 'pouvoir_achat': 0.25, 'gini': 0.20, 'taux_pauvrete': 0.20, 'logements_sociaux': 0.10}},
    'environnement': {'poids': 0.25, 'label': 'Environnement',
        'params': {'co2': 0.35, 'part_enr': 0.35, 'qualite_air': 0.30}},
    'securite': {'poids': 0.15, 'label': 'Sécurité',
        'params': {'criminalite': 0.30, 'effectifs_police': 0.20, 'solde_migratoire': 0.20, 'depenses_defense': 0.30}},
}

tend_final = resultats['tendanciel'][-1]

def compute_scores():
    scores = {}
    for pid, hist in resultats.items():
        final = hist[-1]
        sc = {}
        total = 0.0
        for cat, cfg in SCORE_W.items():
            cat_score = 0.0
            for param, pw in cfg['params'].items():
                if param not in final or param not in BASELINE:
                    continue
                sens = BASELINE[param]['sens']
                pval = final[param]
                tval = tend_final[param]
                if tval == 0:
                    continue
                diff = (pval - tval) / tval
                norm = diff * (1 if sens == '+' else -1)
                cat_score += pw * norm
            sc[cat] = cat_score
            total += cfg['poids'] * cat_score
        sc['total'] = total
        scores[pid] = sc
    return scores

scores = compute_scores()
print(f"{'Parti':30s} {'Total':>7s}  {'Éco':>5s}  {'Social':>5s}  {'Env':>5s}  {'Sécu':>5s}")
print("-"*60)
for pid, s in sorted(scores.items(), key=lambda x: x[1]['total'], reverse=True):
    name = PARTIS[pid]['nom'] if pid in PARTIS else pid
    print(f'{name:30s} {s["total"]*100:+7.1f}  {s["economie"]*100:+5.1f}  {s["social"]*100:+5.1f}  {s["environnement"]*100:+5.1f}  {s["securite"]*100:+5.1f}')
