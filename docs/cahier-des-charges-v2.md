# Cahier des charges — SimuPartis V2 (complet)

Version : 2026-11-04 • Document de référence complet • Public technique + produit

---

## 1. Objet

Ce document définit **l'intégralité** d'une application de comparaison des programmes
politiques pour l'élection présidentielle française de 2027. Il inclut :

- le périmètre fonctionnel (UI + moteur),
- l'architecture technique,
- les données et leur provenance,
- le moteur de simulation,
- la gestion des scénarios et incertitude,
- les tests, la validation et la robustesse,
- les exportations et limites.

Ce document n'a pas vocation à être exécuté tel quel. Il est l'outil de suivi
pour construire SimuPartis V2.

---

## 2. Objectifs produit

SimuPartis V2 est une **plateforme de comparaison de scénarios** (non une prédiction)
destinée aux publics curieux, journalistes, chercheurs et collectivités.

- Comparer les impacts des programmes sur l'économie, le social, l'environnement,
  la sécurité et l'immigration sur plusieurs années.
- Donner un classement lisible et expliqué.
- Mesurer la robustesse des positions face aux chocs.
- Documenter **toutes les sources** et toutes les hypothèses.

---

## 3. Portée fonctionnelle (ce qui existe déjà)

SimuPartis V1 offre déjà :

- Baseline France (`data/baseline.py`) sourcée (INSEE, BdF, Citepa, RTE).
- 8 partis (`LFI`, `RN`, `Les Écologistes`, `Horizons`, `Renaissance`, `LR`,
  `Reconquête`, `PCF`) avec des mesures chiffrées.
- Moteur de boucle annuelle (`engine/simulator.py`) avec Okun, Phillips,
  crowding out, redistribution, CO2/ENR, migration, régions.
- Dashboard Streamlit (`app.py`) avec graphes, radar, duel, export.
- Stress-test aléatoire et classement.
- Tests manuels (`test_all_partis.py`, `test_causal.py`, `test_votes.py`).
- Registre de sources (`data/sources.py`, `data/partis_position.py`,
  `data/votes_assemblee.py`).

V2 refactorise l'existant au lieu de l'abandonner.

---

## 4. Architecture globale

### 4.1 Structure cible

```text
SimuPartis/
├── app.py
├── engine/
│   ├── simulator.py
│   ├── state.py
│   ├── macro.py
│   ├── labor.py
│   ├── firms.py
│   ├── households.py
│   ├── fiscal.py
│   ├── public_ops.py
│   ├── environment.py
│   └── migration.py
├── data/
│   ├── baseline.py
│   ├── registry.py
│   ├── sources.py
│   ├── parties/ (optionnel, pour extraire par parti)
│   ├── votes/ (optionnel)
│   └── votes_assemblee.py
├── metrics.py
├── scenarios/
├── tests/
├── docs/
├── .streamlit/config.toml
└── requirements.txt
```

### 4.2 Responsabilités

- **engine/** : toutes les transformations macroéconomiques.
- **data/** : valeurs sources et programmes.
- **UI/** : affichage et interactions uniquement.
- **metrics/** : score, robustesse, incertitude.
- **tests/** : tests unitaires et snapshots.

### 4.3 Règle d'indépendance

Aucun calcul macro doit nécessiter Streamlit. L'UI ne doit que **appeler**
les fonctions du moteur et afficher leurs résultats.

---

## 5. Données et provenance

### 5.1 Baseline France

Sources officielles :

- INSEE (PIB, chômage, inflation, solde migratoire),
- Banque de France (dette, déficit, taux long),
- Citepa (CO2),
- RTE (mix électrique, ENR),
- DREES/MEN (santé, éducation),
- Ministère de l'Intérieur (criminalité, effectifs de police).

La baseline doit inclure, pour chaque variable :

- valeur,
- unité,
- sens (paramètre à maximiser ou minimiser),
- année,
- source (texte),
- `quality_level ∈ {mesuré, estimé, synthèse}`.

### 5.2 Programmes de partis

Pour chaque parti et chaque mesure :

- nom et description,
- cible (l'une des 19 variables macro),
- type (`set`, `add`, `pct`, `pct_add`, `mul`),
- valeur et unité,
- année d'effet et durée,
- source (URL ou programme officiel),
- `quality` (chiffré, décrété, estimation).

Mention des programmes existants dans `data/*.py` doit être préservée et enrichie
par `data/sources.py`.

### 5.3 Registre de partis (`data/registry.py`)

- nom officiel,
- candidate désigné,
- couleur de représentation,
- version/date du programme source,
- fiabilité et nombre de sources.

### 5.4 Votes Assemblée nationale

Pour chaque événement parlementaire cité :

- identifiant,
- date,
- objet,
- résultat,
- position pour chaque parti (ou `divisé`/`absent`),
- URL/texte de référence,
- niveau de fiabilité (`Documenté`/`Synthèse pédagogique`).

Les positions doivent être explicites sans exagération.

---

## 6. Moteur macroéconomique

### 6.1 Boucle annuelle

Pour chaque année de simulation :

1. Impacts directs (policy parameters).
2. Feedback macro (marché du travail, prix, investissement).
3. Comptabilité publique (recettes/dépenses/dette).
4. Dérivation sociale (pauvreté, GINI).
5. Environnement (CO2, ENR, air).
6. Migration/sécurité (selon quota).
7. Répartition régionale.
8. Incertitude (scénarios).

### 6.2 Relations clés

- Okun : Δchômage pour ΔPIB.
- Phillips : inflation lissée par inertie + output gap.
- Multiplicateur : proportionnel à chômage (plus élevé si chômage haut).
- Crowding out : non linéaire au-dessus de 3% de déficit.
- Effet désinvestissement (capital).
- Effet redistributeur différencié par quintile.
- Coût de transition verte au-delà de 30% ENR.

### 6.3 Variables essentielles

19 indicateurs principaux :

**Économie** : PIB, chômage, inflation, dette, déficit, SMIC, pouvoir d'achat.  
**Social** : Gini, pauvreté, logements sociaux, dépenses santé, dépenses éducation.  
**Environnement** : CO2, ENR, qualité de l'air.  
**Sécurité/Immigration** : criminalité, effectifs de police, solde migratoire, défense.

### 6.4 Barycentre économique

Le "residual ratio" calcule l'écart entre demande agrégée et PIB pour
injecter le multiplicateur keynésien.

### 6.5 Hypothèses

Toute constante du moteur a :

- valeur,
- source,
- plage d'incertitude,
- grade (robuste / sensible).

Exemple : `okun_coeff = -0.35 (source: Okun/Ball; plage [-0.5, -0.2])`.

---

## 7. Incertitude et scénarios

### 7.1 Scenarios officiels

- **base** : calibration centrale.
- **optimiste** : stress 0,5×.
- **pessimiste** : stress 1,5× ou 2,0×.
- **Monte Carlo** : bruit sur élasticités + chocs.

### 7.2 Incertitude

- p5 / p50 / p95 calculés sur Monte Carlo.
- `robustness_score` = stabilité du rang sous 4 shocks.
- affichage de l'intervalle dans l'UI et export JSON.

### 7.3 Robustness

Un parti bien classé mais instable sous chocs obtient un score de robustesse
faible. Le classement total doit pondérer le score par robustesse optionnelle.

---

## 8. Scoring et classement

### 8.1 Formule

Pour chaque variable :

- diff = (val_parti - tend_final) / max(tend_final, 1e-9).
- norm = diff × sign обратный (si bonne direction augmente lorsque passant).
- score_cat = moyenne pondérée des paramètres.
- score_total = moyenne pondérée des catégories ( configurable par l'utilisateur ).

### 8.2 Pondérations

- défaut : Économie 0.35, Social 0.25, Environnement 0.25, Sécurité 0.15.
- l'utilisateur peut ajuster les poids (0 à 1).
- normalisation à somme 1.

### 8.3 Fiabilité

- `source_count` affiché.
- `fiabilite` d'un parti basée sur nombre de sources + votes AN documentés.
- `score_total` doit indiquer `uncertainty` p5/p95 si dispo.

---

## 9. Interface utilisateur

### 9.1 Navigation

- 4 onglets principaux : `Comprendre`, `Comparer`, `Détail`, `Méthode & sources`.
- pas de CSS lourd, icônes Material, `st.container(border=True)`.
- barre latérale = filtres globaux et pondérations.

### 9.2 Comprendre

- KPI tendanciel,
- message explicatif (scénario, pas prédiction).

### 9.3 Comparer

- podium top 3,
- tableau catégorie + total,
- radar,
- robustesse table.

### 9.4 Détail

- mesures par année et sources,
- positionnement documenté,
- citations de votes AN.

### 9.5 Méthode & sources

- sources et paramètres calibrés,
- limites et hypothèses,
- reproduction d'export JSON/CSV.

---

## 10. Exports

- CSV (table par année, colonnes variables),
- JSON (par parti, indicateurs round),
- Prompt LLM concatenable.

Chaque export inclut `meta` :

- version modèle,
- date snapshot,
- sources utilisées,
- seed scénario.

---

## 11. Tests & validation

### 11.1 Tests minima

- `test_all_partis.py` : simulation complète sans crash et invariants.
- `test_causal.py` : test cas réel (LFI vs RN, régions).
- `test_votes.py` : structure des votes AN.
- `AppTest` pour vérifier que l'UI ne renvoie pas d'exception au lancement et
  après sélection d'un parti.

### 11.2 Tests recommandés

- tests unitaires pour chaque module moteur (Okun, Phillips, CO2).
- snapshot tests sur 3 partis (diff si changement).
- tests de la couche données (sources URL valides, structure).

### 11.3 Validation historique

- comparer les résultats simulés aux trajectoires historiques sur des périodes
  antérieures (backtest) si données disponibles.
- détecter les dérives et lister les hypothèses non vérifiées.

---

## 12. Limites assumées

- Les résultats sont des **comparaisons d'hypothèses**, pas une prédiction.
- Les données disponibles sont partielles (programmes en cours de rédaction).
- Les estimations chiffrées ont des marges.
- Les votes sont des repères publics, pas des garanties de comportement futur.
- Le moteur repose sur des élasticités moyennes, non sur des effets spécifiques.
- La transition verte, l'immigration et la criminalité sont fortement hypothétiques.

---

## 13. Gouvernance et maintenance

- chaque changement de données est consigné dans un `CHANGELOG.md`.
- `data/sources.py` contient un champ `verified_on`.
- un script quotidien de test (CI) relance les tests et compile l'app.
- les URL sont vérifiées via script (`curl` ou autres).
- la version est étiquetée avec une release note.

---

## 14. Plan de livraison

Étape 1 : data/sources + audit (~1 session).  
Étape 2 : stable motor (`engine/simulator.py` déjà fait, découpage par modules).  
Étape 3 : incertitude + santé test (`AppTest`).  
Étape 4 : refonte visuelle UX (cartes, icônes, source panels).  
Étape 5 : documentation + exports + validation.

---

## 15. Critères d'acceptation V2

- [ ] Aucune erreur lors du lancement Streamlit.
- [ ] Toutes les données sources sont documentées et vérifiables.
- [ ] Moteur rerun sans crash sur 8 partis × 5 ans et robustesse auto.
- [ ] Score avec p5/p95 affichés.
- [ ] Les résultats sont exportés via CSV/JSON avec métadonnées.
- [ ] Tests minima au vert.
- [ ] Lancement desktop dispo via `.desktop`.

---

_Document généré dans le contexte V2. À mettre à jour à chaque avancée notable._