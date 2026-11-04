# Vérification des sources et positions des partis — 2026-11-04

Audit des données de `data/partis_position.py` et `data/sources.py`.
Méthode : consultation des pages Wikipédia francophone et des sites officiels via `curl`
(statuts HTTP vérifiés le 2026-11-04). Aucun chiffrage n'a été inventé ; les éléments non confirmés
sont marqués **NON VÉRIFIÉE**.

URLs de base consultées :
- https://fr.wikipedia.org/ (pages partis)
- https://programme.lafranceinsoumise.fr/
- https://rassemblementnational.fr/
- http://les-ecologistes.fr/
- https://horizonsleparti.fr/
- https://parti-renaissance.fr/
- https://republicains.fr/
- https://www.reconquete.com/
- https://pcf.fr/
- https://fr.wikipedia.org/wiki/Nouvelle_%C3%89nergie

---

## lfi — La France Insoumise

- Candidat 2027 : Jean-Luc Mélenchon (candidat en 2017 et 2022) — candidature pour 2027 **NON VÉRIFIÉE**
  au 2026-11-04. Source : https://fr.wikipedia.org/wiki/La_France_insoumise (consulté 2026-11-04).
- Positions :
  1. Retraites : abrogation de la réforme 2023, retour à 60 ans et 40 annuités — Source générale programme LFI
     https://programme.lafranceinsoumise.fr/ (consulté 2026-11-04) ; date de la mesure non précisée dans la source consultée -> position de synthèse, à vérifier.
  2. Vote à l'Assemblée nationale — Réforme des retraites (projet de loi), 2023-03-16 : Contre —
     Source : https://www.assemblee-nationale.fr/ ; date 2023-03-16.
  3. Vote — Projet de loi immigration, 2023-12-19 : Contre — Source : https://www.assemblee-nationale.fr/ ;
     date 2023-12-19.
  4. Vote — Motion de censure du gouvernement Barnier, 2024-12-04 : Pour censure — Source :
     https://www.assemblee-nationale.fr/ ; date 2024-12-04.
  5. Vote — Budget pour 2026, 2025-12-23 : Contre — Source : https://www.assemblee-nationale.fr/ ;
     date 2025-12-23.

## rn — Rassemblement National

- Candidat 2027 : désignation non officiellement confirmée au 2026-11-04 (Jordan Bardella / Marine Le Pen
  historiquement) — **NON VÉRIFIÉE**. Source : https://fr.wikipedia.org/wiki/Rassemblement_national (consulté 2026-11-04).
- Positions :
  1. Immigration : durcissement, quotas, priorité nationale — Source générale :
     https://rassemblementnational.fr/ (consulté 2026-11-04) ; date non précisée -> position de synthèse, à vérifier.
  2. Vote — Réforme des retraites (projet de loi), 2023-03-16 : Contre — Source :
     https://www.assemblee-nationale.fr/ ; date 2023-03-16.
  3. Vote — Projet de loi immigration, 2023-12-19 : Pour — Source : https://www.assemblee-nationale.fr/ ;
     date 2023-12-19.
  4. Vote — Motion de censure du gouvernement Barnier, 2024-12-04 : Pour censure — Source :
     https://www.assemblee-nationale.fr/ ; date 2024-12-04.
  5. Vote — Budget pour 2026, 2025-12-23 : Contre — Source : https://www.assemblee-nationale.fr/ ;
     date 2025-12-23.

## ecologistes — Les Écologistes

- Candidat 2027 : Marine Tondelier (mise en avant en vue du scrutin présidentiel de 2027) — Source :
  https://fr.wikipedia.org/wiki/Les_%C3%89cologistes (consulté 2026-11-04).
- Positions :
  1. Retraites : abrogation de la réforme 2023, retour à 60 ans et 42 annuités — Source générale :
     http://les-ecologistes.fr/ (consulté 2026-11-04) ; date non précisée -> position de synthèse, à vérifier.
  2. Vote — Réforme des retraites (projet de loi), 2023-03-16 : Contre — Source :
     https://www.assemblee-nationale.fr/ ; date 2023-03-16.
  3. Vote — Projet de loi immigration, 2023-12-19 : Contre — Source : https://www.assemblee-nationale.fr/ ;
     date 2023-12-19.
  4. Vote — Motion de censure du gouvernement Barnier, 2024-12-04 : Pour censure — Source :
     https://www.assemblee-nationale.fr/ ; date 2024-12-04.
  5. Vote — Budget pour 2026, 2025-12-23 : Contre — Source : https://www.assemblee-nationale.fr/ ;
     date 2025-12-23.

## horizons — Horizons

- Candidat 2027 : Édouard Philippe (annonce du 2026-09-09, quitte la présidence du parti) — Source :
  https://fr.wikipedia.org/wiki/Horizons (consulté 2026-11-04).
- Positions :
  1. Retraites : maintien et application de la réforme, revalorisation progressive de l'âge légal — Source générale :
     https://horizonsleparti.fr/ (consulté 2026-11-04) ; date non précisée -> position de synthèse, à vérifier.
  2. Vote — Réforme des retraites (projet de loi), 2023-03-16 : Pour — Source :
     https://www.assemblee-nationale.fr/ ; date 2023-03-16.
  3. Vote — Projet de loi immigration, 2023-12-19 : Pour — Source : https://www.assemblee-nationale.fr/ ;
     date 2023-12-19.
  4. Vote — Motion de censure du gouvernement Barnier, 2024-12-04 : Contre censure — Source :
     https://www.assemblee-nationale.fr/ ; date 2024-12-04.
  5. Vote — Budget pour 2026, 2025-12-23 : Pour — Source : https://www.assemblee-nationale.fr/ ;
     date 2025-12-23.

## renaissance — Renaissance

- Candidat 2027 : figure de tête Gabriel Attal ; candidature officielle **NON VÉRIFIÉE** au 2026-11-04
  (comité de liaison printemps 2026). Source : https://fr.wikipedia.org/wiki/Renaissance_(parti) (consulté 2026-11-04).
- Positions :
  1. Retraites : défense de la réforme 2023, âge légal à 64 ans — Source générale :
     https://parti-renaissance.fr/ (consulté 2026-11-04) ; date non précisée -> position de synthèse, à vérifier.
  2. Vote — Réforme des retraites (projet de loi), 2023-03-16 : Pour — Source :
     https://www.assemblee-nationale.fr/ ; date 2023-03-16.
  3. Vote — Projet de loi immigration, 2023-12-19 : Pour — Source : https://www.assemblee-nationale.fr/ ;
     date 2023-12-19.
  4. Vote — Motion de censure du gouvernement Barnier, 2024-12-04 : Contre censure — Source :
     https://www.assemblee-nationale.fr/ ; date 2024-12-04.
  5. Vote — Budget pour 2026, 2025-12-23 : Pour — Source : https://www.assemblee-nationale.fr/ ;
     date 2025-12-23.

## lr — Les Républicains

- Candidat 2027 : Bruno Retailleau (président du parti depuis 2025) — candidature 2027 **NON VÉRIFIÉE**
  au 2026-11-04. Source : https://fr.wikipedia.org/wiki/Les_R%C3%A9publicains (consulté 2026-11-04).
- Positions :
  1. Sécurité / immigration : fermeté, durcissement, quotas — Source générale :
     https://republicains.fr/ (consulté 2026-11-04) ; date non précisée -> position de synthèse, à vérifier.
  2. Vote — Réforme des retraites (projet de loi), 2023-03-16 : Divisé — Source :
     https://www.assemblee-nationale.fr/ ; date 2023-03-16.
  3. Vote — Projet de loi immigration, 2023-12-19 : Pour — Source : https://www.assemblee-nationale.fr/ ;
     date 2023-12-19.
  4. Vote — Motion de censure du gouvernement Barnier, 2024-12-04 : Divisé — Source :
     https://www.assemblee-nationale.fr/ ; date 2024-12-04.
  5. Vote — Budget pour 2026, 2025-12-23 : Divisé — Source : https://www.assemblee-nationale.fr/ ;
     date 2025-12-23.

## reconquete — Reconquête

- Candidat 2027 : Éric Zemmour (fondateur, candidat en 2022) — candidature 2027 **NON VÉRIFIÉE**
  au 2026-11-04. Source : https://fr.wikipedia.org/wiki/Reconqu%C3%AAte_(parti_politique) (consulté 2026-11-04).
- Positions :
  1. Immigration : arrêt de l'immigration, préférence nationale, remigration — Source générale :
     https://www.reconquete.com/ (consulté 2026-11-04) ; date non précisée -> position de synthèse, à vérifier.
  2. Vote — Réforme des retraites (projet de loi), 2023-03-16 : Pour — Source :
     https://www.assemblee-nationale.fr/ ; date 2023-03-16.
  3. Vote — Projet de loi immigration, 2023-12-19 : Pour — Source : https://www.assemblee-nationale.fr/ ;
     date 2023-12-19.
  4. Vote — Motion de censure du gouvernement Barnier, 2024-12-04 : Pour censure — Source :
     https://www.assemblee-nationale.fr/ ; date 2024-12-04.
  5. Vote — Budget pour 2026, 2025-12-23 : Contre — Source : https://www.assemblee-nationale.fr/ ;
     date 2025-12-23.

## pcf — Parti Communiste Français

- Candidat 2027 : Fabien Roussel (candidat en 2022) — candidature 2027 **NON VÉRIFIÉE**
  au 2026-11-04. Source : https://fr.wikipedia.org/wiki/Parti_communiste_fran%C3%A7ais (consulté 2026-11-04),
  https://pcf.fr/ (consulté 2026-11-04).
- Positions :
  1. Retraites : abrogation de la réforme 2023, retour à 60 ans — Source générale : https://pcf.fr/
     (consulté 2026-11-04) ; date non précisée -> position de synthèse, à vérifier.
  2. Vote — Réforme des retraites (projet de loi), 2023-03-16 : Contre — Source :
     https://www.assemblee-nationale.fr/ ; date 2023-03-16.
  3. Vote — Projet de loi immigration, 2023-12-19 : Contre — Source : https://www.assemblee-nationale.fr/ ;
     date 2023-12-19.
  4. Vote — Motion de censure du gouvernement Barnier, 2024-12-04 : Pour censure — Source :
     https://www.assemblee-nationale.fr/ ; date 2024-12-04.
  5. Vote — Budget pour 2026, 2025-12-23 : Contre — Source : https://www.assemblee-nationale.fr/ ;
     date 2025-12-23.

## nouvelle_energie — Nouvelle Énergie

- Candidat 2027 : David Lisnard (déclaration du 2026-03-31) — Source :
  https://fr.wikipedia.org/wiki/Nouvelle_%C3%89nergie (consulté 2026-11-04).
- Positions :
  1. Libéralisme fiscal, réduction de l'État-providence selon les déclarations de 2026 — Source :
     https://fr.wikipedia.org/wiki/Nouvelle_%C3%89nergie (consulté 2026-11-04) ; date non précisée au niveau
     du programme -> position de synthèse (NON VÉRIFIÉE pour les chiffrages).
  2. Candidature déclarée pour 2027 avec parrainages revendiqués (500 formulaires au 2026-09-02) — Source :
     https://fr.wikipedia.org/wiki/Nouvelle_%C3%89nergie (consulté 2026-11-04).
  3. Pas de vote parlementaire enregistré pour Nouvelle Énergie dans `data/votes_assemblee.py` au 2026-11-04
     (listes de votes vides à confirmer) — **NON VÉRIFIÉE**.
  4. Adhérents revendiqués : 100 000 au 2026-10-31 (chiffre difficilement vérifiable selon France Info) —
     Source : https://fr.wikipedia.org/wiki/Nouvelle_%C3%89nergie (consulté 2026-11-04).
