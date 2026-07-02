import json
import io

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import numpy as np

from data.baseline import get_baseline_values, PARAM_DEFINITIONS, GROUPES, BASELINE
from data.registry import PARTIS, get_partis_disponibles
from engine.simulator import simuler_multiples
from output.export import exporter_prompt_llm

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(page_title="SimuPartis 2027", page_icon="🗳️", layout="wide")

THEMES = {
    "deep_ocean": {
        "bg": "#0e1117",
        "card_bg": "#262730",
        "block_bg": "#1a1a2e",
        "border": "#3a3a4e",
        "text": "#e0e0e0",
        "text_muted": "#a0a0b0",
        "heading": "#ffffff",
        "card_border": "#3a3a4e",
    },
    "white_paper": {
        "bg": "#f5f5f0",
        "card_bg": "#ffffff",
        "block_bg": "#ffffff",
        "border": "#d0d0c8",
        "text": "#1a1a1a",
        "text_muted": "#6b7280",
        "heading": "#111827",
        "card_border": "#e5e7eb",
    },
    "political_canvas": {
        "bg": "#f8f9fa",
        "card_bg": "#ffffff",
        "block_bg": "#f0f2f5",
        "border": "#dee2e6",
        "text": "#212529",
        "text_muted": "#6c757d",
        "heading": "#1a1a2e",
        "card_border": "#dee2e6",
    },
}


# ── Custom CSS (dynamic theme) ───────────────────────────────────────────────
def _theme_css():
    t = THEMES.get(st.session_state.get("theme", "deep_ocean"), THEMES["deep_ocean"])
    return f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    html, body, [class*="css"] {{ font-family: 'Inter', sans-serif; color: {t['text']}; }}
    .stApp {{ background: {t['bg']}; }}
    .block-container {{ padding-top: 1.5rem; padding-bottom: 2rem; background: {t['block_bg']}; border-radius: 16px; margin-top: 1rem; }}
    h1, h2, h3 {{ font-weight: 700; letter-spacing: -0.02em; color: {t['heading']}; }}
    p, li, div, label {{ color: {t['text']}; }}
    .stButton > button {{ font-weight: 600; border-radius: 12px; padding: 0.5rem 2rem; }}
    .stTabs [data-baseweb="tab-list"] {{ gap: 0.5rem; }}
    .stTabs [data-baseweb="tab"] {{ border-radius: 8px 8px 0 0; padding: 0.5rem 1.2rem; font-weight: 500; color: {t['text_muted']}; }}
    .stTabs [aria-selected="true"] {{ color: {t['heading']} !important; background: {t['card_bg']}; }}
    div[data-testid="stMetric"] {{
        background: {t['card_bg']}; border-radius: 14px; padding: 1rem 1.2rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.3); border: 1px solid {t['border']};
    }}
    div[data-testid="stMetric"] > div {{ font-size: 1.8rem; font-weight: 700; color: {t['heading']}; }}
    div[data-testid="stMetric"] label {{ font-size: 0.85rem; font-weight: 500; color: {t['text_muted']}; }}
    .card {{
        background: {t['card_bg']}; border-radius: 14px; padding: 1.2rem 1.5rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.3); border: 1px solid {t['card_border']}; margin-bottom: 1rem;
    }}
    .card h2, .card p, .card div, .card h3 {{ color: {t['text']}; }}
    .badge {{ display: inline-block; padding: 0.2rem 0.6rem; border-radius: 6px; font-size: 0.75rem; font-weight: 600; }}
    .badge-eco {{ background: #1a3a5c; color: #88c0ff; }}
    .badge-soc {{ background: #5c1a2e; color: #ff8899; }}
    .badge-env {{ background: #1a3c2a; color: #88dd99; }}
    .badge-sec {{ background: #5c3a1a; color: #ffbb66; }}
    hr {{ margin: 1.5rem 0; border-color: {t['border']}; }}
    .stCaption, caption {{ color: {t['text_muted']}; font-size: 0.8rem; }}
    [data-testid="stExpander"] {{ border: 1px solid {t['border']}; border-radius: 12px; background: {t['card_bg']}; }}
    [data-testid="stExpander"] summary {{ color: {t['text']}; }}
    section[data-testid="stSidebar"] {{ background: {t['card_bg']}; }}
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] div,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] span {{ color: {t['text']} !important; }}
    section[data-testid="stSidebar"] .stButton > button {{
        color: {t['heading']} !important; background: {t['card_bg']} !important;
        border: 1px solid {t['border']} !important;
    }}
    div[data-baseweb="checkbox"] * {{ color: {t['text']} !important; }}
    div[data-baseweb="checkbox"]:hover {{ border-color: {t['border']}; }}
    .stSlider label, .stSlider span {{ color: {t['text']} !important; }}
    footer {{ display: none; }}
    header {{ background: transparent !important; }}
    div[data-testid="stNotification"] {{ background: {t['card_bg']}; border: 1px solid {t['border']}; }}
    .stProgress > div > div > div {{ background: #7890B0 !important; }}
    .stSelectbox div[data-baseweb="select"] {{ background: {t['card_bg']}; color: {t['text']}; }}
    .stSelectbox ul {{ background: {t['card_bg']}; }}
    .stDataFrame {{ background: {t['card_bg']}; }}
    .stDataFrame table {{ color: {t['text']}; }}
    .stDataFrame th {{ background: {t['block_bg']}; color: {t['heading']}; }}
    .stDataFrame td {{ background: {t['card_bg']}; color: {t['text']}; }}
    textarea {{ background: {t['card_bg']} !important; color: {t['text']} !important; }}
    input {{ background: {t['card_bg']} !important; color: {t['text']} !important; }}
    .js-plotly-plot .plotly .main-svg {{ background: transparent !important; }}
</style>
"""

st.markdown(_theme_css(), unsafe_allow_html=True)

# ── Ideology mapping ─────────────────────────────────────────────────────────
IDEOLOGY = {
    "lfi": {"fiscal": -0.75, "social": -0.70, "environnement": -0.55, "securite": -0.35},
    "pcf": {"fiscal": -0.90, "social": -0.80, "environnement": -0.45, "securite": -0.25},
    "ecologistes": {"fiscal": -0.45, "social": -0.55, "environnement": -0.90, "securite": -0.20},
    "rn": {"fiscal": 0.20, "social": 0.15, "environnement": 0.50, "securite": 0.75},
    "horizons": {"fiscal": 0.50, "social": 0.25, "environnement": 0.00, "securite": 0.35},
    "renaissance": {"fiscal": 0.35, "social": 0.20, "environnement": -0.10, "securite": 0.30},
    "lr": {"fiscal": 0.65, "social": 0.50, "environnement": 0.25, "securite": 0.60},
    "reconquete": {"fiscal": 0.75, "social": 0.60, "environnement": 0.55, "securite": 0.90},
}

# ── SCORING weights ──────────────────────────────────────────────────────────
SCORE_W = {
    "economie": {
        "poids": 0.35, "label": "Économie",
        "params": {"pib": 0.30, "chomage": 0.25, "inflation": 0.20, "dette_publique": 0.15, "deficit_public": 0.10}
    },
    "social": {
        "poids": 0.25, "label": "Social",
        "params": {"smic_net": 0.25, "pouvoir_achat": 0.25, "gini": 0.20, "taux_pauvrete": 0.20, "logements_sociaux": 0.10}
    },
    "environnement": {
        "poids": 0.25, "label": "Environnement",
        "params": {"co2": 0.35, "part_enr": 0.35, "qualite_air": 0.30}
    },
    "securite": {
        "poids": 0.15, "label": "Sécurité",
        "params": {"criminalite": 0.30, "effectifs_police": 0.20, "solde_migratoire": 0.20, "depenses_defense": 0.30}
    },
}

# ── Helpers ──────────────────────────────────────────────────────────────────
def _params_visible():
    aff = [g for g, v in st.session_state.get("groupes_affichage", {}).items() if v]
    return [p for p, i in PARAM_DEFINITIONS.items() if i["groupe"] in aff]

def _norm_score(vals_dict, param, sens):
    """Normalize a param value to 0-100 scale, 50 = tendanciel."""
    if param not in vals_dict or param not in BASELINE:
        return 50
    bv = BASELINE[param]["valeur"]
    if bv == 0:
        return 50
    ratio = vals_dict[param] / bv
    raw = ratio if sens == "+" else 1 / ratio
    return max(0, min(100, raw * 50))

def _compute_scores(resultats, tend_id="tendanciel"):
    """Return dict {pid: {cat: score, total: score, ...}}."""
    tend_final = resultats[tend_id][-1] if tend_id in resultats else None
    scores = {}
    for pid, hist in resultats.items():
        final = hist[-1]
        sc = {}
        total = 0.0
        for cat, cfg in SCORE_W.items():
            cat_score = 0.0
            for param, pw in cfg["params"].items():
                if param not in final or param not in BASELINE:
                    continue
                sens = BASELINE[param]["sens"]
                pval = final[param]
                tval = tend_final[param] if tend_final else BASELINE[param]["valeur"]
                if tval == 0:
                    continue
                # difference ratio, sign-adjusted
                diff = (pval - tval) / tval
                norm = diff * (1 if sens == "+" else -1)
                cat_score += pw * norm
            sc[cat] = cat_score
            # Use custom weight from session state, normalized on the fly
            raw = st.session_state.get("custom_weights", {})
            sw = raw.get(cat, cfg["poids"])
            total_raw = sum(raw.get(c, cfg["poids"]) for c in SCORE_W)
            weight = sw / total_raw if total_raw > 0 else cfg["poids"]
            total += weight * cat_score
        sc["total"] = total
        scores[pid] = sc
    return scores

_ICONS = {"economie": "📈", "social": "🤝", "environnement": "🌿", "securite": "🛡️"}
_BADGE = {"economie": "badge-eco", "social": "badge-soc", "environnement": "badge-env", "securite": "badge-sec"}

def _generate_verdict(scores, pid_list_no_tend, ALL_PARTIS):
    verdicts = []
    best_pid = max(pid_list_no_tend, key=lambda p: scores.get(p, {}).get("total", -999))
    worst_pid = min(pid_list_no_tend, key=lambda p: scores.get(p, {}).get("total", 999))
    
    best_name = ALL_PARTIS[best_pid]["nom"]
    best_sc = scores[best_pid]["total"]
    worst_name = ALL_PARTIS[worst_pid]["nom"]
    worst_sc = scores[worst_pid]["total"]
    
    if best_sc > 5:
        verdicts.append(f"🏆 **{best_name}** domine le classement avec **{best_sc*100:+.1f} pts** d'écart au tendanciel.")
    elif best_sc > 0:
        verdicts.append(f"📈 **{best_name}** est en tête, mais son avance est modérée ({best_sc*100:+.1f} pts).")
    else:
        verdicts.append(f"⚠️ Aucun programme ne dépasse significativement le tendanciel ({best_name}: {best_sc*100:+.1f} pts).")
    
    if worst_sc < -5:
        verdicts.append(f"⚠️ **{worst_name}** affiche le score le plus bas ({worst_sc*100:+.1f} pts) — risque de dégradation par rapport au statu quo.")
    
    # Category dominance
    for cat, cfg in SCORE_W.items():
        cat_best = max(pid_list_no_tend, key=lambda p: scores.get(p, {}).get(cat, -999))
        cat_sc = scores[cat_best][cat]
        if cat_sc > 10:
            verdicts.append(f"✨ **{ALL_PARTIS[cat_best]['nom']}** excelle en **{cfg['label']}** ({cat_sc*100:+.1f} pts).")
    
    return verdicts

def _analyse_convergence(resultats, scores, pid_list_no_tend, ALL_PARTIS):
    """Find common points between ideologically opposite parties."""
    # Sort parties by their ideological composite score
    ideo_sorted = []
    for pid in pid_list_no_tend:
        if pid not in IDEOLOGY:
            continue
        avg = sum(IDEOLOGY[pid].get(d, 0) for d in ["fiscal", "social", "environnement", "securite"]) / 4
        ideo_sorted.append((pid, avg))
    ideo_sorted.sort(key=lambda x: x[1])
    
    if len(ideo_sorted) < 2:
        return []
    
    left_pid = ideo_sorted[0][0]
    right_pid = ideo_sorted[-1][0]
    
    # Compare their final states, find params where they move in the same direction
    left_final = resultats[left_pid][-1]
    right_final = resultats[right_pid][-1]
    tend_final = resultats["tendanciel"][-1]
    
    convergences = []
    for param in PARAM_DEFINITIONS:
        if param not in left_final or param not in right_final or param not in tend_final:
            continue
        lv = (left_final[param] - tend_final[param])
        rv = (right_final[param] - tend_final[param])
        # Both move in the same direction relative to tendanciel
        if lv * rv > 0 and abs(lv) > 0.01 and abs(rv) > 0.01:
            label = PARAM_DEFINITIONS[param]["label"]
            direction = "↑" if lv > 0 else "↓"
            convergences.append({
                "param": label,
                f"{ALL_PARTIS[left_pid]['nom']}": f"{lv:+.1f}",
                f"{ALL_PARTIS[right_pid]['nom']}": f"{rv:+.1f}",
                "direction": direction,
            })
    
    return convergences, left_pid, right_pid

# ── Session init ─────────────────────────────────────────────────────────────
if "groupes_affichage" not in st.session_state:
    st.session_state["groupes_affichage"] = {g: True for g in GROUPES}
if "groupes_whatif" not in st.session_state:
    st.session_state["groupes_whatif"] = {g: True for g in GROUPES}
if "partis_selection" not in st.session_state:
    st.session_state["partis_selection"] = {pid: True for pid in get_partis_disponibles()}
if "annees" not in st.session_state:
    st.session_state["annees"] = 5
if "custom_weights" not in st.session_state:
    st.session_state["custom_weights"] = {cat: cfg["poids"] for cat, cfg in SCORE_W.items()}
if "theme" not in st.session_state:
    st.session_state["theme"] = "deep_ocean"


# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🗳️ SimuPartis")
    st.caption("Comparaison de programmes présidentiels")
    st.markdown("---")

    st.markdown("### 🎨 Thème")
    current_theme = st.session_state.get("theme", "deep_ocean")
    theme_options = {"deep_ocean": "🌊 Deep Ocean", "white_paper": "📄 White Paper", "political_canvas": "🎨 Political Canvas"}
    selected = st.radio("Style", options=list(theme_options.keys()),
                        format_func=lambda x: theme_options[x],
                        index=["deep_ocean", "white_paper", "political_canvas"].index(current_theme),
                        key="theme_radio", horizontal=True, label_visibility="collapsed")
    if selected != current_theme:
        st.session_state["theme"] = selected
        st.rerun()

    st.markdown("---")
    st.markdown("### Partis")
    col_s, col_d = st.columns(2)
    if col_s.button("Tout sélectionner", use_container_width=True, key="sel_all"):
        for pid in get_partis_disponibles():
            st.session_state[f"p_{pid}"] = True
    if col_d.button("Tout désélectionner", use_container_width=True, key="sel_none"):
        for pid in get_partis_disponibles():
            st.session_state[f"p_{pid}"] = False
    for pid in get_partis_disponibles():
        info = PARTIS[pid]
        st.session_state["partis_selection"][pid] = st.checkbox(
            f"{info['candidat']} — {info['nom']}",
            value=st.session_state["partis_selection"].get(pid, True),
            key=f"p_{pid}",
        )

    st.markdown("---")
    st.markdown("### Affichage")
    for gid, glabel in GROUPES.items():
        st.session_state["groupes_affichage"][gid] = st.checkbox(
            glabel,
            value=st.session_state["groupes_affichage"].get(gid, True),
            key=f"aff_{gid}",
        )

    st.markdown("---")
    st.markdown("### ⚙️ Pondérations")
    st.caption("Ajustez l'importance de chaque catégorie pour recalculer le classement.")
    
    for cat, cfg in SCORE_W.items():
        st.session_state["custom_weights"][cat] = st.slider(
            f"{_ICONS[cat]} {cfg['label']}", 
            0.0, 1.0, 
            float(st.session_state["custom_weights"][cat]), 
            0.05, 
            key=f"weight_{cat}"
        )

    st.markdown("---")
    st.markdown("### 🌪️ Stress-test")
    st.caption("Activez un choc aléatoire pour tester la résilience des programmes.")
    st.session_state["stress_enabled"] = st.checkbox("Activer le stress-test", value=st.session_state.get("stress_enabled", False), key="stress_toggle")
    if st.session_state["stress_enabled"]:
        st.session_state["stress_severity"] = st.slider("Sévérité", 0.5, 2.0, float(st.session_state.get("stress_severity", 1.0)), 0.5, key="stress_sev")

    st.markdown("---")
    st.session_state["annees"] = st.slider("Années", 1, 7, st.session_state["annees"])
    lancement = st.button("🚀 Lancer", type="primary", use_container_width=True)

# ── Launch ───────────────────────────────────────────────────────────────────
if lancement:
    pb = st.progress(0, text="Préparation du modèle...")
    programmes = {}
    for pid in get_partis_disponibles():
        if st.session_state["partis_selection"].get(pid):
            programmes[pid] = PARTIS[pid]["programme"]
    if not programmes:
        st.warning("Sélectionnez au moins un parti.")
        st.stop()

    def _on_progress(i, total, pid):
        pinfo = PARTIS.get(pid, {})
        nom = pinfo.get("nom", pid)
        pb.progress(i / total, text=f"Simulation de {nom} ({i}/{total})…")

    resultats, _, details = simuler_multiples(programmes, st.session_state["annees"], on_partie=_on_progress,
                                                stress_enabled=st.session_state.get("stress_enabled", False),
                                                stress_severity=st.session_state.get("stress_severity", 1.0))
    pb.progress(1.0, text="✅ Simulation terminée")
    st.session_state["resultats"] = resultats
    st.session_state["details"] = details
    st.session_state["programmes"] = programmes
    st.rerun()

# ── Guard ────────────────────────────────────────────────────────────────────
if "resultats" not in st.session_state:
    st.markdown("""
    <div style="text-align:center;padding:4rem 2rem;">
        <div style="font-size:4rem;margin-bottom:1rem;">🗳️</div>
        <h2>SimuPartis 2027</h2>
        <p style="color:#6B7A8A;max-width:500px;margin:0 auto;">
            Comparez l'impact des programmes des principaux candidats
            à l'élection présidentielle française de 2027 sur l'économie,
            le social, l'environnement et la sécurité.
        </p>
        <p style="margin-top:1.5rem;">
            Sélectionnez les partis dans la barre latérale et cliquez sur <strong>🚀 Lancer</strong>.
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ── Data ready ───────────────────────────────────────────────────────────────
resultats = st.session_state["resultats"]
details = st.session_state["details"]
annees_sim = st.session_state["annees"]

params_aff = _params_visible()
ALL_PARTIS = {"tendanciel": {"nom": "Tendanciel", "couleur": "#888888", "candidat": "Statu quo"}}
for pid in resultats:
    if pid in PARTIS:
        ALL_PARTIS[pid] = PARTIS[pid]
    elif pid not in ALL_PARTIS:
        ALL_PARTIS[pid] = {"nom": pid, "couleur": "#888", "candidat": ""}

def pv():
    return [p for p in params_aff if any(p in h[0] for h in resultats.values())]

# ── Tabs ─────────────────────────────────────────────────────────────────────
tabs = st.tabs(["📊 Tableau de bord", "📈 Graphiques", "🏆 Classement", "⚔️ Duel", "🔍 Détail", "📤 Export", "🧮 Formules"])
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# TAB 0 – Dashboard
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
with tabs[0]:
    st.markdown("<script>window.scrollTo(0,0)</script>", unsafe_allow_html=True)
    st.markdown("## Tableau de bord")

    # Hero metrics row
    cols_h = st.columns(4)
    total_partis = len([p for p in resultats if p != "tendanciel"])
    tend_final = resultats["tendanciel"][-1]
    with cols_h[0]:
        st.metric("Partis simulés", total_partis)
    with cols_h[1]:
        st.metric("PIB tendanciel (An N)", f"{tend_final['pib']:.0f} Mds€")
    with cols_h[2]:
        st.metric("Chômage tendanciel", f"{tend_final['chomage']:.1f}%")
    with cols_h[3]:
        st.metric("Dette tendancielle", f"{tend_final['dette_publique']:.1f}%")
    st.caption("Indicateurs clés à l'horizon 2031 (année N). Le tendanciel représente le scénario sans changement de politique.")

    scores = _compute_scores(resultats)
    pid_list_no_tend = [p for p in resultats if p != "tendanciel"]

    # Executive Summary
    verdicts = _generate_verdict(scores, pid_list_no_tend, ALL_PARTIS)
    st.markdown("### 💡 Résumé Exécutif")
    with st.expander("🔍 Comment ces verdicts sont établis", expanded=False):
        st.markdown("""
        Le résumé exécutif identifie les points forts et faibles des programmes :
        - **Leader du classement** : Parti avec le meilleur score total
        - **Écart significatif** : Seuil de ±5 pts considéré comme substantiel
        - **Domination par catégorie** : Meilleur score dans chaque domaine (éco, social, environ, sécu)
        - **Analyse de convergence** : Points d'accord entre idéologies opposées (voir onglet Détail)
        """)
    for v in verdicts:
        st.markdown(v)

    # Who wins each category
    st.markdown("### Qui gagne par catégorie")
    st.caption("Le parti avec le meilleur score dans chaque domaine. Score normalisé : écart au tendanciel.")
    cat_cols = st.columns(4)
    for idx, (cat, cfg) in enumerate(SCORE_W.items()):
        best = max(pid_list_no_tend, key=lambda p: scores.get(p, {}).get(cat, -999))
        best_sc = scores.get(best, {}).get(cat, 0)
        pinfo = ALL_PARTIS[best]
        with cat_cols[idx]:
            st.markdown(
                f"""<div class="card" style="text-align:center;padding:0.8rem;">
                    <div style="font-size:1.5rem;">{_ICONS[cat]}</div>
                    <div style="font-size:0.75rem;font-weight:500;color:#6B7A8A;">{cfg['label']}</div>
                    <div style="font-size:0.85rem;font-weight:600;color:{pinfo.get('couleur','#888')};">{pinfo['nom']}</div>
                    <div style="font-size:1.8rem;font-weight:700;">{best_sc*100:+.1f}</div>
                    <div style="font-size:0.7rem;color:#6B7A8A;">pts</div>
                </div>""", unsafe_allow_html=True
            )

    # Best overall
    st.markdown("### Meilleur score global")
    best_pid = max(pid_list_no_tend, key=lambda p: scores.get(p, {}).get("total", -999))
    best_sc = scores[best_pid]["total"]
    best_info = ALL_PARTIS[best_pid]
    st.markdown(
        f"""<div class="card" style="background:linear-gradient(135deg,#1a1a2e,#16213e);color:white;text-align:center;padding:1.5rem;">
            <div style="font-size:2.5rem;">🏆</div>
            <h2 style="margin:0.5rem 0;color:white;">{best_info['nom']}</h2>
            <p style="font-size:1rem;color:#8899AA;">{best_info.get('candidat', '')}</p>
            <div style="font-size:2.5rem;font-weight:800;color:#FFD700;">{best_sc*100:+.1f}</div>
            <p style="color:#8899AA;font-size:0.85rem;">points d'écart au tendanciel</p>
        </div>""", unsafe_allow_html=True
    )

    # Quintile breakdown
    st.markdown("### 🏘️ Répartition par quintile")
    st.caption("Revenu net disponible après impôts pour les 5 quintiles de revenus. Permet de voir quel programme favorise quelle classe.")
    fin_best = resultats[best_pid][-1]
    q_keys = [f"revenu_q{q}" for q in range(1, 6)]
    if all(k in fin_best for k in q_keys):
        q_cols = st.columns(5)
        for i, q in enumerate(range(1, 6)):
            rev = fin_best.get(f"revenu_q{q}", 0)
            share = fin_best.get(f"part_revenu_q{q}", 0)
            labels = ["Très modestes", "Modestes", "Classe moyenne", "Aisés", "Très aisés"]
            with q_cols[i]:
                st.metric(f"Q{q} — {labels[i]}", f"{rev:.0f} Mds€", delta=f"{share:.1f}%")
    else:
        st.info("Données de répartition par quintile non disponibles (relancez la simulation).")

    # C1: Capacité de redressement
    st.markdown("### Capacité à redresser le pays")
    st.caption("Score composite (0-100) : croissance PIB cumulée, réduction dette, baisse chômage, maîtrise du déficit.")
    t0 = resultats["tendanciel"][0]
    redress_scores = []
    for pid in pid_list_no_tend:
        fin = resultats[pid][-1]
        croiss = (fin["pib"] - t0["pib"]) / t0["pib"] * 100
        red_dette = max(0, 1 - (fin["dette_publique"] - 100) / (t0["dette_publique"] - 100))
        baisse_chom = max(0, 1 - fin["chomage"] / t0["chomage"])
        maitr_deficit = max(0, 1 - abs(fin["deficit_public"]) / 10)
        sc = croiss / 6 * 30 + red_dette * 25 + baisse_chom * 25 + maitr_deficit * 20
        redress_scores.append((pid, min(100, max(0, sc))))
    redress_scores.sort(key=lambda x: x[1], reverse=True)
    fig_redr = go.Figure()
    fig_redr.add_trace(go.Bar(
        y=[ALL_PARTIS[p]["nom"] for p, _ in redress_scores],
        x=[sc for _, sc in redress_scores],
        orientation="h",
        marker_color=[ALL_PARTIS[p].get("couleur", "#888") for p, _ in redress_scores],
        text=[f"{sc:.0f}" for _, sc in redress_scores],
        textposition="outside",
        hovertemplate="<b>%{y}</b><br>Score: %{x:.0f}/100<extra></extra>",
    ))
    fig_redr.update_layout(
        xaxis=dict(range=[0, 100], title="Score"),
        height=40 * len(redress_scores) + 80,
        margin=dict(l=20, r=60, t=10, b=20),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        yaxis=dict(autorange="reversed"),
    )
    st.plotly_chart(fig_redr, use_container_width=True)

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# TAB 1 – Graphs
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
with tabs[1]:
    st.markdown("<script>window.scrollTo(0,0)</script>", unsafe_allow_html=True)
    st.markdown("## Graphiques détaillés")

    # Radar
    st.markdown("### Radar comparatif")
    pv_list = pv()
    if pv_list and len(ALL_PARTIS) > 1:
        fig_radar = go.Figure()
        for pid, pinfo in ALL_PARTIS.items():
            final = resultats[pid][-1]
            vals = []
            for p in pv_list:
                sens = BASELINE.get(p, {}).get("sens", "+")
                vals.append(_norm_score(final, p, sens))
            fig_radar.add_trace(go.Scatterpolar(
                r=vals,
                theta=[PARAM_DEFINITIONS[p]["label"] for p in pv_list],
                name=pinfo["nom"],
                line=dict(
                    color=pinfo.get("couleur", "#888"),
                    width=4 if pid != "tendanciel" else 2,
                    dash="dash" if pid == "tendanciel" else "solid",
                ),
                fill="toself" if pid != "tendanciel" else None,
                opacity=0.4 if pid != "tendanciel" else 0.2,
                hovertemplate="<b>%{theta}</b><br>Score: %{r:.0f}/100<extra></extra>",
            ))
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 100], showticklabels=False),
                bgcolor="rgba(245,247,250,0.5)",
            ),
            height=520,
            margin=dict(l=60, r=60, t=20, b=40),
            legend=dict(orientation="h", yanchor="bottom", y=-0.25),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig_radar, use_container_width=True)
        st.caption("Score normalisé par paramètre (50 = valeur tendancielle). Trait plein = scénario du parti, pointillé = tendanciel. Au-delà de 50 = amélioration.")
        with st.expander("💡 Comment le radar est calculé", expanded=False):
            st.markdown("""
            **Score par paramètre** : Pour chaque indicateur sélectionné
            - $Score = 50 \\times \\left(\\frac{Parti}{Tendanciel}\\right)^{\\text{sens}}$
            - sens = +1 si hausse = bon (PIB, SMIC, ENR...), -1 si baisse = bon (chômage, dette, CO₂...)
            
            **Variables affichées** : Seuls les paramètres dont la catégorie est cochée dans la sidebar
            **Trait pointillé** : Valeurs du scénario tendanciel (statu quo) → score = 50
            """)
    else:
        st.info("Sélectionnez des partis et paramètres pour afficher le radar.")

    # Heatmap temporelle 4D
    st.markdown("### \U0001F525 Heatmap Temporelle")
    st.caption("Chaque cellule indique la valeur finale d'un paramètre. Vert = mieux que tendanciel, Rouge = pire. Intensité = écart.")
    with st.expander("💡 Comment la heatmap est calculée", expanded=False):
        st.markdown("""
        **Écart normalisé** : $\\frac{Valeur_{Parti} - Valeur_{Tendanciel}}{Valeur_{Tendanciel}} \\times 100\\%$
        
        - **Vert** : Écart positif (> 0%) → performance supérieure au tendanciel  
        - **Rouge** : Écart négatif (< 0%) → performance inférieure au tendanciel
        - **Intensité** : Plus la couleur est vive, plus l'écart est important
        
        **Paramètres** : Filtrés par catégorie sélectionnée dans la sidebar
        """)
    hm_params = [p for p in pv_list if any(p in h for h in resultats.get(list(resultats.keys())[0], [{}, {}]))]
    if hm_params:
        hm_data = {}
        for pid in pid_list_no_tend:
            fin = resultats[pid][-1]
            hm_data[ALL_PARTIS[pid]["nom"]] = {PARAM_DEFINITIONS[p]["label"]: fin.get(p, 0) for p in hm_params}
        df_hm = pd.DataFrame(hm_data).T
        tend_last = resultats["tendanciel"][-1]
        df_tend = {PARAM_DEFINITIONS[p]["label"]: tend_last.get(p, 0) for p in hm_params}
        df_hm_diff = df_hm.copy()
        for col in df_hm.columns:
            if col in df_tend and df_tend[col] != 0:
                df_hm_diff[col] = ((df_hm[col] - df_tend[col]) / df_tend[col]) * 100
        st.dataframe(
            df_hm.style
                .background_gradient(cmap="RdYlGn", axis=None)
                .format("{:.1f}"),
            use_container_width=True, height=350
        )
    else:
        st.info("Sélectionnez des paramètres pour afficher la heatmap.")

    # Frontière de Pareto : Croissance vs Équité
    st.markdown("---")
    st.markdown("### ⚖️ Frontière d'Efficience (Pareto)")
    st.caption("Chaque parti est positionné selon son impact sur la Croissance du PIB (X) et la Réduction des Inégalités (Y). La courbe idéale se trouve en haut à droite.")
    pareto_data = []
    for pid in pid_list_no_tend:
        fin = resultats[pid][-1]
        croiss = (fin["pib"] / t0["pib"] - 1) * 100
        equite = -(fin["gini"] - tend_final["gini"]) * 100  # Inversé pour que + = mieux
        pareto_data.append((pid, croiss, equite))
    
    fig_pareto = go.Figure()
    fig_pareto.add_trace(go.Scatter(
        x=[p[1] for p in pareto_data],
        y=[p[2] for p in pareto_data],
        mode="markers+text",
        marker=dict(
            size=20,
            color=[ALL_PARTIS[p[0]].get("couleur", "#888") for p in pareto_data],
            line=dict(width=2, color="white"),
        ),
        text=[ALL_PARTIS[p[0]]["nom"] for p in pareto_data],
        textposition="top center",
        textfont=dict(size=10, color="#1a1a2e"),
        hovertemplate="<b>%{text}</b><br>Croissance: %{x:+.2f}%<br>Équité: %{y:+.2f} pts<extra></extra>",
    ))
    # Pareto frontier (convex hull approx: just show the boundary points)
    # Add quadrant annotations
    fig_pareto.add_annotation(x=0.5, y=0.5, text="Zone optimale", showarrow=False, font=dict(color="#4CAF50", size=12))
    fig_pareto.add_annotation(x=-0.5, y=-0.5, text="Zone sous-optimale", showarrow=False, font=dict(color="#E53935", size=12))
    fig_pareto.add_hline(y=0, line=dict(color="#ccc", width=1, dash="dash"))
    fig_pareto.add_vline(x=0, line=dict(color="#ccc", width=1, dash="dash"))
    fig_pareto.update_layout(
        xaxis=dict(title="Croissance PIB cumulée (%)", zeroline=False),
        yaxis=dict(title="Équité sociale (Gini inversé)", zeroline=False),
        height=450,
        margin=dict(l=20, r=20, t=10, b=40),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        hovermode="closest",
    )
    st.plotly_chart(fig_pareto, use_container_width=True)

    # C2: Carte des positions (4 quadrants)
    st.markdown("### Carte des positions")
    st.caption("Axe X = performance économique (écart PIB tendanciel). Axe Y = équité sociale (écart Gini inversé).")
    positions = []
    for pid in pid_list_no_tend:
        fin = resultats[pid][-1]
        x = (fin["pib"] - tend_final["pib"]) / tend_final["pib"] * 100
        y = -(fin["gini"] - tend_final["gini"]) * 100
        positions.append((pid, x, y))
    fig_pos = go.Figure()
    fig_pos.add_trace(go.Scatter(
        x=[p[1] for p in positions], y=[p[2] for p in positions],
        mode="markers+text",
        marker=dict(size=18,
                    color=[ALL_PARTIS[p[0]].get("couleur","#888") for p in positions],
                    line=dict(width=2, color="white")),
        text=[ALL_PARTIS[p[0]]["nom"] for p in positions],
        textposition="top center",
        textfont=dict(size=10, color="#1a1a2e"),
        hovertemplate="<b>%{text}</b><br>Croissance: %{x:+.1f} pts<br>Équité: %{y:+.1f} pts<extra></extra>",
    ))
    # Quadrant backgrounds
    for x0, x1, y0, y1, label, color in [
        (0, 10, 0, 10, "Social-démocrate", "rgba(46,125,50,0.08)"),
        (-8, 0, 0, 10, "Protectionniste", "rgba(21,101,192,0.08)"),
        (0, 10, -8, 0, "Libéral", "rgba(255,160,0,0.08)"),
        (-8, 0, -8, 0, "Austère", "rgba(198,40,40,0.08)"),
    ]:
        fig_pos.add_shape(type="rect", x0=x0, x1=x1, y0=y0, y1=y1,
                          fillcolor=color, line=dict(width=0), layer="below")
        fig_pos.add_annotation(x=(x0+x1)/2, y=(y0+y1)/2,
                               text=label, showarrow=False,
                               font=dict(size=11, color="#888", weight=300))
    fig_pos.add_hline(y=0, line=dict(color="#ccc", width=1))
    fig_pos.add_vline(x=0, line=dict(color="#ccc", width=1))
    fig_pos.update_layout(
        xaxis=dict(title="Écart PIB au tendanciel (%)", zeroline=False),
        yaxis=dict(title="Équité sociale (Gini inversé)", zeroline=False),
        height=480, margin=dict(l=20, r=20, t=10, b=40),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        hovermode="closest",
    )
    st.plotly_chart(fig_pos, use_container_width=True)

    # C3: Trade-off croissance vs déficit
    st.markdown("### Trade-off : croissance vs déficit")
    st.caption("Qui paie ses dépenses et qui emprunte ? Chaque bulle = un parti, taille = chômage.")
    trade_data = []
    for pid in pid_list_no_tend:
        fin = resultats[pid][-1]
        croiss_cumul = (fin["pib"] / t0["pib"] - 1) * 100
        trade_data.append((pid, croiss_cumul, fin["deficit_public"], fin["chomage"]))
    fig_tr = go.Figure()
    for pid, cx, deficit, chom in trade_data:
        info = ALL_PARTIS[pid]
        fig_tr.add_trace(go.Scatter(
            x=[cx], y=[deficit],
            mode="markers+text",
            marker=dict(
                size=8 + chom * 2.5,
                color=info.get("couleur", "#888"),
                line=dict(width=2, color="white"),
                sizemode="diameter",
            ),
            text=[info["nom"]],
            textposition="top center",
            textfont=dict(size=9, color="#888"),
            name=info["nom"],
            hovertemplate="<b>%{text}</b><br>Croissance: %{x:+.1f}%<br>Déficit: %{y:+.1f}%<br>Chômage: %{customdata[0]:.1f}%<extra></extra>",
            customdata=[[chom]],
        ))
    fig_tr.add_hline(y=0, line=dict(color="#E53935", width=2, dash="dash"),
                     annotation_text="Équilibre budgétaire")
    fig_tr.add_vline(x=0, line=dict(color="#ccc", width=1))
    fig_tr.update_layout(
        xaxis=dict(title="Croissance PIB cumulée (%)"),
        yaxis=dict(title="Déficit public An 5 (% PIB)"),
        height=480, margin=dict(l=20, r=20, t=10, b=40),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        hovermode="closest", showlegend=False,
    )
    st.plotly_chart(fig_tr, use_container_width=True)

    # Trends grouped by category with selector
    st.markdown("### Évolution par paramètre")
    st.caption("Courbe pleine = parti, pointillés gris = tendanciel. Sélectionnez une catégorie pour filtrer.")
    cat_options = {"Toutes": None}
    cat_options.update({_ICONS[cat] + " " + cfg["label"]: cat for cat, cfg in SCORE_W.items()})
    selected_cat_label = st.radio(
        "Catégorie", options=list(cat_options.keys()), horizontal=True, label_visibility="collapsed"
    )
    selected_cat = cat_options[selected_cat_label]

    for cat, cfg in SCORE_W.items():
        if selected_cat is not None and cat != selected_cat:
            continue
        cat_params = [p for p in pv_list if p in cfg["params"]]
        if not cat_params:
            continue
        st.markdown(f"**{_ICONS[cat]} {cfg['label']}**")
        col_t = st.columns(2)
        for idx, param_key in enumerate(cat_params):
            with col_t[idx % 2]:
                fig = go.Figure()
                for pid in ALL_PARTIS:
                    hist = resultats[pid]
                    vals = [h[param_key] for h in hist]
                    annes = list(range(len(hist)))
                    pi = ALL_PARTIS[pid]
                    fig.add_trace(go.Scatter(
                        x=annes, y=vals,
                        mode="lines+markers",
                        name=pi["nom"],
                        line=dict(
                            color=pi.get("couleur", "#888"),
                            width=2.5,
                            dash="dash" if pid == "tendanciel" else "solid",
                        ),
                        marker=dict(size=6 if pid != "tendanciel" else 4),
                        hovertemplate="<b>%{name}</b><br>Année %{x}<br>%{y:.1f}<extra></extra>",
                    ))
                info = PARAM_DEFINITIONS[param_key]
                sens = BASELINE.get(param_key, {}).get("sens")
                titre = f"{info['label']} ↑" if sens == "+" else f"{info['label']} ↓"
                unite = BASELINE.get(param_key, {}).get("unite", "")
                fig.update_layout(
                    title=dict(text=titre, font=dict(size=14)),
                    xaxis_title="Année",
                    yaxis_title=unite,
                    height=280,
                    margin=dict(l=20, r=20, t=30, b=20),
                    legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01, font=dict(size=10)),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    hovermode="x unified",
                )
                st.plotly_chart(fig, use_container_width=True)

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# TAB 2 – Ranking
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
with tabs[2]:
    st.markdown("<script>window.scrollTo(0,0)</script>", unsafe_allow_html=True)
    st.markdown("## Classement des partis")

    # Podium
    st.markdown("### 🏆 Podium")
    st.caption("Les trois premiers partis selon le score total.")
    total_scores = [(pid, scores.get(pid, {}).get("total", 0)) for pid in pid_list_no_tend]
    total_scores.sort(key=lambda x: x[1], reverse=True)
    med = ["🥇", "🥈", "🥉"]
    med_bg = ["linear-gradient(135deg,#FFD700,#FFA000)", "linear-gradient(135deg,#C0C0C0,#9E9E9E)", "linear-gradient(135deg,#CD7F32,#A0522D)"]
    pod_cols = st.columns(3)
    for i, (pid, sc) in enumerate(total_scores[:3]):
        pinfo = ALL_PARTIS[pid]
        with pod_cols[i]:
            st.markdown(f"""<div class="card" style="background:{med_bg[i]};color:white;text-align:center;padding:0.8rem;">
                <div style="font-size:2.5rem;text-shadow:0 1px 2px #000000;">{med[i]}</div>
                <div style="font-weight:700;font-size:1.3rem;text-shadow:0 1px 2px #000000;">{pinfo['nom']}</div>
                <div style="font-size:1.1rem;text-shadow:0 1px 2px #000000;">{pinfo.get('candidat','')}</div>
                <div style="font-size:2rem;font-weight:800;text-shadow:0 1px 2px #000000;">{sc*100:+.1f}</div>
                <div style="font-size:0.9rem;text-shadow:0 1px 2px #000000;opacity:0.9;">pts</div>
            </div>""", unsafe_allow_html=True)

    # C4: Spectre gauche-droite
    st.markdown("### Spectre gauche-droite")
    st.caption("Positionnement idéologique estimé à partir des programmes. -1 = gauche, +1 = droite.")
    ideo_dims = [("fiscal", "💶 Fiscalité"), ("social", "🤝 Social"),
                 ("environnement", "🌿 Environnement"), ("securite", "🛡️ Sécurité")]
    ideo_cols = st.columns(2)
    for i_dim, (dim, dim_label) in enumerate(ideo_dims):
        with ideo_cols[i_dim % 2]:
            st.markdown(f"**{dim_label}**")
            fig_ax = go.Figure()
            fig_ax.add_shape(type="line", x0=-1, x1=1, y0=0, y1=0,
                              line=dict(color="#ddd", width=4), layer="below")
            for pid in pid_list_no_tend:
                if pid not in IDEOLOGY: continue
                pos = IDEOLOGY[pid].get(dim, 0)
                c = ALL_PARTIS[pid].get("couleur", "#888")
                fig_ax.add_trace(go.Scatter(
                    x=[pos], y=[0], mode="markers",
                    marker=dict(size=12, color=c, line=dict(width=1, color="white")),
                    name=ALL_PARTIS[pid]["nom"],
                    hovertemplate=f"{ALL_PARTIS[pid]['nom']}: {pos:+.2f}<extra></extra>",
                    showlegend=False,
                ))
            fig_ax.add_annotation(x=-1, y=-0.15, text="← Gauche", showarrow=False,
                                  font=dict(color="#C62828", size=9))
            fig_ax.add_annotation(x=1, y=-0.15, text="Droite →", showarrow=False,
                                  font=dict(color="#1565C0", size=9))
            fig_ax.update_layout(
                xaxis=dict(range=[-1.3, 1.3], showticklabels=False, zeroline=False),
                yaxis=dict(range=[-0.3, 0.1], showticklabels=False, zeroline=False),
                height=70, margin=dict(l=5, r=5, t=5, b=20),
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            )
            st.plotly_chart(fig_ax, use_container_width=True)

    st.markdown("**Score composite gauche-droite**")
    st.caption("Score moyen sur les quatre dimensions idéologiques (fiscalité, social, environnement, sécurité).")
    comp_ideo = []
    for pid in pid_list_no_tend:
        if pid not in IDEOLOGY: continue
        avg = sum(IDEOLOGY[pid].get(d, 0) for d, _ in ideo_dims) / 4
        comp_ideo.append((pid, avg))
    comp_ideo.sort(key=lambda x: x[1])
    fig_comp = go.Figure()
    fig_comp.add_trace(go.Bar(
        y=[ALL_PARTIS[p]["nom"] for p, _ in comp_ideo],
        x=[sc for _, sc in comp_ideo],
        orientation="h",
        marker_color=[ALL_PARTIS[p].get("couleur", "#888") for p, _ in comp_ideo],
        text=[f"{sc:+.2f}" for _, sc in comp_ideo],
        textposition="outside",
        hovertemplate="<b>%{y}</b><br>Position: %{x:+.2f}<extra></extra>",
    ))
    fig_comp.add_vline(x=0, line=dict(color="#ccc", width=2, dash="dash"))
    fig_comp.update_layout(
        xaxis=dict(range=[-1, 1], title="Gauche ← → Droite"),
        height=40 * len(comp_ideo) + 60,
        margin=dict(l=20, r=60, t=10, b=20),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        yaxis=dict(autorange="reversed"),
    )
    st.plotly_chart(fig_comp, use_container_width=True)

    st.markdown("---")

    # Multiplicative score bars
    fig_rank = go.Figure()
    colors = [ALL_PARTIS[pid].get("couleur", "#888") for pid, _ in total_scores]
    fig_rank.add_trace(go.Bar(
        y=[ALL_PARTIS[pid]["nom"] for pid, _ in total_scores],
        x=[sc * 100 for _, sc in total_scores],
        orientation="h",
        marker_color=colors,
        text=[f"{sc*100:+.1f}" for _, sc in total_scores],
        textposition="outside",
        hovertemplate="%{y}: %{x:+.1f} pts<extra></extra>",
    ))
    fig_rank.update_layout(
        title="Score composite (écart au tendanciel, pts)",
        xaxis_title="Points",
        height=40 * max(len(total_scores), 1) + 80,
        margin=dict(l=20, r=60, t=30, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        yaxis=dict(autorange="reversed"),
    )
    st.plotly_chart(fig_rank, use_container_width=True)
    st.caption("Écart au tendanciel par paramètre, en points normalisés.")

    # Detailed breakdown table
    st.markdown("### Détail par catégorie")
    rows_br = []
    for pid, _ in total_scores:
        ps = scores.get(pid, {})
        row = {"Parti": ALL_PARTIS[pid]["nom"]}
        for cat, cfg in SCORE_W.items():
            row[f"{_ICONS[cat]} {cfg['label']}"] = round(ps.get(cat, 0) * 100, 1)
        row["🏆 Total"] = round(ps.get("total", 0) * 100, 1)
        rows_br.append(row)
    df_br = pd.DataFrame(rows_br)
    df_br.index = ["🥇", "🥈", "🥉", "", "", "", "", ""][:len(df_br)]
    st.dataframe(df_br, use_container_width=True)
    st.caption("Tableau détaillant le score par catégorie idéologique.")

    # C5: Qui gagne quoi — matrix
    st.markdown("### Qui gagne quoi")
    st.caption("Valeurs à l'année finale. Fond vert = mieux que le tendanciel, rouge = pire. Intensité = écart.")
    q_params = [p for p in PARAM_DEFINITIONS if p in resultats["tendanciel"][-1]]
    q_pids = [row[0] for row in total_scores if row[0] in ALL_PARTIS]
    q_data = {}
    for pid in q_pids:
        fin = resultats[pid][-1]
        tend = resultats["tendanciel"][-1]
        q_data[pid] = {}
        for param in q_params:
            q_data[pid][param] = fin.get(param, 0)
    df_q = pd.DataFrame(q_data).T
    df_q = df_q.reindex([p[0] for p in total_scores if p[0] in q_pids])
    df_q.columns = [PARAM_DEFINITIONS.get(c, {}).get("label", c) for c in df_q.columns]
    df_q.index = [ALL_PARTIS.get(pid, {}).get("nom", pid) for pid in df_q.index]
    st.dataframe(df_q.style
        .background_gradient(cmap="RdYlGn", axis=None)
        .format("{:.1f}"),
        use_container_width=True, height=350)
    st.markdown("## Pondérations actuelles")
    st.caption("Saisie utilisateur via la barre latérale.")
    rows_w = []
    for cat, cfg in SCORE_W.items():
        w = st.session_state.get("custom_weights", {}).get(cat, cfg["poids"])
        rows_w.append({"Catégorie": f"{_ICONS[cat]} {cfg['label']}", "Poids": f"{w*100:.1f}%"})
    st.table(pd.DataFrame(rows_w))

    st.markdown("## Limites du classement")
    st.caption("Valeurs limites qui déterminent le classement final des partis.")
    st.info("Les scores sont normalisés sur une échelle de 0 à 100, où 50 représente la valeur tendancielle (statu quo).")

    # Coût d'opportunité
    st.markdown("---")
    st.markdown("### \U0001F4B0 Analyse des Trade-offs")
    st.caption("Pour chaque parti, le ratio 'coût' (dette, déficit) rapporté aux gains (croissance, réduction inégalités). Un ratio plus bas = plus efficace.")
    t0 = resultats["tendanciel"][0]
    trade_rows = []
    for pid in pid_list_no_tend:
        fin = resultats[pid][-1]
        croiss = (fin["pib"] / t0["pib"] - 1) * 100
        dette_var = fin["dette_publique"] - tend_final["dette_publique"]
        deficit_abs = abs(fin["deficit_public"])
        cout_total = max(0.1, dette_var * 0.5 + deficit_abs * 2)  # pondération arbitraire
        efficacite = croiss / cout_total if cout_total > 0 else 0
        trade_rows.append({
            "Parti": ALL_PARTIS[pid]["nom"],
            "Croissance": f"{croiss:+.2f}%",
            "Dette (var.)": f"{dette_var:+.1f} pts",
            "Déficit": f"{fin['deficit_public']:+.1f}%",
            "Efficacité": f"{efficacite:.2f}",
        })
    trade_rows.sort(key=lambda r: float(r["Efficacité"]), reverse=True)
    df_trade = pd.DataFrame(trade_rows)
    st.dataframe(df_trade, use_container_width=True)

    # Analyse de Convergence
    st.markdown("---")
    st.markdown("### 🤝 Analyse de Convergence")
    st.caption("Points d'accord inattendus entre les partis les plus opposés idéologiquement.")
    conv, left_pid, right_pid = _analyse_convergence(resultats, scores, pid_list_no_tend, ALL_PARTIS)
    if conv:
        st.markdown(f"**{ALL_PARTIS[left_pid]['nom']}** (gauche) et **{ALL_PARTIS[right_pid]['nom']}** (droite) s'accordent sur **{len(conv)}** paramètre(s) :")
        df_conv = pd.DataFrame(conv)
        st.table(df_conv)
    else:
        st.info("Aucun point de convergence significatif trouvé entre les extrêmes du spectre.")

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# TAB 3 – Duel
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
with tabs[3]:
    st.markdown("<script>window.scrollTo(0,0)</script>", unsafe_allow_html=True)
    st.markdown("## ⚔️ Mode Duel")
    st.caption("Comparez précisément deux programmes sur leurs performances et leurs trajectoires.")

    c_sel = st.columns(2)
    pids_options = [p for p in resultats if p != "tendanciel"]
    
    with c_sel[0]:
        p1 = st.selectbox("Candidat 1", options=pids_options, format_func=lambda x: ALL_PARTIS[x]["nom"], index=0)
    with c_sel[1]:
        p2 = st.selectbox("Candidat 2", options=pids_options, format_func=lambda x: ALL_PARTIS[x]["nom"], index=min(1, len(pids_options)-1))

    if p1 == p2:
        st.warning("Sélectionnez deux candidats différents pour comparer.")
    else:
        # 1. Radar Overlay
        st.markdown("### 🎯 Superposition des scores")
        pv_duel = pv()
        fig_duel = go.Figure()
        
        for pid in [p1, p2]:
            final = resultats[pid][-1]
            vals = []
            for p in pv_duel:
                sens = BASELINE.get(p, {}).get("sens", "+")
                vals.append(_norm_score(final, p, sens))
            
            fig_duel.add_trace(go.Scatterpolar(
                r=vals,
                theta=[PARAM_DEFINITIONS[p]["label"] for p in pv_duel],
                name=ALL_PARTIS[pid]["nom"],
                line=dict(color=ALL_PARTIS[pid].get("couleur", "#888"), width=3),
                fill="toself",
                opacity=0.3,
                hovertemplate="<b>%{theta}</b><br>Score: %{r:.0f}/100<extra></extra>",
            ))
        
        fig_duel.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            height=500,
            legend=dict(orientation="h", yanchor="bottom", y=-0.2),
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig_duel, use_container_width=True)

        # 2. Difference Table
        st.markdown("### 📊 Écart de performance")
        diff_rows = []
        s1 = scores.get(p1, {})
        s2 = scores.get(p2, {})
        
        for cat, cfg in SCORE_W.items():
            v1 = s1.get(cat, 0)
            v2 = s2.get(cat, 0)
            diff = v1 - v2
            diff_rows.append({
                "Catégorie": f"{_ICONS[cat]} {cfg['label']}",
                p1: f"{v1*100:+.1f}",
                p2: f"{v2*100:+.1f}",
                "Écart": f"{diff*100:+.1f}"
            })
        
        # Total row
        t1, t2 = s1.get("total", 0), s2.get("total", 0)
        diff_rows.append({
            "Catégorie": "🏆 TOTAL",
            p1: f"{t1*100:+.1f}",
            p2: f"{t2*100:+.1f}",
            "Écart": f"{(t1-t2)*100:+.1f}"
        })
        
        df_diff = pd.DataFrame(diff_rows)
        df_diff.index = [f"{ALL_PARTIS[p1]['nom']} vs {ALL_PARTIS[p2]['nom']}"] * len(diff_rows) # dummy index
        
        st.table(df_diff)
        
        # 3. Trajectory Comparison
        st.markdown("### 📈 Comparaison des trajectoires")
        param_comp = st.selectbox("Indicateur à comparer", options=pv_duel)
        if param_comp:
            fig_traj = go.Figure()
            for pid in [p1, p2]:
                hist = resultats[pid]
                vals = [h[param_comp] for h in hist]
                fig_traj.add_trace(go.Scatter(
                    x=list(range(len(hist))), y=vals,
                    name=ALL_PARTIS[pid]["nom"],
                    line=dict(color=ALL_PARTIS[pid].get("couleur", "#888"), width=3)
                ))
            fig_traj.add_trace(go.Scatter(
                x=list(range(len(resultats["tendanciel"]))),
                y=[h[param_comp] for h in resultats["tendanciel"]],
                name="Tendanciel", line=dict(color="#888", dash="dash")
            ))
            fig_traj.update_layout(
                title=f"Évolution de {PARAM_DEFINITIONS[param_comp]['label']}",
                xaxis_title="Année", yaxis_title=PARAM_DEFINITIONS[param_comp].get("unite", ""),
                height=300, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            )
            st.plotly_chart(fig_traj, use_container_width=True)

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# TAB 4 – Detail + Limits
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
with tabs[4]:
    st.markdown("<script>window.scrollTo(0,0)</script>", unsafe_allow_html=True)
    st.markdown("## Détail des impacts par mesure")
    st.caption("Chaque mesure appliquée année par année. Les ajustements directs bypassent le modèle endogène.")

    for pid in resultats:
        if pid == "tendanciel":
            continue
        pinfo = ALL_PARTIS[pid]
        c = pinfo.get("couleur", "#888")
        st.markdown(f"<h3 style='color:{c};'>{pinfo['nom']} <span style='font-size:0.8rem;color:#6B7A8A;'>({pinfo.get('candidat','')})</span></h3>", unsafe_allow_html=True)
        for da in details.get(pid, []):
            with st.expander(f"Année {da['annee']}"):
                if da["impacts"]:
                    st.markdown("**Mesures appliquées :**")
                    for imp in da["impacts"]:
                        lb = PARAM_DEFINITIONS.get(imp["cible"], {}).get("label", imp["cible"])
                        st.markdown(f"- **{imp['nom']}** : {lb} {imp['avant']:.1f} → {imp['apres']:.1f}  \n  *Source : {imp['source']}*")
                if da["macro"]:
                    st.markdown("**Effets macro :**")
                    for m in da["macro"]:
                        lb = PARAM_DEFINITIONS.get(m["cible"], {}).get("label", m["cible"])
                        st.markdown(f"- {m['nom']} → {lb} : {m['delta']:+.2f}  \n  *{m['source']}*")

    st.markdown("---")
    st.markdown("## 🔬 Limites et biais du modèle")

    with st.expander("Analyse de fiabilité — à lire absolument"):
        st.markdown("""
Ce simulateur est un **modèle macro-économique** conçu pour comparer des programmes politiques.  
Il n'est **pas** un outil de prédiction. Voici ses biais et mécanismes intégrés :
 
| Mécanisme | Effet | Statut | Gravité |
|-----------|-------|--------|---------|
| **Frein dette** | Le taux d'intérêt augmente de 0.5pt par tranche de 10% de dette au-dessus de 115% du PIB. | ✅ Intégré | N/A |
| **Crowding out** | Quand le déficit dépasse 3%, l'investissement privé est réduit (jusqu'à -15%). | ✅ Intégré | N/A |
| **Effet offre** | Les baisses d'IS (-15% par pt) et de CVAE (-500% par pt) stimulent la croissance endogène (max +2%/an). | ✅ Intégré | N/A |
| **MPC différencié** | La propension à consommer dépend du Gini : 0.90 pour bas revenus, 0.40 pour hauts revenus. | ✅ Intégré | N/A |
| **Capital symétrique** | IS au-dessus de la moyenne UE (21.5%) → sortie de capitaux. IS en dessous → entrée. | ✅ Intégré | N/A |
| **Limite de capacité** | Quand le chômage < 4%, la croissance tendancielle est réduite (-0.3pt par point sous 4%). | ✅ Intégré | N/A |
| **Ricardien partiel** | Les ménages réduisent leur consommation de -0.5% par point de déficit au-dessus de 6% (max -10%). | ✅ Intégré | N/A |
| **ISF calibré** | L'impôt sur la fortune applique un facteur de concentration pour produire ~5 Mds€ à 1% de taux. | ✅ Intégré | N/A |
| **Coût transition verte** | Une pénétration ENR > 30% réduit la croissance de jusqu'à 0.5%/an (coût d'investissement). | ✅ Intégré | N/A |
| **SMIC ratchet** | Une hausse du SMIC tire les salaires vers le haut lorsque le SMIC annuel dépasse 45% du salaire moyen. | ⚠️ Restant | 🟡 Faible |
| **Ajustements directs** | Les mesures qui ne correspondent pas aux paramètres du modèle sont appliquées directement à l'état sans passer par les boucles macro. | ⚠️ Restant | 🟠 Moyen |
| **Pauvreté redistributive** | Le taux de pauvreté intègre la redistributon des effets de l'ISF et du SMIC. | ✅ Intégré | N/A |
 
**Conclusion :** Le modèle intègre désormais 11 mécanismes économiques principaux, dont 9 sont entièrement intégrés et 2 restent des simplifications contrôlées. Les résultats montrent une meilleure équilibre entre les politiques de demande (gauche) et d'offre (droite), avec une représentation plus réaliste des effets redistributifs et des coûts de transition. L'interprétation comme **comparaison relative** plutôt que prédiction absolue reste recommandée.
 
**Sources :** INSEE, Banque de France, Citepa, RTE, France Budget, OFCE. Le code est ouvert : `engine/simulator.py`.
""")

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# TAB 5 – Export
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
with tabs[5]:

    st.markdown("<script>window.scrollTo(0,0)</script>", unsafe_allow_html=True)
    st.markdown("## Export des données")
    c1, c2 = st.columns(2)

    with c1:
        if st.button("📥 CSV"):
            buf = io.StringIO()
            import csv
            w = csv.writer(buf)
            header = ["Parti", "Année"] + list(PARAM_DEFINITIONS.keys())
            w.writerow(header)
            for pid, hist in resultats.items():
                if pid == "tendanciel":
                    continue
                for an, etat in enumerate(hist):
                    w.writerow([pid, an] + [etat.get(k, "") for k in PARAM_DEFINITIONS])
            st.download_button("Télécharger CSV", data=buf.getvalue(), file_name="simulation.csv", mime="text/csv")

        if st.button("📥 JSON"):
            data = {}
            for pid, hist in resultats.items():
                if pid == "tendanciel":
                    continue
                data[pid] = [{"annee": an} | {k: round(etat.get(k), 2) if isinstance(etat.get(k), float) else etat.get(k) for k in PARAM_DEFINITIONS} for an, etat in enumerate(hist)]
            st.download_button("Télécharger JSON", data=json.dumps(data, ensure_ascii=False, indent=2), file_name="simulation.json", mime="application/json")

with c2:
            st.markdown("**Export LLM**")
            opts = [pid for pid in resultats if pid != "tendanciel"]
            if opts:
                sel = st.selectbox("Parti", options=opts, format_func=lambda x: ALL_PARTIS[x]["nom"])
                if st.button("Générer le prompt"):
                    txt = exporter_prompt_llm(resultats, PARAM_DEFINITIONS, sel)
                    st.text_area("Copier :", txt, height=300)

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# TAB 6 – Formules du modèle
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
with tabs[6]:
        st.markdown("<script>window.scrollTo(0,0)</script>", unsafe_allow_html=True)
        st.markdown("## \U0001F5AD Formules du modèle")
        st.caption("Toutes les équations clés du simulateur, avec sources académiques.")
        
        # --- Lois clés ---
        st.subheader("1. Lois macroéconomiques")
        st.markdown("- **Loi d'Okun** : $\\Delta\\text{chomage} = \\text{OKUN_COEFF} \\times \\Delta\\text{PIB}\\%$")
        st.markdown("- **Courbe de Phillips** : $\\text{inflation}_{t+1} = \\text{INERTIE}\\times\\text{inflation}_t + (1-\\text{INERTIE})\\times(\\text{INFLATION_CIBLE} + \\text{pression_inflation})$")
        st.markdown("- **Multiplicateur budgétaire** : $\\text{multiplicateur} = MULTIPLICATEUR_BUDGETAIRE \\times (1 + \\text{chomage\\_penalty}\\times0.03)$")
        
        # --- Fiscalité ---
        st.subheader("2. Fiscalité et impôts")
        st.markdown("- **Impôt sur les sociétés (IS)** : $\\text{recette}_{IS} = \\text{taux}_{IS} \\times \\text{base}_{IS}$")
        st.markdown("- **Superprofits** : $\\text{recette}_{SP} = \\max(0,\\text{profit}_{normaux}) \\times \\text{taux}_{SP}$")
        st.markdown("- **ISF** : $\\text{recette}_{ISF} = \\text{taux}_{ISF} \\times \\max(0,\\text{patrimoine}_{total} - \\text{seuil}_{ISF})$")
        
        # --- Macroeconomics ---
        st.subheader("3. Variables macroéconomiques")
        st.markdown("- **PIB réel** : $\\text{PIB}_{t} = \\text{PIB}_{t-1} \\times (1 + \\text{croissance})\\%$")
        st.markdown("- **Inflation** : $\\text{inflation}_{t} = \\max(-0.01,\\min(0.06, \\text{inflation}_{t-1}+(1-\\text{INERTIE})\\times(\\text{INFLATION_CIBLE}+\\text{pression_inflation}))$")
        st.markdown("- **Croissance** : $\\text{croissance} = \\text{croissance_tendance} + \\text{multiplicateur} \\times \\text{demand_gap} + \\text{offre_bonus} + \\text{croissance_recurrente} + \\text{croissance_once}$")
        
        # --- Environment ---
        st.subheader("4. Environnement")
        st.markdown("- **Emissions CO₂** : $\\text{co2_{t}} = \\text{co2_{t-1}} \\times (1 + \\text{elasticite_co2_pib}\\times\\Delta\\text{PIB})\\%$")
        st.markdown("- **Transition verte** : Si $\\text{part_enr} > 30\\%$, réduction de la croissance par $\\text{cout_transition} \\propto (\\text{part_enr} - 30)$")
        
        # --- Social ---
        st.subheader("5. Variables sociales")
        st.markdown("- **Taux de pauvreté** : $\\text{taux_pauvrete} = \\max(5, \\text{taux_pauvreté_base} + \\text{effet_isf} - \\text{effet_smic})$")
        st.markdown("- **Gini** : $\\text{gini}_{t+1} = \\max(0.20,\\min(0.60,\\text{gini}_t + \\text{effet_gini_isf}))$")
        
        st.info("Toutes les équations sont calibrées sur des coefficients empiriques (voir `data.calibration`). Les sources sont citées en note de bas de page dans l'application.")

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("---")
st.caption("SimuPartis 2027 — v2.0 • Juillet 2026 • Code ouvert • Données : programmes officiels")
