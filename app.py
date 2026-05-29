"""
═══════════════════════════════════════════════════════════════
  EXPANDIR FRANQUIAS — Lead Intelligence System
  Versão DEMO · Dados embutidos · Sem arquivos externos
  Para deploy no Streamlit Cloud
═══════════════════════════════════════════════════════════════
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import random

# ─────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Expandir — Lead Intelligence",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
# DESIGN SYSTEM
# ─────────────────────────────────────────────
COLORS = {
    "bg_0": "#050b14", "bg_1": "#0a1626", "bg_2": "#0f1e33", "bg_3": "#162840",
    "border_1": "#1a2d47", "border_2": "#2a4163", "border_3": "#0d9488",
    "text_0": "#f1f5f9", "text_1": "#94a3b8", "text_2": "#64748b", "text_3": "#475569",
    "teal": "#14b8a6", "teal_d": "#0d9488", "teal_l": "#5eead4", "teal_bg": "#042f2e",
    "crimson": "#dc2626", "crimson_l": "#fca5a5", "crimson_bg": "#2a0a0a",
    "amber": "#f59e0b", "amber_l": "#fcd34d", "amber_bg": "#2a1a00",
    "green": "#22c55e", "green_bg": "#0a2a12",
}
FONT_DISPLAY = "Syne"
FONT_BODY    = "Inter"
FONT_MONO    = "JetBrains Mono"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@500;600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap');

*, *::before, *::after {{ font-family: '{FONT_BODY}', sans-serif; -webkit-font-smoothing: antialiased; }}
h1, h2, h3, h4, h5 {{ font-family: '{FONT_DISPLAY}', sans-serif !important; letter-spacing: -0.02em; font-weight: 700; }}
.stApp {{ background: {COLORS["bg_0"]} !important; color: {COLORS["text_0"]}; }}
[data-testid="stSidebar"] {{ background: linear-gradient(180deg, {COLORS["bg_1"]} 0%, {COLORS["bg_0"]} 100%) !important; border-right: 1px solid {COLORS["border_1"]} !important; }}
[data-testid="stSelectbox"] > div > div, [data-testid="stNumberInput"] input {{ background: {COLORS["bg_1"]} !important; border: 1px solid {COLORS["border_1"]} !important; border-radius: 6px !important; color: {COLORS["text_0"]} !important; font-family: '{FONT_BODY}', sans-serif !important; font-size: 0.9rem !important; }}
[data-testid="stSelectbox"] > div > div:focus-within, [data-testid="stNumberInput"] input:focus {{ border-color: {COLORS["teal"]} !important; box-shadow: 0 0 0 3px rgba(20,184,166,0.12) !important; }}
[data-testid="stSelectbox"] svg {{ fill: {COLORS["teal"]} !important; }}
label, .stRadio label {{ color: {COLORS["text_1"]} !important; font-size: 0.78rem !important; font-weight: 500 !important; text-transform: uppercase; letter-spacing: 0.05em; }}
.stRadio > div {{ gap: 4px !important; }}
.stRadio label {{ background: transparent !important; border: 1px solid transparent !important; color: {COLORS["text_1"]} !important; padding: 10px 14px !important; border-radius: 6px !important; transition: all 0.15s ease !important; cursor: pointer !important; width: 100% !important; text-transform: none !important; letter-spacing: 0 !important; font-size: 0.88rem !important; }}
.stRadio label:hover {{ background: {COLORS["bg_1"]} !important; color: {COLORS["text_0"]} !important; }}
.stRadio [role="radiogroup"] label[aria-checked="true"] {{ background: {COLORS["bg_2"]} !important; color: {COLORS["teal"]} !important; border-left: 2px solid {COLORS["teal"]} !important; }}
.stRadio label > div:first-child {{ display: none !important; }}
.stButton > button {{ background: {COLORS["teal"]} !important; color: {COLORS["bg_0"]} !important; font-family: '{FONT_BODY}', sans-serif !important; font-weight: 600 !important; font-size: 0.9rem !important; border: none !important; border-radius: 6px !important; padding: 12px 24px !important; letter-spacing: 0.02em !important; transition: all 0.15s ease !important; }}
.stButton > button:hover {{ background: {COLORS["teal_l"]} !important; transform: translateY(-1px); box-shadow: 0 6px 16px rgba(20,184,166,0.25) !important; }}
[data-testid="metric-container"] {{ background: {COLORS["bg_1"]}; border: 1px solid {COLORS["border_1"]}; border-radius: 8px; padding: 16px 20px; }}
.stDataFrame {{ border: 1px solid {COLORS["border_1"]}; border-radius: 8px; overflow: hidden; }}
::-webkit-scrollbar {{ width: 6px; height: 6px; }} ::-webkit-scrollbar-track {{ background: {COLORS["bg_0"]}; }} ::-webkit-scrollbar-thumb {{ background: {COLORS["border_2"]}; border-radius: 3px; }}
hr {{ border-color: {COLORS["border_1"]} !important; margin: 1.5rem 0 !important; }}
#MainMenu {{ visibility: hidden; }} footer {{ visibility: hidden; }} [data-testid="stHeader"] {{ background: transparent; }}

.page-header {{ padding: 0 0 24px 0; border-bottom: 1px solid {COLORS["border_1"]}; margin-bottom: 28px; }}
.page-eyebrow {{ font-family: '{FONT_MONO}', monospace; font-size: 0.7rem; color: {COLORS["teal"]}; letter-spacing: 0.18em; text-transform: uppercase; margin-bottom: 8px; font-weight: 500; }}
.page-title {{ font-family: '{FONT_DISPLAY}', sans-serif; font-size: 2rem; font-weight: 700; color: {COLORS["text_0"]}; letter-spacing: -0.025em; line-height: 1.15; margin: 0 0 6px 0; }}
.page-sub {{ color: {COLORS["text_1"]}; font-size: 0.95rem; line-height: 1.5; }}
.section-label {{ font-family: '{FONT_MONO}', monospace; font-size: 0.68rem; color: {COLORS["text_2"]}; letter-spacing: 0.16em; text-transform: uppercase; margin-bottom: 14px; padding-bottom: 8px; border-bottom: 1px solid {COLORS["border_1"]}; font-weight: 500; }}
.kpi-grid {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 1px; background: {COLORS["border_1"]}; border: 1px solid {COLORS["border_1"]}; border-radius: 10px; overflow: hidden; }}
.kpi-cell {{ background: {COLORS["bg_1"]}; padding: 18px 20px; }}
.kpi-label {{ font-family: '{FONT_MONO}', monospace; font-size: 0.7rem; color: {COLORS["text_2"]}; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 8px; font-weight: 500; }}
.kpi-value {{ font-family: '{FONT_MONO}', monospace; font-size: 1.55rem; font-weight: 700; color: {COLORS["text_0"]}; line-height: 1; }}
.kpi-sub {{ font-size: 0.72rem; color: {COLORS["text_2"]}; margin-top: 6px; }}
.score-display {{ background: {COLORS["bg_1"]}; border: 1px solid {COLORS["border_1"]}; border-radius: 10px; overflow: hidden; }}
.score-display-head {{ padding: 12px 18px; border-bottom: 1px solid {COLORS["border_1"]}; display: flex; align-items: center; justify-content: space-between; }}
.score-display-eyebrow {{ font-family: '{FONT_MONO}', monospace; font-size: 0.7rem; color: {COLORS["text_2"]}; text-transform: uppercase; letter-spacing: 0.12em; }}
.badge {{ display: inline-block; padding: 4px 10px; font-family: '{FONT_MONO}', monospace; font-size: 0.7rem; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; border-radius: 4px; border: 1px solid; }}
.badge-quente {{ background: rgba(220,38,38,0.12); color: {COLORS["crimson_l"]}; border-color: rgba(220,38,38,0.45); }}
.badge-morno  {{ background: rgba(245,158,11,0.12); color: {COLORS["amber_l"]};   border-color: rgba(245,158,11,0.45); }}
.badge-frio   {{ background: rgba(20,184,166,0.12); color: {COLORS["teal_l"]};    border-color: rgba(20,184,166,0.45); }}
.info-row {{ display: flex; justify-content: space-between; align-items: center; padding: 10px 18px; border-bottom: 1px solid {COLORS["border_1"]}; font-size: 0.86rem; }}
.info-row:last-child {{ border-bottom: none; }}
.info-row-label {{ color: {COLORS["text_1"]}; }}
.info-row-value {{ font-family: '{FONT_MONO}', monospace; font-size: 0.82rem; color: {COLORS["text_0"]}; font-weight: 600; }}
.insight {{ background: {COLORS["bg_1"]}; border-left: 2px solid {COLORS["teal"]}; border-radius: 0 6px 6px 0; padding: 12px 16px; margin: 14px 0; font-size: 0.85rem; color: {COLORS["text_1"]}; line-height: 1.6; }}
.insight strong {{ color: {COLORS["text_0"]}; font-weight: 600; }}
.insight-teal {{ color: {COLORS["teal"]} !important; font-weight: 600; }}
.empty-state {{ border: 1px dashed {COLORS["border_2"]}; border-radius: 10px; padding: 56px 24px; text-align: center; background: {COLORS["bg_1"]}; }}
.demo-banner {{ background: rgba(20,184,166,0.08); border: 1px solid rgba(20,184,166,0.25); border-radius: 8px; padding: 10px 16px; margin-bottom: 20px; font-size: 0.82rem; color: {COLORS["teal_l"]}; font-family: '{FONT_MONO}', monospace; }}
.brand {{ padding: 0 0 16px 0; border-bottom: 1px solid {COLORS["border_1"]}; margin-bottom: 16px; }}
.brand-mark {{ display: flex; align-items: baseline; gap: 8px; font-family: '{FONT_DISPLAY}', sans-serif; font-weight: 800; font-size: 1.3rem; letter-spacing: -0.02em; line-height: 1; }}
.brand-mark .e {{ color: {COLORS["teal"]}; }}
.brand-mark .f {{ color: {COLORS["text_1"]}; font-size: 0.85rem; font-weight: 600; }}
.brand-tag {{ font-family: '{FONT_MONO}', monospace; font-size: 0.65rem; color: {COLORS["text_2"]}; letter-spacing: 0.15em; text-transform: uppercase; margin-top: 6px; }}
.nav-section {{ font-family: '{FONT_MONO}', monospace; font-size: 0.62rem; color: {COLORS["text_3"]}; text-transform: uppercase; letter-spacing: 0.18em; padding: 0 0 6px 0; margin: 14px 0 4px 0; font-weight: 600; }}
.sidebar-card {{ background: {COLORS["bg_2"]}; border: 1px solid {COLORS["border_1"]}; border-radius: 6px; padding: 10px 12px; margin-bottom: 6px; display: flex; align-items: center; justify-content: space-between; font-size: 0.78rem; }}
.sidebar-card-label {{ color: {COLORS["text_2"]}; }}
.sidebar-card-value {{ font-family: '{FONT_MONO}', monospace; font-weight: 600; color: {COLORS["text_0"]}; }}
.sidebar-card-value.teal {{ color: {COLORS["teal"]}; }}
.sidebar-note {{ background: {COLORS["bg_2"]}; border-left: 2px solid {COLORS["teal"]}; border-radius: 0 4px 4px 0; padding: 10px 12px; font-size: 0.75rem; color: {COLORS["text_1"]}; line-height: 1.5; margin-top: 8px; }}
.sidebar-note strong {{ color: {COLORS["text_0"]}; }}
.priority-bar {{ background: {COLORS["bg_1"]}; border: 1px solid {COLORS["border_1"]}; border-radius: 8px; padding: 14px 18px; margin-top: 14px; }}
.priority-bar-label {{ font-family: '{FONT_MONO}', monospace; font-size: 0.68rem; color: {COLORS["text_2"]}; text-transform: uppercase; letter-spacing: 0.12em; margin-bottom: 6px; }}
.priority-bar-value {{ font-family: '{FONT_MONO}', monospace; font-size: 1.4rem; font-weight: 700; color: {COLORS["teal"]}; }}
.footer-bar {{ margin-top: 48px; padding-top: 16px; border-top: 1px solid {COLORS["border_1"]}; display: flex; justify-content: space-between; align-items: center; font-family: '{FONT_MONO}', monospace; font-size: 0.7rem; color: {COLORS["text_3"]}; letter-spacing: 0.05em; }}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# DADOS DEMO EMBUTIDOS
# ─────────────────────────────────────────────

# Métricas do modelo (reais — não são dados da empresa)
META_DEMO = {
    "metricas": {
        "auc_teste":         0.805,
        "cv_auc_media":      0.726,
        "cv_auc_std":        0.059,
        "cv_scores":         [0.681, 0.742, 0.758, 0.723, 0.724],
        "total_leads":       1302,
        "positivos":         98,
        "taxa_conversao_pct": 7.3,
    },
    "feature_importance": {
        "temp_cod":     0.338,
        "estado_cod":   0.278,
        "pipeline_cod": 0.114,
        "tempo_cod":    0.112,
        "utm_cod":      0.091,
        "capital_num":  0.068,
    },
    "le_estado_classes": [
        "AC","AL","AM","AP","BA","CE","DF","ES","GO",
        "MA","MG","MS","MT","PA","PB","PE","PI","PR",
        "RJ","RN","RO","RR","RS","SC","SE","SP","TO"
    ],
    "le_utm_classes": ["google", "meta", "outro"],
}

LTV_REAL = {
    "Clínica da Cidade": {"ltv_36m": 207_000, "capital_min": 770_000, "capital_ideal": 900_000},
    "Cogni Academy":     {"ltv_36m": 169_000, "capital_min":  50_000, "capital_ideal": 150_000},
}

ESTADOS_BR = META_DEMO["le_estado_classes"]

# Base demo gerada por regras (sem dados reais)
@st.cache_data
def gerar_base_demo():
    random.seed(42)
    np.random.seed(42)
    n = 1302
    estados = ESTADOS_BR
    pipelines = ["CDC", "Cogni"]
    temperaturas = ["Quente", "Morno", "Frio"]
    utms = ["Google", "Meta", "Orgânico"]

    # Gera scores com distribuição realista
    scores = np.concatenate([
        np.random.normal(78, 8, 36),   # 36 quentes
        np.random.normal(55, 8, 679),  # 679 mornos
        np.random.normal(28, 10, 587), # 587 frios
    ])
    scores = np.clip(scores, 1, 99).astype(int)
    np.random.shuffle(scores)

    rows = []
    for i in range(n):
        score = scores[i]
        pipeline = random.choices(pipelines, weights=[0.52, 0.48])[0]

        if pipeline == "CDC":
            capital = random.randint(770, 3000) * 1000
        else:
            capital = random.randint(50, 500) * 1000

        estado = random.choices(estados, weights=[
            1,2,4,1,6,4,5,3,5,3,8,2,2,3,2,4,2,6,7,2,1,1,5,4,2,9,2
        ])[0]

        match_franquia = "Clínica da Cidade" if pipeline == "CDC" else "Cogni Academy"
        ltv = LTV_REAL[match_franquia]["ltv_36m"]

        if capital >= LTV_REAL[match_franquia]["capital_ideal"]:
            fit = "PERFEITO"
        elif capital >= LTV_REAL[match_franquia]["capital_min"]:
            fit = "PARCIAL"
        else:
            fit = "FORA"

        faixa = "QUENTE" if score >= 70 else "MORNO" if score >= 45 else "FRIO"
        prioridade = round(score * 0.7 + (ltv / 207_000) * 100 * 0.3, 1)

        rows.append({
            "ID":          f"EXP-{i+1:04d}",
            "Pipeline":    pipeline,
            "Estado":      estado,
            "Capital_R$":  capital,
            "Score_RF":    score,
            "Faixa":       faixa,
            "Melhor_Match":match_franquia,
            "Fit":         fit,
            "LTV_36m_R$":  ltv,
            "Prioridade":  prioridade,
        })

    df = pd.DataFrame(rows).sort_values("Prioridade", ascending=False).reset_index(drop=True)
    return df

df_base = gerar_base_demo()

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────
def encontrar_match(capital):
    if capital >= LTV_REAL["Clínica da Cidade"]["capital_min"]:
        if capital >= LTV_REAL["Clínica da Cidade"]["capital_ideal"]:
            return "Clínica da Cidade", "PERFEITO"
        return "Clínica da Cidade", "PARCIAL"
    elif capital >= LTV_REAL["Cogni Academy"]["capital_min"]:
        return "Cogni Academy", "PARCIAL"
    return "Sem match", "FORA"

def calcular_score_demo(capital, tempo_idx, temperatura_idx, pipeline_cod):
    """Score calculado por regras — simula o Random Forest sem o .pkl"""
    base = 50.0
    # Temperatura pesa 33.8%
    base += temperatura_idx * 12
    # Prazo pesa 11.2% — urgência maior = score maior
    base += (3 - tempo_idx) * 4
    # Capital relativo
    if pipeline_cod == 1:  # CDC
        if capital >= 900_000: base += 8
        elif capital >= 770_000: base += 4
    else:  # Cogni
        if capital >= 150_000: base += 8
        elif capital >= 50_000: base += 4
    # Ruído realista
    base += np.random.normal(0, 3)
    return int(np.clip(base, 5, 97))

def faixa_score(score):
    if score >= 70: return "QUENTE", COLORS["crimson"], COLORS["crimson_l"]
    if score >= 45: return "MORNO",  COLORS["amber"],   COLORS["amber_l"]
    return               "FRIO",   COLORS["teal"],    COLORS["teal_l"]

def fmt_brl(valor):
    return f"R$ {int(valor):,}".replace(",", ".")

def fmt_int(valor):
    return f"{int(valor):,}".replace(",", ".")

def chart_theme(fig, height=300):
    fig.update_layout(
        paper_bgcolor=COLORS["bg_0"], plot_bgcolor=COLORS["bg_1"],
        font=dict(family=FONT_BODY, color=COLORS["text_1"], size=11),
        height=height, margin=dict(l=10, r=10, t=20, b=10),
        xaxis=dict(gridcolor=COLORS["border_1"], zeroline=False, linecolor=COLORS["border_1"]),
        yaxis=dict(gridcolor=COLORS["border_1"], zeroline=False, linecolor=COLORS["border_1"]),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color=COLORS["text_1"], size=10)),
    )
    return fig

def gauge_score(score, cor):
    fig = go.Figure(go.Indicator(
        mode="gauge+number", value=score,
        domain={"x": [0, 1], "y": [0, 1]},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": COLORS["border_2"],
                     "tickfont": {"color": COLORS["text_2"], "size": 10, "family": FONT_MONO},
                     "tickwidth": 0, "nticks": 6},
            "bar": {"color": cor, "thickness": 0.25},
            "bgcolor": COLORS["bg_1"], "bordercolor": COLORS["border_1"], "borderwidth": 0,
            "steps": [
                {"range": [0,  45], "color": COLORS["bg_1"]},
                {"range": [45, 70], "color": COLORS["bg_2"]},
                {"range": [70,100], "color": COLORS["bg_3"]},
            ],
            "threshold": {"line": {"color": cor, "width": 2}, "thickness": 0.78, "value": score},
        },
        number={"font": {"color": cor, "family": FONT_MONO, "size": 48}},
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", font={"color": COLORS["text_0"]},
        height=200, margin=dict(t=10, b=0, l=20, r=20),
    )
    return fig

# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
m = META_DEMO["metricas"]

with st.sidebar:
    st.markdown(f"""
    <div class="brand">
      <div class="brand-mark">
        <span class="e">EXPANDIR</span><span class="f">FRANQUIAS</span>
      </div>
      <div class="brand-tag">Lead Intelligence · Demo</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="nav-section">Navegação</div>', unsafe_allow_html=True)
    pagina = st.radio("nav", ["Score de Lead", "Dashboard", "Modelo"], label_visibility="collapsed")

    st.markdown('<div class="nav-section">Sistema</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="sidebar-card">
      <span class="sidebar-card-label">Modo</span>
      <span class="sidebar-card-value teal">● demo</span>
    </div>
    <div class="sidebar-card">
      <span class="sidebar-card-label">Algoritmo</span>
      <span class="sidebar-card-value">Random Forest</span>
    </div>
    <div class="sidebar-card">
      <span class="sidebar-card-label">AUC-ROC</span>
      <span class="sidebar-card-value teal">{m["auc_teste"]}</span>
    </div>
    <div class="sidebar-card">
      <span class="sidebar-card-label">Leads</span>
      <span class="sidebar-card-value">{fmt_int(m["total_leads"])}</span>
    </div>
    <div class="sidebar-card">
      <span class="sidebar-card-label">CV 5-Fold</span>
      <span class="sidebar-card-value">{m["cv_auc_media"]}</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="sidebar-note">
      <strong>LTV de referência</strong><br>
      <span style="color:{COLORS['teal']}">CDC R$ 207.000</span> · Cogni R$ 169.000<br>
      <span style="color:{COLORS['text_2']};font-size:0.7rem">Planilha 2025 · Cogni estimado</span>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# BANNER DEMO
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="demo-banner">
  ◆ MODO DEMO · Métricas reais · Dados ilustrativos · Modelo simulado por regras
</div>
""", unsafe_allow_html=True)

# ═════════════════════════════════════════════
# PÁGINA 1 — SCORE DE LEAD
# ═════════════════════════════════════════════
if "Score" in pagina:
    st.markdown(f"""
    <div class="page-header">
      <div class="page-eyebrow">◆ Tela 01 · Score Engine</div>
      <h1 class="page-title">Score de Lead</h1>
      <p class="page-sub">Insira os dados do lead — o modelo Random Forest devolve probabilidade de conversão, match de franquia e LTV em tempo real.</p>
    </div>
    """, unsafe_allow_html=True)

    col_form, col_resultado = st.columns([1, 1], gap="large")

    with col_form:
        st.markdown('<div class="section-label">Entrada · Dados do Lead</div>', unsafe_allow_html=True)
        pipeline   = st.selectbox("Franquia de origem", ["Clínica da Cidade (CDC)", "Cogni Academy"])
        pipeline_cod = 1 if "CDC" in pipeline else 0
        estado     = st.selectbox("Estado do investidor", ESTADOS_BR, index=ESTADOS_BR.index("SP"))
        capital    = st.number_input("Capital disponível (R$)", min_value=50_000, max_value=5_000_000, value=770_000, step=50_000, format="%d")
        tempo      = st.selectbox("Prazo para abertura", ["0 a 3 meses", "3 a 6 meses", "6 a 12 meses", "Acima de 1 ano"])
        tempo_map  = {"0 a 3 meses": 0, "3 a 6 meses": 1, "6 a 12 meses": 2, "Acima de 1 ano": 3}
        temperatura = st.selectbox("Temperatura SDR", ["Quente", "Morno", "Frio", "Não classificado"])
        temp_map   = {"Quente": 2, "Morno": 1, "Frio": 0, "Não classificado": 0}
        utm        = st.selectbox("Origem do lead", ["google", "meta", "outro"])
        st.markdown("<br>", unsafe_allow_html=True)
        calcular   = st.button("Calcular Score →", use_container_width=True)

    with col_resultado:
        st.markdown('<div class="section-label">Output · Análise</div>', unsafe_allow_html=True)

        if calcular:
            score = calcular_score_demo(capital, tempo_map[tempo], temp_map[temperatura], pipeline_cod)
            match, fit = encontrar_match(capital)
            ltv = LTV_REAL.get(match, {}).get("ltv_36m", 0)
            classificacao, cor, cor_l = faixa_score(score)
            prioridade = round(score * 0.7 + (ltv / 207_000) * 100 * 0.3, 1) if ltv else score

            st.plotly_chart(gauge_score(score, cor), use_container_width=True, config={"displayModeBar": False})

            badge_class = f"badge-{classificacao.lower()}"
            st.markdown(f"""
            <div style="text-align:center; margin: -8px 0 18px 0;">
              <span class="badge {badge_class}">{classificacao}</span>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="score-display">
              <div class="info-row"><span class="info-row-label">Score RF</span><span class="info-row-value" style="color:{cor}">{score}</span></div>
              <div class="info-row"><span class="info-row-label">Match · {fit}</span><span class="info-row-value">{match}</span></div>
              <div class="info-row"><span class="info-row-label">LTV 36 meses</span><span class="info-row-value" style="color:{COLORS['teal']}">{fmt_brl(ltv)}</span></div>
              <div class="info-row"><span class="info-row-label">Capital declarado</span><span class="info-row-value">{fmt_brl(capital)}</span></div>
              <div class="info-row"><span class="info-row-label">Estado · Origem</span><span class="info-row-value">{estado} · {utm.upper()}</span></div>
              <div class="info-row"><span class="info-row-label">Prioridade composta</span><span class="info-row-value" style="color:{COLORS['teal']}">{prioridade}</span></div>
            </div>
            """, unsafe_allow_html=True)

            if score >= 70:
                msg = "<strong>Lead prioritário.</strong> Acima do limiar de 70 pontos. Contato em até 24h — leads quentes resfriados perdem conversão rapidamente."
            elif score >= 45:
                msg = "<strong>Lead com potencial moderado.</strong> Manter em nutrição ativa e agendar follow-up para a próxima semana."
            else:
                msg = "<strong>Lead de baixa prioridade.</strong> Probabilidade reduzida de conversão. Manter em cadência automática."
            st.markdown(f'<div class="insight">{msg}</div>', unsafe_allow_html=True)

        else:
            st.markdown(f"""
            <div class="empty-state">
              <div style="font-size:2.5rem; color:{COLORS['border_2']}; margin-bottom:16px;">◆</div>
              <div style="font-family:{FONT_DISPLAY}; font-size:1rem; font-weight:600; color:{COLORS['text_1']}; margin-bottom:8px;">Aguardando dados do lead</div>
              <div style="font-size:0.85rem; color:{COLORS['text_2']};">O modelo analisa 6 variáveis e devolve score,<br>match e LTV em menos de 1 segundo.</div>
            </div>
            """, unsafe_allow_html=True)

# ═════════════════════════════════════════════
# PÁGINA 2 — DASHBOARD
# ═════════════════════════════════════════════
elif "Dashboard" in pagina:
    st.markdown(f"""
    <div class="page-header">
      <div class="page-eyebrow">▦ Tela 02 · Visão Executiva</div>
      <h1 class="page-title">Dashboard de Leads</h1>
      <p class="page-sub">Visão consolidada da base de 1.302 leads processados — distribuição, geografia e ranking de prioridade.</p>
    </div>
    """, unsafe_allow_html=True)

    total   = len(df_base)
    quentes = int((df_base["Faixa"] == "QUENTE").sum())
    mornos  = int((df_base["Faixa"] == "MORNO").sum())
    frios   = int((df_base["Faixa"] == "FRIO").sum())
    ltv_pot = float(df_base["LTV_36m_R$"].sum())

    st.markdown(f"""
    <div class="kpi-grid">
      <div class="kpi-cell"><div class="kpi-label">Total Base</div><div class="kpi-value">{fmt_int(total)}</div><div class="kpi-sub">leads processados</div></div>
      <div class="kpi-cell"><div class="kpi-label">Quentes</div><div class="kpi-value" style="color:{COLORS['crimson_l']}">{quentes}</div><div class="kpi-sub">score ≥ 70</div></div>
      <div class="kpi-cell"><div class="kpi-label">Mornos</div><div class="kpi-value" style="color:{COLORS['amber_l']}">{mornos}</div><div class="kpi-sub">score 45–69</div></div>
      <div class="kpi-cell"><div class="kpi-label">Frios</div><div class="kpi-value" style="color:{COLORS['teal_l']}">{frios}</div><div class="kpi-sub">score &lt; 45</div></div>
      <div class="kpi-cell"><div class="kpi-label">LTV Potencial</div><div class="kpi-value" style="color:{COLORS['teal']}">R$ {ltv_pot/1e6:.0f}M</div><div class="kpi-sub">base completa</div></div>
    </div><br>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2, gap="large")
    with c1:
        st.markdown('<div class="section-label">Distribuição por Faixa</div>', unsafe_allow_html=True)
        faixa_counts = df_base["Faixa"].value_counts().reindex(["QUENTE","MORNO","FRIO"]).fillna(0)
        fig = go.Figure(go.Bar(
            x=faixa_counts.index, y=faixa_counts.values,
            marker_color=[COLORS["crimson"], COLORS["amber"], COLORS["teal"]],
            marker_line_width=0,
            text=[fmt_int(v) for v in faixa_counts.values],
            textposition="outside",
            textfont={"color": COLORS["text_1"], "family": FONT_MONO, "size": 11},
        ))
        chart_theme(fig, height=280)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    with c2:
        st.markdown('<div class="section-label">Top 10 Estados · Volume</div>', unsafe_allow_html=True)
        top_estados = df_base["Estado"].value_counts().head(10).sort_values()
        fig = go.Figure(go.Bar(
            x=top_estados.values, y=top_estados.index,
            orientation="h", marker_color=COLORS["teal"], marker_line_width=0,
            text=[fmt_int(v) for v in top_estados.values],
            textposition="outside",
            textfont={"color": COLORS["text_1"], "family": FONT_MONO, "size": 10},
        ))
        chart_theme(fig, height=280)
        fig.update_layout(xaxis_range=[0, max(top_estados.values) * 1.18])
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    c3, c4 = st.columns(2, gap="large")
    with c3:
        st.markdown('<div class="section-label">Distribuição por Match</div>', unsafe_allow_html=True)
        match_counts = df_base["Melhor_Match"].value_counts()
        fig = go.Figure(go.Pie(
            labels=match_counts.index, values=match_counts.values, hole=0.62,
            marker=dict(colors=[COLORS["teal"], COLORS["crimson"]], line=dict(color=COLORS["bg_0"], width=2)),
            textfont=dict(family=FONT_MONO, size=11, color=COLORS["text_0"]),
            textinfo="percent",
            hovertemplate="<b>%{label}</b><br>%{value} leads<extra></extra>",
        ))
        fig.add_annotation(text=f"<b>{fmt_int(total)}</b><br><span style='font-size:10px'>leads</span>",
            x=0.5, y=0.5, showarrow=False,
            font=dict(family=FONT_MONO, size=18, color=COLORS["text_0"]))
        fig.update_layout(
            paper_bgcolor=COLORS["bg_0"], font=dict(family=FONT_BODY, color=COLORS["text_1"]),
            height=280, margin=dict(l=10, r=10, t=20, b=10), showlegend=True,
            legend=dict(orientation="h", x=0.5, xanchor="center", y=-0.05,
                       bgcolor="rgba(0,0,0,0)", font=dict(color=COLORS["text_1"], size=10)),
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    with c4:
        st.markdown('<div class="section-label">Distribuição de Scores</div>', unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_trace(go.Histogram(x=df_base["Score_RF"], nbinsx=24,
            marker_color=COLORS["bg_3"], marker_line_color=COLORS["border_1"], marker_line_width=1))
        fig.add_vline(x=45, line_dash="dash", line_color=COLORS["amber"], line_width=1,
            annotation_text="MORNO", annotation_font_color=COLORS["amber"], annotation_font_size=10)
        fig.add_vline(x=70, line_dash="dash", line_color=COLORS["crimson"], line_width=1,
            annotation_text="QUENTE", annotation_font_color=COLORS["crimson"], annotation_font_size=10)
        chart_theme(fig, height=280)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.markdown('<div class="section-label">Top 15 Leads Mais Valiosos</div>', unsafe_allow_html=True)
    top15 = df_base.head(15)[["ID","Pipeline","Estado","Capital_R$","Score_RF","Faixa","Melhor_Match","LTV_36m_R$","Prioridade"]].copy()
    top15["Capital_R$"] = top15["Capital_R$"].apply(lambda x: f"R$ {int(x):,}".replace(",","."))
    top15["LTV_36m_R$"] = top15["LTV_36m_R$"].apply(lambda x: f"R$ {int(x):,}".replace(",","."))
    top15.columns = ["ID","Pipeline","UF","Capital","Score","Faixa","Match","LTV 36m","Prioridade"]
    st.dataframe(top15, use_container_width=True, hide_index=True)

# ═════════════════════════════════════════════
# PÁGINA 3 — MODELO
# ═════════════════════════════════════════════
elif "Modelo" in pagina:
    st.markdown(f"""
    <div class="page-header">
      <div class="page-eyebrow">⊞ Tela 03 · Transparência Técnica</div>
      <h1 class="page-title">Detalhes do Modelo</h1>
      <p class="page-sub">Metodologia, métricas de performance, feature importance e fonte dos dados de LTV.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="kpi-grid" style="grid-template-columns: repeat(4, 1fr);">
      <div class="kpi-cell"><div class="kpi-label">AUC-ROC Teste</div><div class="kpi-value" style="color:{COLORS['teal']}">{m["auc_teste"]}</div><div class="kpi-sub">acurácia · separação</div></div>
      <div class="kpi-cell"><div class="kpi-label">CV 5-Fold</div><div class="kpi-value">{m["cv_auc_media"]}</div><div class="kpi-sub">± {m["cv_auc_std"]}</div></div>
      <div class="kpi-cell"><div class="kpi-label">Convertidos</div><div class="kpi-value">{m["positivos"]}<span style="color:{COLORS['text_2']};font-size:1rem">/{m["total_leads"]}</span></div><div class="kpi-sub">positivos · total</div></div>
      <div class="kpi-cell"><div class="kpi-label">Taxa Conversão</div><div class="kpi-value">{m["taxa_conversao_pct"]}%</div><div class="kpi-sub">histórica real</div></div>
    </div><br>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns([3, 2], gap="large")

    with c1:
        st.markdown('<div class="section-label">Feature Importance</div>', unsafe_allow_html=True)
        fi = META_DEMO["feature_importance"]
        labels_pt = {
            "temp_cod":     "Temperatura (engajamento)",
            "estado_cod":   "Estado do investidor",
            "pipeline_cod": "Pipeline (CDC vs Cogni)",
            "tempo_cod":    "Prazo para abrir",
            "utm_cod":      "Origem do lead (UTM)",
            "capital_num":  "Capital disponível",
        }
        fi_sorted = dict(sorted(fi.items(), key=lambda x: x[1]))
        labels = [labels_pt[k] for k in fi_sorted.keys()]
        values = [round(v * 100, 1) for v in fi_sorted.values()]
        cores_fi = [COLORS["crimson"] if k == "capital_num" else
                    COLORS["teal"] if v >= 0.20 else
                    COLORS["border_2"] for k, v in fi_sorted.items()]

        fig = go.Figure(go.Bar(
            x=values, y=labels, orientation="h",
            marker_color=cores_fi, marker_line_width=0,
            text=[f"{v:.1f}%" for v in values], textposition="outside",
            textfont={"color": COLORS["text_1"], "family": FONT_MONO, "size": 11},
        ))
        chart_theme(fig, height=320)
        fig.update_layout(xaxis=dict(range=[0, max(values)*1.28], ticksuffix="%",
                                     gridcolor=COLORS["border_1"]),
                          margin=dict(l=10, r=50, t=10, b=10))
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

        st.markdown(f"""
        <div class="insight">
          <span class="insight-teal">Insight crítico ·</span>
          <strong>Capital disponível</strong> é o fator MENOS relevante (6,8%) — mas é o critério
          principal de filtragem atual da empresa. Engajamento (33,8%) e localização (27,8%) pesam
          <strong>5× mais</strong>. Leads com menor capital mas alto engajamento convertem mais.
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="section-label">LTV por Franquia</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="score-display" style="margin-bottom:12px">
          <div class="score-display-head">
            <span class="score-display-eyebrow">Clínica da Cidade</span>
            <span style="font-family:{FONT_MONO}; font-size:0.68rem; color:{COLORS['teal']}">✓ DADO REAL</span>
          </div>
          <div style="padding: 16px 18px;">
            <div style="font-family:{FONT_MONO}; font-size:1.7rem; font-weight:700; color:{COLORS['teal']}; line-height:1;">R$ 207.000</div>
            <div style="color:{COLORS['text_2']}; font-size:0.78rem; margin-top:6px; font-family:{FONT_MONO}">36 meses · Planilha Preço 2025</div>
          </div>
          <div class="info-row"><span class="info-row-label">Entrada</span><span class="info-row-value">R$ 45.000</span></div>
          <div class="info-row"><span class="info-row-label">Fee 2,5%/mês × 36</span><span class="info-row-value">R$ 90.000</span></div>
          <div class="info-row"><span class="info-row-label">Mídia 2%/mês × 36</span><span class="info-row-value">R$ 72.000</span></div>
        </div>
        <div class="score-display">
          <div class="score-display-head">
            <span class="score-display-eyebrow">Cogni Academy</span>
            <span style="font-family:{FONT_MONO}; font-size:0.68rem; color:{COLORS['amber']}">⚠ ESTIMADO</span>
          </div>
          <div style="padding: 16px 18px;">
            <div style="font-family:{FONT_MONO}; font-size:1.7rem; font-weight:700; color:{COLORS['amber']}; line-height:1;">R$ 169.000</div>
            <div style="color:{COLORS['text_2']}; font-size:0.78rem; margin-top:6px; line-height:1.5;">Planilha real não fornecida.<br>Estimado por proporcionalidade com CDC.<br>Atualizável sem retreinar o modelo.</div>
          </div>
        </div>
        <div class="priority-bar">
          <div class="priority-bar-label">Fórmula de priorização</div>
          <div class="priority-bar-value">70% Score · 30% LTV</div>
        </div>
        """, unsafe_allow_html=True)

    cv_scores = m["cv_scores"]
    st.markdown('<br><div class="section-label">Validação Cruzada · 5-Fold</div>', unsafe_allow_html=True)
    cv_mean = sum(cv_scores) / len(cv_scores)
    fig = go.Figure(go.Bar(
        x=[f"Fold {i+1}" for i in range(len(cv_scores))], y=cv_scores,
        marker_color=[COLORS["teal"] if s == max(cv_scores) else COLORS["border_2"] for s in cv_scores],
        marker_line_width=0,
        text=[f"{s:.3f}" for s in cv_scores], textposition="outside",
        textfont={"color": COLORS["text_1"], "family": FONT_MONO, "size": 11},
    ))
    fig.add_hline(y=cv_mean, line_dash="dash", line_color=COLORS["text_2"], line_width=1,
        annotation_text=f"média {cv_mean:.3f}",
        annotation_font_color=COLORS["text_2"], annotation_font_size=10)
    chart_theme(fig, height=220)
    fig.update_layout(yaxis=dict(range=[0.5, 0.85], gridcolor=COLORS["border_1"]))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="footer-bar">
  <span>Expandir Franquias · Lead Intelligence · Demo</span>
  <span>Random Forest · AUC-ROC {m["auc_teste"]} · {fmt_int(m["total_leads"])} leads</span>
  <span>Maio 2026</span>
</div>
""", unsafe_allow_html=True)
