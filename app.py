# -*- coding: utf-8 -*-
"""SimuPartis — Comparaison transparente de programmes présidentiels (2027).

Interface repensée : peu d'écrans, icônes Material, cartes bordées,
score explicite avec intervalle d'incertitude, provenance de chaque mesure.
"""

import json
import io
import statistics as stats

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from data.baseline import get_baseline_values, PARAM_DEFINITIONS, GROUPES, BASELINE
from data.registry import PARTIS, get_partis_disponibles
from data.votes_assemblee import VOTES as VOTES_AN
from data.partis_position import PARTIS_POSITIONS
from data.sources import SOURCES
from engine.simulator import simuler_multiples
from engine.uncertainty import uncertainty_band
from metrics import compute_scores, calculer_robustesse, norm_score

# ── Configuration page ────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SimuPartis — simulation comparative",
    page_icon=":material/analytics:",
    layout="wide",
)

# ── Poids par catégorie (poids par défaut du modèle) ─────────────────────────
GROUPES_WEIGHTS = {
    "economie": 0.35,
    "social": 0.25,
    "environnement": 0.25,
    "securite": 0.15,
}
GROUPE_LABEL = {
    "economie": "Économie",
    "social": "Social",
    "environnement": "Environnement",
    "securite": "Sécurité & Immigration",
}
GROUPE_ICON = {
    "economie": "📈",
    "social": "🤝",
    "environnement": "🌿",
    "securite": "🛡️",
}

# ── État initial ──────────────────────────────────────────────────────────────
if "annees" not in st.session_state:
    st.session_state["annees"] = 5
if "partis_selection" not in st.session_state:
    st.session_state["partis_selection"] = {pid: True for pid in get_partis_disponibles()}
if "custom_weights" not in st.session_state:
    st.session_state["custom_weights"] = GROUPES_WEIGHTS.copy()
if "theme" not in st.session_state:
    st.session_state["theme"] = "light"

# ── Sidebar (filtres globaux uniquement) ──────────────────────────────────────
with st.sidebar:
    st.title("SimuPartis")
    st.caption("Simulation comparative des programmes présidentiels 2027 — France")
    st.space("medium")

    st.subheader("Partis à comparer")
    disponible = get_partis_disponibles()
    for pid in disponible:
        info = PARTIS[pid]
        st.session_state["partis_selection"][pid] = st.checkbox(
            f"{info['nom']}",
            value=st.session_state["partis_selection"].get(pid, True),
            key=f"p_{pid}",
            help=info.get("candidat", ""),
        )

    st.space("medium")
    st.subheader("Horizon")
    st.session_state["annees"] = st.slider("Années de simulation", 1, 7, st.session_state["annees"], key="annees_slider")

    st.space("medium")
    st.subheader("Stress-test")
    st.session_state["stress_enabled"] = st.toggle("Activer un choc aléatoire", value=st.session_state.get("stress_enabled", False), key="stress_toggle")
    if st.session_state["stress_enabled"]:
        st.session_state["stress_severity"] = st.slider("Sévérité du choc", 0.5, 2.0, 1.0, 0.5, key="stress_sev")

    st.space("medium")
    st.subheader("Pondérations")
    st.caption("Poids de chaque catégorie dans le score global.")
    for cat, poids_defaut in GROUPES_WEIGHTS.items():
        st.session_state["custom_weights"][cat] = st.slider(
            f"{GROUPE_ICON[cat]} {GROUPE_LABEL[cat]}",
            0.0, 1.0,
            float(st.session_state["custom_weights"].get(cat, poids_defaut)),
            0.05,
            key=f"w_{cat}",
        )

# ── Sélection effective ───────────────────────────────────────────────────────
programmes = {pid: PARTIS[pid]["programme"] for pid in get_partis_disponibles() if st.session_state["partis_selection"].get(pid)}

if not programmes:
    st.info("Sélectionnez au moins un parti dans la barre latérale pour lancer la simulation.")
    st.stop()

# ── Lancement ─────────────────────────────────────────────────────────────────
lancement = st.button("Lancer la simulation", type="primary", icon=":material/play_arrow:")

if lancement:
    with st.status("Simulation en cours…", expanded=True) as status:
        st.write("Calcul des trajectoires macroéconomiques…")
        resultats, regions, details, alertes = simuler_multiples(
            programmes,
            st.session_state["annees"],
            stress_enabled=st.session_state.get("stress_enabled", False),
            stress_severity=st.session_state.get("stress_severity", 1.0),
        )
        st.write("Évaluation de la robustesse aux chocs…")
        robustesse = calculer_robustesse(programmes, st.session_state["annees"])
        status.update(label="✅ Simulation terminée", state="complete")

    st.session_state.pop("uncertainty", None)
    st.session_state["resultats"] = resultats
    st.session_state["details"] = details
    st.session_state["robustesse"] = robustesse
    st.session_state["alertes"] = alertes
    st.rerun()

# ── Guard ─────────────────────────────────────────────────────────────────────
if "resultats" not in st.session_state:
    st.markdown(
        """
        ### Bienvenue dans SimuPartis

        SimuPartis compare l'impact des programmes des principaux partis sur
        l'économie, le social, l'environnement et la sécurité sur plusieurs années.

        1. Sélectionnez les partis dans la barre latérale.
        2. Ajustez les pondérations si vous le souhaitez.
        3. Cliquez sur **Lancer la simulation**.

        Les résultats sont des **scénarios de comparaison**, pas des prévisions.
        Le moteur applique les mesures des programmes à une baseline macroéconomique
        et fait tourner des équations (chômage, inflation, dette, CO₂, etc.) année
        par année. Des garde-fous empêchent les valeurs aberrantes, mais chaque
        mesure de parti reste une hypothèse à vérifier.

        Consultez l'onglet *Sources & méthodes* pour comprendre les limites et les
        niveaux de fiabilité de chaque donnée.
        """
    )
    st.stop()

resultats = st.session_state["resultats"]
details = st.session_state["details"]
robustesse = st.session_state.get("robustesse", {})
annees_sim = st.session_state["annees"]
tend_final = resultats["tendanciel"][-1]
t0 = resultats["tendanciel"][0]

# ── Navigation principale ─────────────────────────────────────────────────────
tab_comparer, tab_detail, tab_sources = st.tabs([
    "Comparer les programmes",
    "Détail par parti",
    "Sources & méthodes",
])

# ══════════════════════════════════════════════════════════════════════════════
# ONGLET 1 — Comparer
# ══════════════════════════════════════════════════════════════════════════════
with tab_comparer:
    st.header("Classement des programmes", icon=":material/leaderboard:")

    # Score total
    scores = compute_scores(resultats)
    pid_list = [p for p in resultats if p != "tendanciel"]
    ranked = sorted(pid_list, key=lambda p: scores.get(p, {}).get("total", 0), reverse=True)

    col_m1, col_m2, col_m3 = st.columns(3)
    with col_m1:
        st.metric("Partis simulés", len(pid_list))
    with col_m2:
        st.metric("PIB tendanciel final", f"{tend_final['pib']:.0f} Mds€")
    with col_m3:
        st.metric("Chômage tendanciel final", f"{tend_final['chomage']:.1f} %")

    # ── Avertissements de réalisme (ce que le moteur a détecté) ────────────────
    alertes = st.session_state.get("alertes", {})
    alertes_tend = alertes.get("tendanciel", [])
    alertes_partis = {}
    for pid in pid_list:
        a = alertes.get(pid, [])
        if a:
            alertes_partis[PARTIS[pid]["nom"]] = sorted(set(a))

    if alertes_tend or alertes_partis:
        st.warning(
            "⚠️ **Le moteur a détecté des dérives hors zone de crédibilité.** "
            "Ces résultats sont des scénarios de comparaison, pas des prévisions. "
            "Vérifiez les hypothèses avant toute interprétation."
        )
        with st.expander("Voir les alertes détectées par le moteur", expanded=False):
            if alertes_tend:
                st.markdown("**Tendanciel (statut quo) :**")
                for a in sorted(set(alertes_tend)):
                    st.markdown(f"- {a}")
            if alertes_partis:
                st.markdown("**Par parti (dernière année simulée) :**")
                for nom, lst in alertes_partis.items():
                    st.markdown(f"- **{nom}** : " + "; ".join(lst))
    else:
        st.info("Aucune dérive majeure détectée par les garde-fous de réalisme.")

    # Podium
    st.subheader("Podium", icon=":material/emoji_events:")
    if alertes_tend or alertes_partis:
        st.caption("Le podium est présenté à titre indicatif seulement ; des alertes de réalisme ont été détectées ci-dessus.")
    pod_cols = st.columns(3)
    medailles = ["🥇", "🥈", "🥉"]
    for i in range(min(3, len(ranked))):
        pid = ranked[i]
        info = PARTIS[pid]
        sc = scores.get(pid, {}).get("total", 0)
        with pod_cols[i]:
            with st.container(border=True):
                st.markdown(f"### {medailles[i]} {info['nom']}")
                st.caption(info.get("candidat", ""))
                st.metric("Score", f"{sc*100:+.1f} pts", help="Écart au tendanciel (score normalisé). Si des alertes de réalisme sont affichées, ce score est à interpréter avec prudence.")

    st.divider()

    # Barre de score par catégorie
    st.subheader("Score par catégorie", icon=":material/bar_chart:")
    rows = []
    for pid in ranked:
        info = PARTIS[pid]
        s = scores.get(pid, {})
        row = {"Parti": info["nom"], "Total": round(s.get("total", 0) * 100, 1)}
        for cat in GROUPES_WEIGHTS:
            row[GROUPE_LABEL[cat]] = round(s.get(cat, 0) * 100, 1)
        rows.append(row)
    df_scores = pd.DataFrame(rows)
    st.dataframe(
        df_scores,
        width="stretch",
        hide_index=True,
        column_config={
            "Total": st.column_config.NumberColumn("Total", format="%.1f"),
        },
    )

    st.divider()

    # Radar
    st.subheader("Profil comparatif (radar)", icon=":material/radar:")
    pv_list = [p for p, i in PARAM_DEFINITIONS.items() if p in resultats["tendanciel"][-1]]
    fig_radar = go.Figure()
    for pid, info in PARTIS.items():
        if pid not in resultats:
            continue
        final = resultats[pid][-1]
        vals = []
        for p in pv_list:
            sens = BASELINE.get(p, {}).get("sens", "+")
            vals.append(norm_score(final, p, sens))
        fig_radar.add_trace(go.Scatterpolar(
            r=vals,
            theta=[PARAM_DEFINITIONS[p]["label"] for p in pv_list],
            name=info["nom"],
            line=dict(color=info.get("couleur", "#888"), width=3),
            fill="toself",
            opacity=0.25,
            hovertemplate="<b>%{theta}</b><br>Score: %{r:.0f}/100<extra></extra>",
        ))
    fig_radar.add_trace(go.Scatterpolar(
        r=[50] * len(pv_list),
        theta=[PARAM_DEFINITIONS[p]["label"] for p in pv_list],
        name="Tendanciel",
        line=dict(color="#888", dash="dash"),
        opacity=0.4,
    ))
    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        height=520,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(orientation="h", yanchor="bottom", y=-0.2),
    )
    st.plotly_chart(fig_radar, width="stretch")
    st.caption("50 = valeur tendancielle. Au-dessus de 50 = mieux que le statu quo pour ce paramètre.")

    # Robustesse
    st.subheader("Robustesse aux chocs", icon=":material/shield:")
    st.caption("Stabilité du rang du parti sous 4 scénarios de choc (sévérité 0,5 à 2,0).")
    if robustesse:
        rows_r = []
        for pid in ranked:
            info_r = robustesse.get(pid, {})
            rows_r.append({
                "Parti": PARTIS[pid]["nom"],
                "Robustesse (0–100)": round(info_r.get("robustesse", 0), 1),
                "Rangs observés": " → ".join(str(r) for r in info_r.get("ranks", [])),
                "Écart min-max": info_r.get("etendue_rang", 0),
            })
        st.dataframe(pd.DataFrame(rows_r), width="stretch", hide_index=True)
    else:
        st.caption("Relancez une simulation pour calculer la robustesse.")

    st.divider()
    unc_toggle = st.toggle(
        "Calculer intervalle d'incertitude",
        value=st.session_state.get("unc_toggle", False),
        key="unc_toggle",
    )
    if unc_toggle:
        unc = st.session_state.get("uncertainty")
        if unc is None:
            with st.spinner("Calcul de l'intervalle d'incertitude…"):
                unc = uncertainty_band(programmes, annees_sim, n_samples=20, seed=42)
                st.session_state["uncertainty"] = unc
        if unc:
            st.subheader("Intervalle d'incertitude", icon=":material/show_chart:")
            rows_u = []
            for pid in ranked:
                band = unc.get(pid, {}) or {}
                p5 = band.get("p5", {}) or {}
                p95 = band.get("p95", {}) or {}
                rows_u.append({
                    "Parti": PARTIS[pid]["nom"],
                    "PIB p5": p5.get("pib"),
                    "PIB p95": p95.get("pib"),
                    "Dette p5": p5.get("dette_publique"),
                    "Dette p95": p95.get("dette_publique"),
                })
            df_u = pd.DataFrame(rows_u)
            df_u.columns = ["Parti", "PIB p5", "PIB p95", "Dette p5", "Dette p95"]
            st.dataframe(df_u, width="stretch", hide_index=True)

# ══════════════════════════════════════════════════════════════════════════════
# ONGLET 2 — Détail par parti
# ══════════════════════════════════════════════════════════════════════════════
with tab_detail:
    st.header("Détail des impacts par mesure", icon=":material/description:")

    pid_choisi = st.selectbox(
        "Choisir un parti",
        options=pid_list,
        format_func=lambda x: PARTIS[x]["nom"],
        key="detail_parti",
    )
    info = PARTIS[pid_choisi]
    st.subheader(f"{info['nom']}", icon=":material/person:")
    st.caption(f"Candidat : {info.get('candidat', '—')}")

    det = details.get(pid_choisi, [])
    if not det:
        st.info("Aucun détail de mesure disponible.")
    else:
        for da in det:
            with st.expander(f"Année {da['annee']}", expanded=(da["annee"] == 1)):
                if da["impacts"]:
                    st.markdown("**Mesures appliquées**")
                    for imp in da["impacts"]:
                        cible = imp.get("cible", "")
                        label = PARAM_DEFINITIONS.get(cible, {}).get("label", cible)
                        avec_source = imp.get("source", "—")
                        st.markdown(
                            f"- **{imp['nom']}** : {label} "
                            f"`{imp.get('avant', 0)}` → `{imp.get('apres', 0)}`  \n"
                            f"  Source : {avec_source}"
                        )
                if da["macro"]:
                    st.markdown("**Effets macroéconomiques induits**")
                    for m in da["macro"]:
                        st.markdown(f"- {m.get('nom','')} : cible `{m.get('cible','')}`, Δ {m.get('delta',0):+.2f}")

    st.divider()
    st.subheader("Positionnement documenté", icon=":material/info:")
    pos = PARTIS_POSITIONS.get(pid_choisi, {})
    for p in pos.get("positions", []):
        st.markdown(f"- {p}")
    if pos.get("sources"):
        st.caption("Sources : " + " ; ".join(pos["sources"]))

# ═══════════════════════════════════════════════════════════════════════════════
# ONGLET 3 — Sources & méthodes
# ══════════════════════════════════════════════════════════════════════════════
with tab_sources:
    st.header("Sources, données et limites", icon=":material/library_books:")

    st.subheader("Provenance des programmes", icon=":material/link:")
    for item in SOURCES.get("programmes", []):
        st.markdown(f"- {item['label']} : {item['url']}")

    st.subheader("Sources macroéconomiques", icon=":material/insert_chart:")
    for item in SOURCES.get("macro", []):
        st.markdown(f"- {item}")

    st.subheader("Limites du modèle", icon=":material/warning:")
    st.markdown(
        """
        - Ce simulateur est un **modèle de comparaison**, pas un outil de prévision.
        - Chaque mesure d'un programme est traduite en paramètres chiffrés du modèle ;
          les chiffres sont des estimations et comportent une marge d'erreur.
        - Le score global est une moyenne pondérée des catégories ; vous pouvez modifier
          les poids dans la barre latérale pour refléter vos propres priorités.
        - La robustesse mesure la stabilité du classement face à des chocs aléatoires ;
          un parti bien classé mais peu robuste voit son rang varier selon le scénario.
        - Les votes à l'Assemblée nationale sont des repères publics, non des prédictions
          de comportement futur.
        """
    )

    st.subheader("Votes à l'Assemblée nationale (repères)", icon=":material/gavel:")
    if VOTES_AN:
        for v in VOTES_AN:
            with st.expander(f"{v.get('date', '—')} — {v.get('titre', v.get('id'))}"):
                st.markdown(f"- Objet : {v.get('objet', '—')}")
                st.markdown(f"- Résultat : {v.get('resultat', '—')}")
                positions = v.get("positions", {})
                rows_v = []
                for pid in pid_list:
                    if pid in positions:
                        rows_v.append({"Parti": PARTIS[pid]["nom"], "Position": positions[pid]})
                if rows_v:
                    st.dataframe(pd.DataFrame(rows_v), width="stretch", hide_index=True)
                st.caption(f"Fiabilité : {v.get('fiabilite', 'Synthèse pédagogique')}")
    else:
        st.info("Aucun repère de vote disponible.")

# ── Footer ────────────────────────────────────────────────────────────────────
st.caption("SimuPartis — simulation comparative • Données : programmes officiels et sources publiques • Non une prédiction")
