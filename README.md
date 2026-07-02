# 🗳️ SimuPartis 2027

**Simulateur de politiques publiques — Élection présidentielle 2027**

Comparez les programmes économiques des candidats à travers un modèle macroéconomique réaliste. Visualisez l'impact des mesures sur la croissance, l'emploi, la dette, l'inflation, l'environnement et les inégalités.

---

## ✨ Fonctionnalités

| Onglet | Description |
|--------|-------------|
| **📊 Tableau de bord** | Scores globaux, métriques clés, résumé exécutif automatique |
| **📈 Graphiques** | PIB, chômage, inflation, dette, Gini dans le temps |
| **🏆 Classement** | Scoring pondéré avec poids ajustables (économie/social/environnement/sécurité) |
| **⚔️ Duel** | Comparaison directe de deux programmes (radar, tableau, trajectoires) |
| **🔍 Détail** | Analyse détaillée parti par parti |
| **📤 Export** | Export des résultats en CSV + génération de prompt LLM |
| **🧮 Formules** | Toutes les équations du modèle avec sources académiques |

### 🎨 Thèmes
- **Deep Ocean** — sombre, pour l'analyse nocturne
- **White Paper** — clair, optimisé impression/lecture
- **Political Canvas** — neutre, sans biais de couleur politique

### 📊 Analyses avancées
- **Heatmap 4D** — matrice parti × paramètre avec code couleur (RdYlGn)
- **Frontière de Pareto** — compromis croissance vs équité
- **Coût d'opportunité** — ratio efficacité (croissance / coût budgétaire)
- **Analyse de convergence** — points communs entre partis opposés
- **Stress-test** — chocs aléatoires (énergie, financier, offre)
- **Segmentation ménages** — impact par quintile de revenu

---

## 🧠 Modèle économique

Basé sur des coefficients empiriques (calibrés sur données INSEE, Banque de France, OFCE) :

| Mécanisme | Description |
|-----------|-------------|
| Loi d'Okun | Lien PIB ↔ chômage |
| Courbe de Phillips | Inflation basée sur le chômage et l'inertie |
| Multiplicateur keynésien | Variable (0.3–1.5) selon le cycle |
| Effet d'éviction exponentiel | Pénalité non-linéaire > 3% de déficit |
| Taux de change réel | Impact sur les exportations |
| Gini dynamique | Évolution des inégalités par quintile |

---

## 🚀 Lancer l'application

```bash
pip install streamlit plotly pandas numpy
streamlit run app.py
Ou avec le fichier requirements :
pip install -r requirements.txt
streamlit run app.py
📁 Structure du projet
SimuPartis/
├── app.py                 # Interface Streamlit (tableau de bord)
├── engine/                # Moteur de simulation
│   ├── simulator.py       # Simulation principale
│   ├── households.py      # Segmentation quintile
│   ├── regional.py        # Modèle régional
│   ├── macro.py           # Lois macroéconomiques
│   ├── accounting.py      # Comptabilité publique
│   └── behaviors.py       # Comportements agents
├── data/                  # Données et calibration
│   ├── calibration.py     # Coefficients (NAIRU, Okun, etc.)
│   ├── baseline.py        # Paramètres et définitions
│   ├── registry.py        # Registre des partis
│   ├── regions.py         # Données régionales
│   └── <parti>.py         # Programmes des candidats
├── output/                # Export (CSV)
├── test_app.py            # Tests de scoring
├── test_causal.py         # Tests de cohérence économique
├── requirements.txt       # Dépendances
└── ROADMAP.md             # Vision et roadmap
🧪 Tests
python test_app.py      # Test du scoring et classement
python test_causal.py   # Test de cohérence macroéconomique
📦 Dépendances
Package	Version min
streamlit	≥ 1.35.0
plotly	≥ 5.18.0
pandas	≥ 2.0.0
numpy	≥ 1.24.0
