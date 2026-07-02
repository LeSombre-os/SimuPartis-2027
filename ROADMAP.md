# 🗺️ Vision Stratégique et Roadmap - SimuPartis 2027

Ce document constitue la spécification détaillée des évolutions pour transformer le prototype SimuPartis en une plateforme d'analyse politique de référence. L'objectif est de passer d'une "calculatrice d'indicateurs" à un "simulateur d'impacts sociopolitiques".

---

## 1. 🎨 UI/UX & Design : De la donnée à l'expérience
*L'enjeu est de rendre la complexité macro-économique accessible et intuitive via un design narratif.*

### 📈 Dashboard Narratif et Storytelling
Au lieu d'une simple grille de graphiques, l'application doit guider l'utilisateur à travers une histoire :
- **Le "Résumé Exécutif" :** Un bandeau supérieur généré dynamiquement qui synthétise le résultat global (ex: *"Programme de Croissance Durable : Priorité à l'écologie avec un risque modéré sur la dette"*).
- **Sections de Focus :** Remplacer les onglets par un défilement vertical fluide où chaque section commence par une question (ex: *"Comment ce programme affecte-t-il le pouvoir d'achat ?"*) suivie de la preuve visuelle et d'une conclusion textuelle.
- **Sémantique Visuelle :** Utiliser des codes couleurs plus riches (pas seulement rouge/vert, mais des dégradés de saturation pour l'incertitude).

### 🌓 Design System & Thématiques
- **Thèmes Contextuels :** 
    - `Deep Ocean` (Actuel) : Pour l'analyse nocturne/tech.
    - `White Paper` : Un thème blanc et épuré, optimisé pour l'impression et la lecture de rapports officiels.
    - `Political Canvas` : Un thème utilisant des couleurs neutres pour éviter tout biais perceptuel lié aux couleurs des partis.
- **Micro-interactions :** 
    - Effets de survol (hover) qui mettent en évidence les corrélations : si je survole la "Dette", les indicateurs "Investissement" et "Taux d'intérêt" s'illuminent pour montrer le lien.

### 🖼️ Visualisations Avancées
- **Le Radar "Interactif" :** Possibilité de cliquer sur un axe du radar pour ouvrir un panneau latéral détaillant toutes les mesures du programme qui influencent cet axe.
- **Heatmap Temporelle 4D :** Une matrice où l'axe X est le temps, l'axe Y les partis, et la couleur l'indicateur choisi. Cela permet de voir instantanément *quand* un programme commence à diverger du tendanciel.
- **Mode Duel (A/B Testing) :** Une interface dédiée à la comparaison binaire. Deux radars superposés avec un "curseur de différence" qui affiche l'écart net en points entre les deux candidats sur chaque dimension.

---

## 2. ⚙️ Modèle de Calcul & Économie : Vers la Haute Fidélité
*L'objectif est d'injecter des mécanismes de second ordre pour éviter les résultats trop linéaires.*

### 🔄 Boucles de Rétroaction et Dynamiques Non-Linéaires
- **L'Effet d'Éviction (Crowding-out) Dynamique :** Actuellement linéaire, le frein à la dette devrait être exponentiel. Au-delà d'un seuil critique (ex: 130% PIB), la prime de risque devrait s'emballer, créant un effet "boule de neige" sur les intérêts.
- **Multiplicateur Keynésien Variable :** Le multiplicateur de la dépense publique ne doit pas être constant. Il doit dépendre du taux de chômage (plus efficace quand le chômage est haut) et de la confiance des ménages.
- **Hystérèse du Chômage :** Intégrer le concept où un chômage prolongé réduit la capacité de production future (perte de compétences), rendant la reprise plus lente.

### 🌪️ Simulation de Risques et Chocs (Stress-Testing)
- **Moteur d'Événements Aléatoires :** Introduire un module de "cygnes noirs" :
    - `Choc Énergétique` : Hausse brutale du prix du kWh $\rightarrow$ Inflation $\uparrow$, Croissance $\downarrow$.
    - `Crise Financière` : Gel du crédit $\rightarrow$ Investissement $\downarrow$.
- **Analyse de Résilience :** Comparer non pas qui a le meilleur score, mais qui a la variance la plus faible face aux chocs. Un programme "robuste" est celui qui maintient ses indicateurs malgré les crises.

### 👥 Micro-Simulations Sociales
- **Segmentation des Ménages :** Remplacer le Gini global par une simulation sur 5 quintiles de revenus. On pourra alors dire : *"Ce programme aide le 1er quintile mais pénalise la classe moyenne (3ème quintile)"*.
- **Modélisation de la Consommation :** Appliquer des propensions marginales à consommer (MPC) distinctes :
    - Bas revenus : MPC $\approx$ 0.9 (consomment tout).
    - Hauts revenus : MPC $\approx$ 0.3 (épargnent massivement).
    Cela rendra l'impact des baisses d'impôts beaucoup plus réaliste.

---

## 3. 📊 Analyse & Comparaisons : L'Intelligence Décisionnelle
*Transformer la donnée brute en conseils stratégiques.*

### ⚖️ Analyse des Trade-offs (Le "Prix de la Politique")
- **Calcul du Coût d'Opportunité :** Identifier les mesures contradictoires. 
    - Exemple : *"Le candidat X veut baisser les impôts ET augmenter les services publics. Le coût de cette ambition est une hausse de la dette de 4% du PIB sur 5 ans."*
- **Frontière d'Efficience (Pareto) :** Tracer un graphique "Croissance vs Équité". Les programmes sur la courbe de Pareto sont ceux qui optimisent le mieux le compromis.

### 🛠️ Personnalisation et Subjectivité
- **L'Électeur-Simulateur :** L'utilisateur définit ses propres poids (ex: Environnement 50%, Économie 10%, etc.). L'app recalcule instantanément le classement selon *ses* valeurs.
- **Analyse de Convergence :** Identifier les "points d'accord" entre des partis opposés (ex: *"LFI et RN s'accordent tous deux sur la protection du pouvoir d'achat via X, malgré des méthodes opposées"*).

---

## 4. 🚀 Fonctionnalités Innovantes : L'Effet "Wow"
### 🧪 Laboratoire "What-If" (Bac à sable)
- **Éditeur de Mesures en Temps Réel :** Un panneau permettant de modifier la valeur d'une mesure (ex: passer l'IS de 25% à 20%) et de voir les courbes de tous les partis se déplacer instantanément.
- **Création de "Candidat Fantôme" :** L'utilisateur peut créer son propre programme en piochant des mesures chez différents candidats pour voir s'il peut battre le classement.

### 🤖 Intelligence Artificielle Générative (LLM Integration)
- **Le "Scribe Politique" :** Intégration d'un LLM (GPT-4/Claude) qui analyse les tableaux de données pour rédiger :
    - Un communiqué de presse synthétique pour chaque candidat.
    - Une critique contradictoire (le "Avocat du Diable") pointant les failles logiques du programme.
- **Interface Conversationnelle :** Un chat où l'on peut demander : *"Explique-moi pourquoi le programme de Renaissance est plus inflationniste que celui de LR ?"* et l'IA répond en citant les données du simulateur.

---

## 5. 🛠️ Architecture & Évolutivité Technique
### 🚀 Modernisation du Stack
- **Passage en Mode API (Headless) :** Isoler `engine/simulator.py` dans un serveur FastAPI. Cela permet de :
    - Créer une application mobile.
    - Permettre à d'autres chercheurs d'interroger le modèle via API.
- **Frontend Moderne :** Migrer de Streamlit vers **Next.js + Tailwind CSS + Framer Motion** pour obtenir une fluidité et un design impossibles avec Streamlit.

### 🔌 Système de Plugins & Données
- **Registre de Mesures Extensible :** Créer un format JSON standard pour les mesures, permettant d'ajouter des nouveaux paramètres sans toucher au code Python.
- **Persistance & Versioning :** Utiliser une base de données (SQLite/PostgreSQL) pour stocker les "Snapshots" de simulations et comparer l'évolution des programmes entre deux dates de campagne.
- **Open Data :** Exporter les résultats sous format standardisé pour permettre à la communauté de vérifier et d'améliorer le modèle.
