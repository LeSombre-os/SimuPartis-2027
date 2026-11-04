# SimuPartis

Simulation comparative des programmes politiques français 2027 — moteur macro/micro, incertitude et garde-fous de réalisme.

## Qu'est-ce que c'est ?

SimuPartis compare l'impact des programmes des principaux partis français sur l'économie, le social, l'environnement et la sécurité sur 5 ans. Ce n'est **pas une prédiction** : c'est un comparateur de scénarios. Chaque mesure de programme est traduite en paramètres économiques et simulée année par année avec des garde-fous (chômage, inflation, dette, PIB bornés) et un calcul d'intervalle d'incertitude.

## Résultats types (exemple de simulation, 5 ans)

Ces chiffres sont un exemple de sortie du modèle, à interpréter avec les alertes de réalisme affichées dans l'interface :

| Parti | PIB final | Chômage | Inflation | Dette | Déficit |
|---|---|---|---|---|---|
| Tendanciel | 3 185 Mds€ | 6.1 % | 2.0 % | 123.4 % | 5.3 % |
| La France Insoumise | 3 407 Mds€ | 3.3 % | 2.5 % | 126.1 % | 7.5 % |
| Rassemblement National | 3 219 Mds€ | 5.2 % | 1.7 % | 127.2 % | 6.5 % |
| Les Écologistes | 3 475 Mds€ | 3.0 % | 3.4 % | 143.1 % | 12.6 % |
| Horizons | 3 298 Mds€ | 4.4 % | 2.2 % | 119.3 % | 5.6 % |
| Renaissance | 3 298 Mds€ | 4.3 % | 2.0 % | 119.5 % | 5.2 % |
| Les Républicains | 2 887 Mds€ | 8.0 % | 0.9 % | 111.2 % | 0.2 % |
| Reconquête | 3 000 Mds€ | 8.2 % | 1.5 % | 123.5 % | 4.2 % |
| Parti Communiste Français | 3 210 Mds€ | 3.0 % | 3.7 % | 178.8 % | 15.0 % |

> ⚠️ Ces résultats dépendent des mesures inscrites dans `data/*.py` et des hypothèses du moteur. L'interface affiche des **alertes de réalisme** quand une sortie sort de la zone crédible (chômage < 4 %, dette > 130 %, etc.). Toujours vérifier avant interprétation.

## Lancer

```
source ~/.venvs/SimuPartis/bin/activate
streamlit run app.py
```

Ou avec le lanceur :

```
./lancer.sh
```

L'app est disponible sur `http://localhost:8501`.

## Fichiers principaux

| Fichier | Rôle |
|---|---|
| `app.py` | Interface Streamlit (3 onglets : Comparer, Détail, Sources & méthodes) |
| `engine/simulator.py` | Moteur de simulation (boucle annuelle, Okun, Phillips, dette, CO₂…) |
| `engine/realism.py` | Garde-fous de réalisme et détection de dérives |
| `engine/uncertainty.py` | Intervalle d'incertitude (Monte Carlo p5/p50/p95) |
| `metrics.py` | Scores par catégorie et robustesse aux chocs |
| `data/baseline.py` | Valeurs de référence France 2026 (INSEE, BdF, Citepa, RTE) |
| `data/registry.py` | Registre des 9 partis simulés |
| `data/partis_position.py` | Positions documentées par parti |
| `data/sources.py` | URLs des programmes et sources macro |
| `tests/` | Tests unitaires (caps, invariants) |
| `scripts/run_checks.sh` | Vérification complète (py_compile + tests + AppTest) |

## Sources

- Programmes partis : URLs dans `data/sources.py`
- Votes Assemblée nationale : `data/votes_assemblee.py`
- Audit des URLs : `python3 audit_sources.py`

## Fiabilité

- Métriques dans `metrics.py`, robustesse dans `engine/uncertainty.py`.
- Garde-fous : `engine/realism.py`.
- Tests : `test_reliability.py`, `tests/test_engine_caps.py`, `tests/test_engine_invariants.py`.

## Tests

```
./scripts/run_checks.sh
```

## Limites

- Simulation comparative, non prédiction.
- Mesures appliquées comme paramètres chiffrés ; certaines sont des estimations, pas des faits.
- Axes idéologiques dérivés de positions publiques, pas de sondages en temps réel.
- Le moteur ne modélise pas les réactions des marchés financiers ni les contraintes de la zone euro en détail.

## Publier sur GitHub

Ce qu'il faut publier (fichiers à ajouter au dépôt) :

```
app.py
engine/          (simulator.py, realism.py, uncertainty.py, macro.py, fiscal.py, environment.py, migration.py, measure_caps.py, state.py, accounting.py, behaviors.py, households.py, regional.py, mesures_converter.py, policy_mapper.py, __init__.py)
data/            (baseline.py, registry.py, sources.py, partis_position.py, votes_assemblee.py, lfi.py, rn.py, ecologistes.py, horizons.py, renaissance.py, lr.py, reconquete.py, pcf.py, nouvelle_energie.py, policies_baseline.py, policies_lfi.py, policies_rn.py, calibration.py, regions.py, __init__.py)
metrics.py
output/export.py
scripts/run_checks.sh
tests/           (test_engine_caps.py, test_engine_invariants.py)
test_all_partis.py
test_app.py
test_causal.py
test_reliability.py
test_votes.py
audit_sources.py
lancer.sh
SimuPartis.desktop
requirements.txt
.streamlit/config.toml
README.md
docs/cahier-des-charges-v2.md
docs/v2-design.md
docs/verification-sources-2026.md
PROJETS.md (à la racine du workspace, pas de SimuPartis)
```

À **ne pas publier** : `__pycache__/`, `.pytest_cache/`, `output/simulation.csv`, `streamlit.log`, `.streamlit/` (optionnel, selon si vous voulez partager la config thème).

Avant publication, vérifiez que `audit_sources.py` renvoie des codes HTTP 200 pour toutes les URLs des programmes.
