# -*- coding: utf-8 -*-
"""Positionnements politiques courants (2026) des partis simulés.

Synthèse pédagogique, à vérifier pour tout usage institutionnel.
 valeurs : -1 (gauche/souverainiste/anti-libéral selon axe) à +1.
"""
PARTIS_POSITIONS = {
    "lfi": {
        "nom": "La France Insoumise",
        "candidat": "Jean-Luc Mélenchon",
        "valeurs": {
            "fiscal": -0.95,
            "social": -0.90,
            "environnement": 0.75,
            "securite": -0.35,
            "europe": -0.80,
        },
        "positions": [
            "Retraites : abrogation de la réforme 2023, retour à 60 ans et 40 annuités.",
            "Fiscalité : impôt sur le revenu plus progressif, ISF et ISF climatique rétablis, suppression de la flat tax.",
            "Immigration : régularisation des sans-papiers, droit d'asile renforcé, accueil des réfugiés.",
            "Services publics : embauches massives (santé, éducation, justice) et relocalisation industrielle.",
            "Europe : renégociation des traités, refus des règles budgétaires actuelles, Plan B européen.",
            "Écologie : rénovation thermique, ENR, lutte contre les pollutions et la malbouffe.",
            "Budget : hausses ciblées de dépenses, lutte contre la fraude et l'évasion fiscale.",
        ],
        "votes_assemblee": [
            {"date": "2023-03-16", "titre": "Réforme des retraites (projet de loi)", "position": "Contre"},
            {"date": "2023-12-19", "titre": "Projet de loi immigration", "position": "Contre"},
            {"date": "2024-12-04", "titre": "Motion de censure du gouvernement Barnier", "position": "Pour censure"},
            {"date": "2025-12-23", "titre": "Budget pour 2026", "position": "Contre"},
        ],
        "sources": [
            "Programme LFI « L'Avenir en commun 2027 »",
            "https://programme.lafranceinsoumise.fr/ (consulté 2026-11-04)",
            "Votes et débats publics de l'Assemblée nationale (2023-2026)",
        ],
    },
    "rn": {
        "nom": "Rassemblement National",
        "candidat": "Jordan Bardella / Marine Le Pen",
        "valeurs": {
            "fiscal": -0.20,
            "social": -0.35,
            "environnement": 0.10,
            "securite": 0.90,
            "europe": -0.85,
        },
        "positions": [
            "Retraites : opposition à la réforme 2023; promesse d'abrogation partielle et d'un référendum (programme en cours de précision).",
            "Immigration : durcissement, quotas, priorité nationale dans l'accès aux aides et à l'emploi.",
            "Sécurité : fermeté pénale, peines plancher, défense des frontières et souveraineté nationale.",
            "Économie : baisse de la TVA sur l'énergie et les produits essentiels, soutien aux PME.",
            "Europe : souverainisme, refus des transferts de souveraineté, coopération choisie.",
            "Budget : opposition aux budgets perçus comme pénalisant le pouvoir d'achat (divisé selon les textes).",
        ],
        "votes_assemblee": [
            {"date": "2023-03-16", "titre": "Réforme des retraites (projet de loi)", "position": "Contre"},
            {"date": "2023-12-19", "titre": "Projet de loi immigration", "position": "Pour"},
            {"date": "2024-12-04", "titre": "Motion de censure du gouvernement Barnier", "position": "Pour censure"},
            {"date": "2025-12-23", "titre": "Budget pour 2026", "position": "Contre"},
        ],
        "sources": [
            "Programme et communications officielles du RN",
            "https://rassemblementnational.fr/ (consulté 2026-11-04)",
            "Votes et débats publics de l'Assemblée nationale (2023-2026)",
        ],
    },
    "ecologistes": {
        "nom": "Les Écologistes",
        "candidat": "Marine Tondelier",
        "valeurs": {
            "fiscal": -0.60,
            "social": -0.75,
            "environnement": 1.00,
            "securite": -0.45,
            "europe": 0.75,
        },
        "positions": [
            "Retraites : abrogation de la réforme 2023, retour à 60 ans et 42 annuités.",
            "Immigration : régularisation des travailleurs sans-papiers, simplification du droit d'asile.",
            "Écologie : rénovation thermique massive, développement accéléré des ENR, sortie des pesticides.",
            "Logement : plan massif de logements sociaux et très sociaux.",
            "Sécurité : restauration de la police de proximité et prévention.",
            "Fiscalité : fiscalité écologique et taxation des hauts patrimoines pour financer la transition.",
            "Europe : Europe fédérale plus sociale et écologique.",
        ],
        "votes_assemblee": [
            {"date": "2023-03-16", "titre": "Réforme des retraites (projet de loi)", "position": "Contre"},
            {"date": "2023-12-19", "titre": "Projet de loi immigration", "position": "Contre"},
            {"date": "2024-12-04", "titre": "Motion de censure du gouvernement Barnier", "position": "Pour censure"},
            {"date": "2025-12-23", "titre": "Budget pour 2026", "position": "Contre"},
        ],
        "sources": [
            "Programme Les Écologistes, « 500 propositions »",
            "http://les-ecologistes.fr/ (consulté 2026-11-04)",
            "https://fr.wikipedia.org/wiki/Les_%C3%89cologistes (consulté 2026-11-04)",
            "Votes et débats publics de l'Assemblée nationale (2023-2026)",
        ],
    },
    "horizons": {
        "nom": "Horizons",
        "candidat": "Édouard Philippe",
        "valeurs": {
            "fiscal": 0.60,
            "social": 0.25,
            "environnement": 0.35,
            "securite": 0.55,
            "europe": 0.85,
        },
        "positions": [
            "Retraites : maintien et application de la réforme, revalorisation progressive de l'âge légal.",
            "Budget : rigueur budgétaire et réduction de la dette, réforme de l'État.",
            "Europe : soutien affirmé à l'UE et à la défense européenne.",
            "Sécurité : ordre public et fermeté institutionnelle.",
            "Transition : investissements verts et technologiques sans rupture économique.",
            "Immigration : gestion maîtrisée et accords bilatéraux.",
        ],
        "votes_assemblee": [
            {"date": "2023-03-16", "titre": "Réforme des retraites (projet de loi)", "position": "Pour"},
            {"date": "2023-12-19", "titre": "Projet de loi immigration", "position": "Pour"},
            {"date": "2024-12-04", "titre": "Motion de censure du gouvernement Barnier", "position": "Contre censure"},
            {"date": "2025-12-23", "titre": "Budget pour 2026", "position": "Pour"},
        ],
        "sources": [
            "Communications et programme d'Horizons",
            "https://horizonsleparti.fr/ (consulté 2026-11-04)",
            "https://fr.wikipedia.org/wiki/Horizons_(parti_politique) (consulté 2026-11-04)",
            "Votes et débats publics de l'Assemblée nationale (2023-2026)",
        ],
    },
    "renaissance": {
        "nom": "Renaissance",
        "candidat": "Gabriel Attal",
        "valeurs": {
            "fiscal": 0.65,
            "social": 0.20,
            "environnement": 0.45,
            "securite": 0.65,
            "europe": 0.90,
        },
        "positions": [
            "Retraites : défense de la réforme 2023, âge légal à 64 ans et allongement de la durée de cotisation.",
            "Budget : responsabilité budgétaire, baisses d'impôts ciblées, soutien à l'investissement.",
            "Sécurité : fermeté sur la délinquance et les trafics, police de proximité et numérique.",
            "Immigration : maîtrise des flux, intégration et lutte contre les filières.",
            "Europe : approfondissement de l'UE et souveraineté européenne.",
            "Écologie : planification écologique, ENR et accompagnement de l'industrie.",
        ],
        "votes_assemblee": [
            {"date": "2023-03-16", "titre": "Réforme des retraites (projet de loi)", "position": "Pour"},
            {"date": "2023-12-19", "titre": "Projet de loi immigration", "position": "Pour"},
            {"date": "2024-12-04", "titre": "Motion de censure du gouvernement Barnier", "position": "Contre censure"},
            {"date": "2025-12-23", "titre": "Budget pour 2026", "position": "Pour"},
        ],
        "sources": [
            "Programme et action gouvernementale Renaissance",
            "https://parti-renaissance.fr/ (consulté 2026-11-04)",
            "https://fr.wikipedia.org/wiki/Renaissance_(parti) (consulté 2026-11-04)",
            "Votes et débats publics de l'Assemblée nationale (2023-2026)",
        ],
    },
    "lr": {
        "nom": "Les Républicains",
        "candidat": "Bruno Retailleau",
        "valeurs": {
            "fiscal": 0.75,
            "social": 0.40,
            "environnement": 0.15,
            "securite": 0.85,
            "europe": 0.45,
        },
        "positions": [
            "Retraites : majorité favorable à un âge légal relevé, divisions sur le calendrier et les compensations.",
            "Sécurité : fermeté, peines renforcées, lutte contre l'immigration irrégulière.",
            "Immigration : durcissement, quotas, défense de la préférence nationale selon les courants (divisé).",
            "Budget : rigueur, baisse de la dépense publique, divisions internes sur les motions de censure.",
            "Économie : allègement fiscal sur le travail et l'entreprise.",
            "Europe : Europe des nations, défense de la souveraineté française.",
            "Environnement : adaptation plutôt que rupture écologique.",
        ],
        "votes_assemblee": [
            {"date": "2023-03-16", "titre": "Réforme des retraites (projet de loi)", "position": "Divisé"},
            {"date": "2023-12-19", "titre": "Projet de loi immigration", "position": "Pour"},
            {"date": "2024-12-04", "titre": "Motion de censure du gouvernement Barnier", "position": "Divisé"},
            {"date": "2025-12-23", "titre": "Budget pour 2026", "position": "Divisé"},
        ],
        "sources": [
            "Programme et congrès LR",
            "https://republicains.fr/ (consulté 2026-11-04)",
            "Votes et débats publics de l'Assemblée nationale (2023-2026)",
        ],
    },
    "reconquete": {
        "nom": "Reconquête",
        "candidat": "Éric Zemmour",
        "valeurs": {
            "fiscal": 0.70,
            "social": 0.55,
            "environnement": -0.25,
            "securite": 0.95,
            "europe": -0.80,
        },
        "positions": [
            "Immigration : arrêt de l'immigration, préférence nationale, remigration revendiquée.",
            "Sécurité : fermeté maximale, tolérance zéro, défense de la police et de l'armée.",
            "Économie : libéralisme économique, baisse de l'impôt et de la dépense publique.",
            "Retraites : soutien à la réforme et à l'allongement de la durée de travail.",
            "Europe : souverainisme, refus de l'immigration européenne imposée et des transferts de compétences.",
            "Culture/identité : défense de l'identité nationale et de la laïcité stricte.",
        ],
        "votes_assemblee": [
            {"date": "2023-03-16", "titre": "Réforme des retraites (projet de loi)", "position": "Pour"},
            {"date": "2023-12-19", "titre": "Projet de loi immigration", "position": "Pour"},
            {"date": "2024-12-04", "titre": "Motion de censure du gouvernement Barnier", "position": "Pour censure"},
            {"date": "2025-12-23", "titre": "Budget pour 2026", "position": "Contre"},
        ],
        "sources": [
            "Programme Reconquête et interventions d'Éric Zemmour",
            "https://www.reconquete.com/ (consulté 2026-11-04)",
            "Votes et débats publics de l'Assemblée nationale (2023-2026)",
        ],
    },
    "pcf": {
        "nom": "Parti Communiste Français",
        "candidat": "Fabien Roussel",
        "valeurs": {
            "fiscal": -0.95,
            "social": -0.95,
            "environnement": 0.55,
            "securite": -0.60,
            "europe": -0.45,
        },
        "positions": [
            "Retraites : abrogation de la réforme 2023, retour à 60 ans.",
            "Services publics : investissement public, embauches, accès aux soins et à l'énergie.",
            "Immigration : solidarité, régularisation et lutte contre le racisme.",
            "Économie : nationalisations, lutte contre la rente et les profits excessifs.",
            "Pouvoir d'achat : blocage des prix essentiels et hausse des salaires.",
            "Europe : Europe sociale et démocratique, renégociation des traités.",
            "Écologie : transition planifiée avec emplois publics écologiques.",
        ],
        "votes_assemblee": [
            {"date": "2023-03-16", "titre": "Réforme des retraites (projet de loi)", "position": "Contre"},
            {"date": "2023-12-19", "titre": "Projet de loi immigration", "position": "Contre"},
            {"date": "2024-12-04", "titre": "Motion de censure du gouvernement Barnier", "position": "Pour censure"},
            {"date": "2025-12-23", "titre": "Budget pour 2026", "position": "Contre"},
        ],
        "sources": [
            "Programme et congrès PCF",
            "https://pcf.fr/ (consulté 2026-11-04)",
            "https://fr.wikipedia.org/wiki/Parti_communiste_fran%C3%A7ais (consulté 2026-11-04)",
            "Votes et débats publics de l'Assemblée nationale (2023-2026)",
        ],
    },
    "nouvelle_energie": {
        "nom": "Nouvelle Énergie",
        "candidat": "David Lisnard",
        "valeurs": {
            "fiscal": 0.75,
            "social": 0.45,
            "environnement": -0.15,
            "securite": 0.75,
            "europe": -0.20,
        },
        "positions": [
            "Libéralisme fiscal, réduction de l'Etat-providence selon les déclarations de 2026.",
            "Candidature déclarée pour 2027 avec parrainages revendiqués.",
            "Position anti-orleano-libérale et programme non chiffré à date.",
        ],
        "votes_assemblee": [],
        "sources": [
            "https://fr.wikipedia.org/wiki/Nouvelle_%C3%89nergie (consulté 2026-11-04)",
            "Le Monde (2026) (candidature David Lisnard)",
        ],
    },
}

# Alias pour compatibilité d'import selon le nom attendu.
PARTIS_POSITION = PARTIS_POSITIONS
POSITIONS_PARTIS = PARTIS_POSITIONS
PARTI_POSITIONS = PARTIS_POSITIONS
POSITIONS = PARTIS_POSITIONS


def get_positions():
    return PARTIS_POSITIONS


def get_position(parti_id):
    return PARTIS_POSITIONS[parti_id]
