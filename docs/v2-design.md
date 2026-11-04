# SimuPartis V2 — Design orienté fiabilité

Objectif : transformer le prototype actuel en un simulateur/plateforme cité, testable,
transparent, avec un moteur causal calibré et une interface lisible.

---

## 1. Principe fondateur

SimuPartis n'est **pas un oracle**. C'est un outil de comparaison de scénarios :

- chaque chiffre est accompagné de sa source ou de sa catégorie (mesuré / estimé /
  hypothèse),
- chaque politique est traitée comme un *scénario*, pas comme une prédiction,
- l'interface montre explicitement l'incertitude, la robustesse et les limites,
- toute sortie est auditale (données, modèle et exécution versionnés).

## 2. Architecture cible

```text
SimuPartis/
├── app.py                       # entrée UI (Streamlit)
├── engine/                      # moteur causal versionné
│   ├── simulator.py             # orchestrateur pas de temps + scénarios
│   ├── state.py                # état macro (dict typé)
│   ├── macro.py                # PIB, inflation, dette
│   ├── labor.py                # marché du travail + Okun
│   ├── firms.py                # investissement, prix
│   ├── households.py           # quintiles, MPC
│   ├── fiscal.py               # recettes/dépenses
│   ├── public_ops.py           # dépenses par mission
│   ├── environment.py          # CO2, ENR, qualité de l'air
│   └── migration.py            # solde migratoire, effets
├── data/
│   ├── baseline.py             # sources primaires (INSEE, BdF, Citepa)
│   ├── sources.py              # registre de sources URL + dates
│   ├── parties/                # un fichier par parti + version/date
│   └── votes/                  # votes ASNI/AN avec positions
├── scenarios/                  # paramètres (chocs, weights, hypothèses)
├── metrics.py                  # scoring, robustness
├── tests/                      # unitaire + snapshot
├── docs/                      # docs officielles
├── .streamlit/config.toml
└── requirements.txt
```

Principes d'architecture :

- **Cœur découplé de l'UI** : tout calcul est une fonction pure, testable via
  `pytest` sans Streamlit.
- **Idempotence et versionnage** : les sources sont versionnées (`source_id`,
  `snapshotted_on`, `verified_on`).
- **Traçabilité** : chaque sortie exporte un manifest JSON (versions modèles +
  sources + seed).

---

## 3. Données et provenance

### Répères de données

Chaque valeur est issue d'une source officielle vérifiable :

- INSEE / Banque de France (PIB, chômage, inflation, dette, déficit)
- Citepa (CO2), RTE (mix), DREES/MEN (santé, éducation)
- Assemblée nationale (votes, motions)
- Programmes officiels (URL publique par parti)
- YouGov/IFOP/soundings publics (références, synthèse uniquement)

### Stratégie de sources

- Module `data/sources.py` avec `source_id`, `url`, `accessed_on`, `verified_by`.
- Un `link` est inclus dans la sortie export pour chaque valeur chiffrée.
- Métadonnée `quality_level` (mesuré / estimé / hypothèse).
- Les hypothèses du moteur ont leur propre objet `Hypothesis` avec citation.

### Données parties

Chaque parti a une fiche versionnée comprenant:

- candidat 2027 désigné et statut public
- positions officielles résumées
- mesures chiffrées pour le moteur avec source et valeur
- votes parlementaires et position
- citations de déclarations officielles.

---

## 4. Moteur de simulation

### État macro

L'état est un dictionnaire typé et normalisé avec dimensions validées :

- `pib_reel`, `pib_nom`, `chomage`, `inflation`, `dette_pct`, `deficit_pct`,
  capital, emploi, salaires,
- `gini`, `taux_pauvrete`, `co2`, `enr`, `criminalite`, `immigration`, ...
- paramètres de cohérence (`residual_ratio`, `prix`, `fbcf`, etc.).

### Couche macro

- **Okun** : Δchômage = OKUN_COEFF × ΔPIB% (`C` calibré).
- **Phillips** : inflation lissée par inertie + pression output-gap.
- **Multiplicateur** : variable selons chômage (haute efficacité à chômage élevé).
- **Crowding out** : non linéaire au-dessus de 3% de déficit.
- **Offre** : taxes et concurrentiel transmet Tent à croissance.

### Couche micro / ménages

- Quintiles segmentés (MPC 0.95 → 0.30).
- Gini dynamique affecte la consommation.
- Impacts redistributifs (ISF, cotisations, SMIC).

### Couche fiscal et mission

- recettes par instrument (IS, TVA, IR, CVAE, etc.)
- dépenses par mission (santé, éducation, défense, police, etc.)
- charge de la dette avec prime de risque (dette > 115%).

### Environnement

- CO2 couplé à PIB + Ürün et coûts de transition.
- ENR et qualité de l'air.
- Énergie nation cadeau (option).

### Migration et sécurité

- solde migratoire selon quota.
- criminalité selon police/justice.

### Effets régionaux

- 13 régions, sensibilité industrielle, propagation nationale.

### Scénarios / incertitude

- **base** avec calibration centrale,
- **Monte Carlo** (100+ essais) sur élasticité et choc aleatoire,
- **reportage** rang robuste sous chocs 0,5× à 2,0×,
- **bande d'incertitude** min/p50/p95 dans l'UI et export JSON.

### Hypothèses

Chaque constante porte son hypothèse (`value`, `source`, `range`, `grade`).
Exemple:

```python
COEFFICIENTS["okun_coeff"] = {
  "value": -0.35,
  "source": "Okun / Ball (France)",
  "range": [-0.5, -0.2],
  "grade": "robuste"
}
```

### Validation

- Test unitaire sur invariants (PIB positive, dette < 250, inflation 0–8).
- Test snapshot sur 3 partis pour détecter drifts.
- Backtest historique 2017–2025 pour vérifier dynamique.
- "Source audit" vérifiant que toute constante a une source.

---

## 5. Calibration fiabilité

- scores normalisés selon baseline et tendanciel,
- stabilité sous chocs reportée dans l'UI,
- intervalles de confiance p5–p95,
- valeur `uncertainty_weight` qui pondère le score quand la variance est élevée.

---

## 6. Interface utilisateur

Principes UX :

- pas de gros textes, cartes bordées `st.container(border=True)`,
- icônes Material, sentence case,
- moins d'onglets : `Comprendre`, `Comparer`, `Détail`, `Sources`,
- affichage de l'incertitude dans chaque graphique,
- les sources de données sont visibles côté partis et côté moteur.

### Aperçu

- KPIs tendanciel,
- podium + score total,
- robustesse,
- résumé exécutif.

### Comparaison

- radar + barres catégorie + trajectoires,
- filtre interactif par catégorie,
- tableau pivot.

### Détail parti

- mesures par année avec sources,
- positionnement documenté,
- robustesse et sources.

### Sources & méthode

- sources programmes et macro,
- limites et hypothèses,
- export JSON/CSV pour vérification.

---

## 7. Simplicité de lancement

- script `./run.sh` (rend executable),
- desktop entry fonctionnant sous GNOME,
- `.streamlit/config.toml` pour style stable,
- test `AppTest` dans CI,
- script de démarrage et contrôle (logs, port).

---

## 8. Stratégie de mise à jour / responsive

- données décentralisées sous `data/parties/*.py`,
- un registre des sources/party à chaque changement productif,
- commandes pour vérifier URLs et mise à jour annuelle,
- docs changelog données + note de versions.

---

## 9. Plan d'implémentation

Étape 1 : data/sources, party registry centralisé.  
Étape 2 : moteur causal découpé + tests.  
Étape 3 : incertitude + santé test.  
Étape 4 : interface redesign.  
Étape 5 : export / provenance / documentation.

---

## 10. Décision recommandée

Pas de grand rewrite massif et simultané. Approche modulaire :

1. conserver le moteur fonctionnel actuel (`simulator.py`)  
2. refactor `.simulator/` module par module  
3. ajouter tests + incertitude  
4. redesigner progressivement l'UI.

Cela réduit le risque de régression tout en rendant le projet crédible.
