# 🗳️ SimuPartis 2027

**Simulateur de politiques publiques — Élection présidentielle 2027**

Comparez les programmes économiques des candidats à travers un modèle macroéconomique réaliste. Visualisez l'impact des mesures sur la croissance, l'emploi, la dette, l'inflation, l'environnement et les inégalités.

---

## ✨ Fonctionnalités

| Onglet | Description |
|--------|-------------|
| 📊 Tableau de bord | Scores globaux, métriques clés, résumé exécutif |
| 📈 Graphiques | PIB, chômage, inflation, dette, Gini dans le temps |
| 🏆 Classement | Scoring pondéré avec poids ajustables |
| ⚔️ Duel | Comparaison directe de deux programmes |
| 🔍 Détail | Analyse détaillée parti par parti |
| 📤 Export | Export CSV + génération de prompt LLM |
| 🧮 Formules | Toutes les équations avec sources académiques |

### 🎨 Thèmes
- **Deep Ocean** — sombre, analyse nocturne
- **White Paper** — clair, optimisé impression
- **Political Canvas** — neutre, sans biais de couleur

### 📊 Analyses avancées
- Heatmap 4D, Frontière de Pareto, Coût d'opportunité
- Analyse de convergence, Stress-test, Segmentation ménages

---

## 🧠 Modèle économique

| Mécanisme | Description |
|-----------|-------------|
| Loi d'Okun | Lien PIB ↔ chômage |
| Courbe de Phillips | Inflation basée sur le chômage |
| Multiplicateur keynésien | Variable selon le cycle (0.3–1.5) |
| Effet d'éviction exponentiel | Pénalité > 3% de déficit |
| Taux de change réel | Impact sur les exportations |
| Gini dynamique | Évolution des inégalités |

---

## 🚀 Lancer l'application

```
pip install -r requirements.txt
streamlit run app.py
```

---

## 📁 Structure du projet

```
SimuPartis/
├── app.py
├── requirements.txt
├── ROADMAP.md
├── README.md
├── test_app.py
├── test_causal.py
├── engine/
│   ├── simulator.py
│   ├── households.py
│   ├── regional.py
│   ├── macro.py
│   ├── accounting.py
│   └── behaviors.py
├── data/
│   ├── calibration.py
│   ├── baseline.py
│   ├── registry.py
│   ├── regions.py
│   └── <parti>.py
└── output/
```

---

## 🧪 Tests

```
python test_app.py
python test_causal.py
```

---

## 📦 Dépendances

| Package | Version min |
|---------|-------------|
| streamlit | ≥ 1.35.0 |
| plotly | ≥ 5.18.0 |
| pandas | ≥ 2.0.0 |
| numpy | ≥ 1.24.0 |

---

## 📄 Licence

Projet open source — données issues des programmes officiels des candidats.
