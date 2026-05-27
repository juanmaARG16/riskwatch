import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="RISKWATCH // COMMAND CENTER",
    page_icon="⬡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────────────────────────────────────
# HUD COLOR SYSTEM
#   BG_DEEP   #050d13    fondo base
#   BG_PANEL  #080f17    paneles
#   BG_CARD   #0b1a24    tarjetas
#   CYAN      #00d4ff    acento primario
#   GREEN     #00ff9f    estado OK
#   AMBER     #ffb800    alerta media
#   RED       #ff2d3b    crítico
# ─────────────────────────────────────────────────────────────────────────────
CYAN      = '#00d4ff'
GREEN     = '#00ff9f'
AMBER     = '#ffb800'
RED       = '#ff2d3b'
BG_DEEP   = '#050d13'
BG_PANEL  = '#080f17'
BG_CARD   = '#0b1a24'
FONT_CLR  = '#7ab8cc'
TICK_CLR  = '#4a7a8c'
GRID_CLR  = 'rgba(0,212,255,0.07)'
HUD_COLORS = [CYAN, GREEN, AMBER, RED, '#a78bfa', '#fb923c', '#34d399', '#f472b6']

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Rajdhani:wght@300;400;500;600;700&display=swap');

/* ── GLOBAL ── */
html, body, [class*="css"] {
    font-family: 'Rajdhani', sans-serif;
    background-color: #050d13 !important;
    color: #a8c8e0 !important;
}

/* ── ANIMATED GRID BACKGROUND ── */
.stApp {
    background-color: #050d13 !important;
    background-image:
        linear-gradient(rgba(0,212,255,0.028) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,212,255,0.028) 1px, transparent 1px),
        linear-gradient(rgba(0,212,255,0.010) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,212,255,0.010) 1px, transparent 1px);
    background-size: 80px 80px, 80px 80px, 20px 20px, 20px 20px;
}

/* ── SCROLLBAR ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: #050d13; }
::-webkit-scrollbar-thumb { background: rgba(0,212,255,0.3); border-radius: 2px; }

/* ── MAIN CONTAINER ── */
.main .block-container {
    padding-top: 1.2rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
    max-width: 1400px;
}

/* ── HUD HEADER ── */
.hud-header {
    background: linear-gradient(135deg, #060e18 0%, #091522 100%);
    border: 1px solid rgba(0,212,255,0.15);
    border-top: 2px solid #00d4ff;
    padding: 1.4rem 2rem;
    margin-bottom: 1.8rem;
    position: relative;
    overflow: hidden;
}
.hud-header::before {
    content: '';
    position: absolute; top: 0; left: 0; right: 0; bottom: 0;
    background:
        radial-gradient(ellipse at 10% 50%, rgba(0,212,255,0.05) 0%, transparent 55%),
        radial-gradient(ellipse at 90% 20%, rgba(0,255,159,0.03) 0%, transparent 50%);
    pointer-events: none;
}
/* Corner brackets */
.hud-header::after {
    content: '';
    position: absolute;
    top: 6px; right: 6px;
    width: 18px; height: 18px;
    border-top: 1px solid rgba(0,212,255,0.4);
    border-right: 1px solid rgba(0,212,255,0.4);
    pointer-events: none;
}
.hud-title {
    font-family: 'Share Tech Mono', monospace;
    font-size: 1.55rem;
    color: #00d4ff;
    letter-spacing: 5px;
    text-transform: uppercase;
    margin: 0;
    text-shadow: 0 0 25px rgba(0,212,255,0.45), 0 0 60px rgba(0,212,255,0.12);
}
.hud-sub {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.65rem;
    color: rgba(0,212,255,0.42);
    letter-spacing: 3px;
    text-transform: uppercase;
    margin: 0.4rem 0 0;
}
.hud-pills {
    margin-top: 0.7rem;
    display: flex;
    gap: 0.6rem;
    flex-wrap: wrap;
}
.hud-pill {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.6rem;
    letter-spacing: 1.5px;
    padding: 2px 10px;
    border: 1px solid;
    text-transform: uppercase;
}
.hud-pill.green  { color: #00ff9f; border-color: rgba(0,255,159,0.35); background: rgba(0,255,159,0.06); }
.hud-pill.cyan   { color: #00d4ff; border-color: rgba(0,212,255,0.30); background: rgba(0,212,255,0.05); }
.hud-pill.amber  { color: #ffb800; border-color: rgba(255,184,0,0.35);  background: rgba(255,184,0,0.05); }
.hud-pill.red    { color: #ff2d3b; border-color: rgba(255,45,59,0.40);  background: rgba(255,45,59,0.06); }

/* ── PULSE DOT ── */
.pulse {
    display: inline-block;
    width: 7px; height: 7px;
    border-radius: 50%;
    vertical-align: middle;
    margin-right: 6px;
    animation: pulse-anim 1.8s ease-in-out infinite;
}
.pulse.green  { background: #00ff9f; box-shadow: 0 0 0 0 rgba(0,255,159,0.5); }
.pulse.red    { background: #ff2d3b; box-shadow: 0 0 0 0 rgba(255,45,59,0.5); }
.pulse.amber  { background: #ffb800; box-shadow: 0 0 0 0 rgba(255,184,0,0.5); animation-duration: 1s; }
@keyframes pulse-anim {
    0%   { box-shadow: 0 0 0 0 currentColor; opacity: 1; }
    70%  { box-shadow: 0 0 0 6px transparent; opacity: 0.8; }
    100% { box-shadow: 0 0 0 0 transparent; opacity: 1; }
}

/* ── KPI CARDS ── */
.kpi-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.7rem; margin-bottom: 1.4rem; }
.kpi-card {
    background: #0b1a24;
    border: 1px solid rgba(0,212,255,0.1);
    border-top: 2px solid rgba(0,212,255,0.45);
    padding: 1rem 1.2rem 0.9rem;
    position: relative;
    overflow: hidden;
    transition: border-color 0.3s;
}
.kpi-card:hover { border-color: rgba(0,212,255,0.25); }
.kpi-card::before {
    content: '';
    position: absolute; bottom: 0; left: 0;
    width: 100%; height: 40%;
    background: linear-gradient(0deg, rgba(0,212,255,0.015) 0%, transparent 100%);
    pointer-events: none;
}
/* Bottom-left corner bracket */
.kpi-card::after {
    content: '';
    position: absolute;
    bottom: 5px; left: 5px;
    width: 10px; height: 10px;
    border-bottom: 1px solid rgba(0,212,255,0.25);
    border-left:  1px solid rgba(0,212,255,0.25);
    pointer-events: none;
}
.kpi-card.danger  { border-top-color: rgba(255,45,59,0.6); }
.kpi-card.warning { border-top-color: rgba(255,184,0,0.6); }
.kpi-card.ok      { border-top-color: rgba(0,255,159,0.6); }

.kpi-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.59rem;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: rgba(0,212,255,0.45);
    margin: 0 0 0.4rem 0;
}
.kpi-value {
    font-family: 'Share Tech Mono', monospace;
    font-size: 2rem;
    color: #d0eaf8;
    margin: 0;
    line-height: 1;
    text-shadow: 0 0 14px rgba(0,212,255,0.18);
}
.kpi-value.danger  { color: #ff5561; text-shadow: 0 0 14px rgba(255,45,59,0.3); }
.kpi-value.warning { color: #ffcc44; text-shadow: 0 0 14px rgba(255,184,0,0.3); }
.kpi-value.ok      { color: #44ffbb; text-shadow: 0 0 14px rgba(0,255,159,0.3); }
.kpi-sub {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.59rem;
    color: rgba(0,212,255,0.28);
    margin-top: 0.35rem;
    letter-spacing: 1px;
}
.kpi-icon {
    position: absolute;
    top: 0.8rem; right: 1rem;
    font-size: 1.1rem;
    opacity: 0.18;
}

/* ── SECTION DIVIDERS ── */
.hud-section {
    display: flex;
    align-items: center;
    gap: 0.7rem;
    margin: 2rem 0 0.9rem;
    padding-bottom: 0.45rem;
    border-bottom: 1px solid rgba(0,212,255,0.1);
}
.hud-section-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: #00d4ff;
    white-space: nowrap;
}
.hud-section-line {
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(0,212,255,0.2) 0%, transparent 100%);
}
.hud-section-num {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.58rem;
    color: rgba(0,212,255,0.22);
    letter-spacing: 1px;
}

/* ── ALERT STRIP ── */
.alert-strip {
    background: rgba(255,45,59,0.06);
    border: 1px solid rgba(255,45,59,0.22);
    border-left: 3px solid #ff2d3b;
    padding: 0.5rem 1rem;
    margin-bottom: 1rem;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.67rem;
    letter-spacing: 2px;
    color: #ff6670;
    text-transform: uppercase;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* ── CHART CONTAINERS ── */
.chart-wrap {
    background: #080f17;
    border: 1px solid rgba(0,212,255,0.09);
    padding: 0.3rem;
    position: relative;
}
/* Top-right bracket */
.chart-wrap::before {
    content: '';
    position: absolute;
    top: 5px; right: 5px;
    width: 14px; height: 14px;
    border-top: 1px solid rgba(0,212,255,0.3);
    border-right: 1px solid rgba(0,212,255,0.3);
    pointer-events: none;
    z-index: 10;
}
/* Bottom-left bracket */
.chart-wrap::after {
    content: '';
    position: absolute;
    bottom: 5px; left: 5px;
    width: 14px; height: 14px;
    border-bottom: 1px solid rgba(0,212,255,0.3);
    border-left: 1px solid rgba(0,212,255,0.3);
    pointer-events: none;
    z-index: 10;
}

/* ── SIDEBAR ── */
[data-testid="stSidebar"] {
    background: #060d14 !important;
    border-right: 1px solid rgba(0,212,255,0.1) !important;
}
[data-testid="stSidebar"] * { color: #7ab8cc !important; }
[data-testid="stSidebar"] .stMarkdown h2,
[data-testid="stSidebar"] .stMarkdown h3 {
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.68rem !important;
    letter-spacing: 2.5px !important;
    text-transform: uppercase !important;
    color: rgba(0,212,255,0.55) !important;
}
[data-testid="stSidebar"] hr {
    border-color: rgba(0,212,255,0.1) !important;
}

/* Multiselect tags */
[data-testid="stSidebar"] .stMultiSelect span[data-baseweb="tag"] {
    background: rgba(0,212,255,0.12) !important;
    border: 1px solid rgba(0,212,255,0.25) !important;
}

/* ── BUTTONS ── */
.stButton > button {
    background: rgba(0,212,255,0.08) !important;
    color: #00d4ff !important;
    border: 1px solid rgba(0,212,255,0.3) !important;
    border-radius: 2px !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.7rem !important;
    letter-spacing: 2px !important;
    text-transform: uppercase !important;
    transition: all 0.25s !important;
}
.stButton > button:hover {
    background: rgba(0,212,255,0.16) !important;
    border-color: rgba(0,212,255,0.55) !important;
    box-shadow: 0 0 14px rgba(0,212,255,0.15) !important;
}

/* ── DOWNLOAD BUTTONS ── */
.stDownloadButton > button {
    background: rgba(0,255,159,0.07) !important;
    color: #00ff9f !important;
    border: 1px solid rgba(0,255,159,0.25) !important;
    border-radius: 2px !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.68rem !important;
    letter-spacing: 1.5px !important;
}

/* ── RADIO BUTTONS ── */
.stRadio label {
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.68rem !important;
    letter-spacing: 1.5px !important;
    text-transform: uppercase !important;
    color: #7ab8cc !important;
}

/* ── EXPANDERS ── */
.streamlit-expanderHeader {
    background: #0b1a24 !important;
    border: 1px solid rgba(0,212,255,0.1) !important;
    border-radius: 0 !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.68rem !important;
    letter-spacing: 2px !important;
    color: rgba(0,212,255,0.5) !important;
    text-transform: uppercase !important;
}
.streamlit-expanderContent {
    background: #080f17 !important;
    border: 1px solid rgba(0,212,255,0.07) !important;
    border-top: none !important;
}

/* ── DATAFRAME ── */
[data-testid="stDataFrame"] {
    border: 1px solid rgba(0,212,255,0.1) !important;
}

/* ── FOOTER ── */
.hud-footer {
    margin-top: 2.5rem;
    padding: 0.9rem 1.5rem;
    background: #060d14;
    border-top: 1px solid rgba(0,212,255,0.1);
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.59rem;
    color: rgba(0,212,255,0.25);
    letter-spacing: 1.5px;
    text-align: center;
    text-transform: uppercase;
}

/* ── WARNING / INFO BOXES ── */
.stWarning, .stAlert, [data-testid="stAlert"] {
    background: rgba(255,184,0,0.07) !important;
    border: 1px solid rgba(255,184,0,0.25) !important;
    border-left: 3px solid #ffb800 !important;
    border-radius: 0 !important;
    color: #ffb800 !important;
    font-family: 'Share Tech Mono', monospace !important;
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# HELPERS: HUD Layout base para todos los charts Plotly
# ─────────────────────────────────────────────────────────────────────────────
def hud_layout(h=420, extra=None):
    layout = dict(
        height=h,
        paper_bgcolor=BG_PANEL,
        plot_bgcolor=BG_PANEL,
        font=dict(family='Share Tech Mono', color=FONT_CLR, size=11),
        xaxis=dict(
            gridcolor=GRID_CLR, zerolinecolor=GRID_CLR, linecolor=GRID_CLR,
            tickfont=dict(color=TICK_CLR, family='Share Tech Mono', size=10)
        ),
        yaxis=dict(
            gridcolor=GRID_CLR, zerolinecolor=GRID_CLR, linecolor=GRID_CLR,
            tickfont=dict(color=TICK_CLR, family='Share Tech Mono', size=10)
        ),
        margin=dict(l=16, r=24, t=20, b=20),
        hoverlabel=dict(
            bgcolor='#0b1a24', bordercolor=CYAN,
            font=dict(family='Share Tech Mono', color='#d0eaf8', size=11)
        ),
        legend=dict(
            bgcolor='rgba(0,0,0,0)', bordercolor=GRID_CLR,
            font=dict(color=FONT_CLR, family='Share Tech Mono', size=10),
            orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1
        )
    )
    if extra:
        for k, v in extra.items():
            if isinstance(v, dict) and k in layout and isinstance(layout[k], dict):
                layout[k].update(v)
            else:
                layout[k] = v
    return layout


def risk_color(score):
    if score >= 70:   return RED
    elif score >= 40: return AMBER
    else:             return CYAN


# ─────────────────────────────────────────────────────────────────────────────
# CARGA DE DATOS
# ─────────────────────────────────────────────────────────────────────────────
SOUTH_AMERICA = [
    'Argentina', 'Bolivia', 'Brazil', 'Chile', 'Colombia',
    'Ecuador', 'Guyana', 'Paraguay', 'Peru', 'Suriname',
    'Uruguay', 'Venezuela'
]

@st.cache_data(show_spinner="LOADING ACLED DATA FEED...")
def load_data():
# ── Ajustá esta ruta ──────────────────────────────────────────────────────
    import os
    file_path = os.path.join(os.path.dirname(__file__), "Latin-America-the-Caribbean_aggregated_data_up_to_week_of-2026-05-09.xlsx")
    # ─────────────────────────────────────────────────────────────────────────
    df = pd.read_excel(file_path)
    df.columns = df.columns.str.strip().str.upper()

    required = {'WEEK', 'COUNTRY', 'EVENT_TYPE', 'EVENTS', 'FATALITIES'}
    missing  = required - set(df.columns)
    if missing:
        st.error(f"MISSING COLUMNS: {missing}")
        st.stop()

    df['WEEK'] = pd.to_datetime(df['WEEK'], errors='coerce')
    df = df.dropna(subset=['WEEK'])
    df['YEAR']  = df['WEEK'].dt.year
    df['MONTH'] = df['WEEK'].dt.month

    for col in ['EVENTS', 'FATALITIES']:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)

    return df[df['COUNTRY'].isin(SOUTH_AMERICA)].copy()


try:
    df = load_data()
except FileNotFoundError:
    st.markdown('<div class="alert-strip"><span class="pulse red"></span>FILE NOT FOUND — Verificá la ruta en load_data()</div>', unsafe_allow_html=True)
    st.stop()
except Exception as e:
    st.markdown(f'<div class="alert-strip"><span class="pulse red"></span>LOAD ERROR — {e}</div>', unsafe_allow_html=True)
    st.stop()

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
st.sidebar.markdown("## ⬡ RiskWatch")
st.sidebar.markdown("---")

st.sidebar.markdown("### // Target Countries")
paises_disponibles   = sorted(df['COUNTRY'].unique())
paises_seleccionados = st.sidebar.multiselect(
    "", options=paises_disponibles,
    default=['Argentina', 'Chile', 'Brazil']
)

st.sidebar.markdown("### // Time Range")
min_year = int(df['YEAR'].min())
max_year = int(df['YEAR'].max())
years_seleccionados = st.sidebar.slider("", min_year, max_year, (min_year, max_year))

st.sidebar.markdown("### // Event Types")
tipos_evento = st.sidebar.multiselect(
    "", options=sorted(df['EVENT_TYPE'].unique()),
    default=sorted(df['EVENT_TYPE'].unique())
)

st.sidebar.markdown("---")
with st.sidebar.expander("// RISK INDEX METHODOLOGY"):
    st.markdown("""
    **COMPOSITE FORMULA:**

    `RISK = 0.4·EVT + 0.4·FAT + 0.2·ΔYoY`

    - **EVT** — Total events (normalized)
    - **FAT** — Total fatalities (normalized)
    - **ΔYoY** — Year-over-year change (normalized)

    Min-max normalization per selection.
    Range: 0 (LOW) → 100 (CRITICAL).
    """)

st.sidebar.markdown("---")
st.sidebar.caption(f"FEED: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# ─────────────────────────────────────────────────────────────────────────────
# GUARDIA: validar selecciones
# ─────────────────────────────────────────────────────────────────────────────
if not paises_seleccionados:
    st.markdown('<div class="alert-strip"><span class="pulse amber"></span>SELECT AT LEAST ONE COUNTRY — Panel lateral → Target Countries</div>', unsafe_allow_html=True)
    st.stop()
if not tipos_evento:
    st.markdown('<div class="alert-strip"><span class="pulse amber"></span>SELECT AT LEAST ONE EVENT TYPE</div>', unsafe_allow_html=True)
    st.stop()

# ─────────────────────────────────────────────────────────────────────────────
# FILTRADO
# ─────────────────────────────────────────────────────────────────────────────
df_filtrado = df[
    df['COUNTRY'].isin(paises_seleccionados) &
    df['YEAR'].between(years_seleccionados[0], years_seleccionados[1]) &
    df['EVENT_TYPE'].isin(tipos_evento)
].copy()

# ─────────────────────────────────────────────────────────────────────────────
# CÁLCULO DEL ÍNDICE DE RIESGO  (antes de los KPIs)
# ─────────────────────────────────────────────────────────────────────────────
def calcular_riesgo(df_filt, df_total, paises):
    resultados = []
    for pais in paises:
        sub           = df_filt[df_filt['COUNTRY'] == pais]
        eventos_act   = int(sub['EVENTS'].sum())
        fatal_act     = int(sub['FATALITIES'].sum())

        semanas = sub['WEEK'].unique()
        if len(semanas) > 0:
            semanas_prev = pd.to_datetime([s - pd.DateOffset(years=1) for s in semanas])
            sub_prev     = df_total[(df_total['COUNTRY'] == pais) & (df_total['WEEK'].isin(semanas_prev))]
            if sub_prev.empty:
                rng_min = semanas_prev.min(); rng_max = semanas_prev.max()
                sub_prev = df_total[
                    (df_total['COUNTRY'] == pais) &
                    (df_total['YEAR'].between(rng_min.year, rng_max.year))
                ]
            eventos_prev = int(sub_prev['EVENTS'].sum()) if not sub_prev.empty else 0
            variacion    = (100.0 if eventos_act > 0 else 0.0) if eventos_prev == 0 else \
                           round((eventos_act - eventos_prev) / eventos_prev * 100, 1)
        else:
            variacion = 0.0

        resultados.append({'Pais': pais, 'Eventos': eventos_act,
                           'Fatalidades': fatal_act, 'Variacion_pct': variacion})

    if not resultados:
        return pd.DataFrame()

    df_r = pd.DataFrame(resultados)

    def norm(s):
        mn, mx = s.min(), s.max()
        return s.apply(lambda x: 50.0 if x > 0 else 0.0) if mx == mn \
               else (s - mn) / (mx - mn) * 100

    df_r['Eventos_norm']  = norm(df_r['Eventos'])
    df_r['Fatal_norm']    = norm(df_r['Fatalidades'])
    df_r['Var_norm']      = norm(df_r['Variacion_pct'])
    df_r['Riesgo']        = (
        df_r['Eventos_norm'] * 0.40 +
        df_r['Fatal_norm']   * 0.40 +
        df_r['Var_norm']     * 0.20
    ).round(1)

    return df_r.sort_values('Riesgo', ascending=False).reset_index(drop=True)


df_riesgo = calcular_riesgo(df_filtrado, df, paises_seleccionados)

# ─────────────────────────────────────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────────────────────────────────────
now_str         = datetime.now().strftime('%Y-%m-%d %H:%M UTC')
riesgo_max      = df_riesgo['Riesgo'].max() if not df_riesgo.empty else 0
top_pais        = df_riesgo.iloc[0]['Pais'] if not df_riesgo.empty else "N/A"
status_pill     = ("red", "CRITICAL") if riesgo_max >= 70 else \
                  ("amber", "ELEVATED") if riesgo_max >= 40 else ("green", "NOMINAL")

st.markdown(f"""
<div class="hud-header">
    <div style="display:flex; justify-content:space-between; align-items:flex-start;">
        <div>
            <p class="hud-title">⬡ RISKWATCH // POLITICAL RISK MONITOR</p>
            <p class="hud-sub">ACLED FEED &nbsp;·&nbsp; SOUTH AMERICA &nbsp;·&nbsp; {now_str}</p>
            <div class="hud-pills">
                <span class="hud-pill green"><span class="pulse green"></span>SYSTEM ONLINE</span>
                <span class="hud-pill {status_pill[0]}">{status_pill[1]}</span>
                <span class="hud-pill cyan">TOP RISK: {top_pais} [{riesgo_max:.0f}]</span>
                <span class="hud-pill cyan">{len(paises_seleccionados)} COUNTRIES MONITORED</span>
            </div>
        </div>
        <div style="font-family:'Share Tech Mono',monospace; font-size:0.6rem;
                    color:rgba(0,212,255,0.25); text-align:right; letter-spacing:1px; line-height:1.8;">
            SYS v2.1<br>
            {years_seleccionados[0]}–{years_seleccionados[1]}<br>
            {len(tipos_evento)} TYPES
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# KPI CARDS
# ─────────────────────────────────────────────────────────────────────────────
total_eventos     = df_filtrado['EVENTS'].sum()
total_fatalidades = df_filtrado['FATALITIES'].sum()
paises_con_datos  = df_filtrado['COUNTRY'].nunique()
riesgo_promedio   = df_riesgo['Riesgo'].mean() if not df_riesgo.empty else 0

# Clases de color dinámicas
ev_cls  = "danger" if total_eventos > 5000 else ("warning" if total_eventos > 1000 else "ok")
fat_cls = "danger" if total_fatalidades > 500 else ("warning" if total_fatalidades > 100 else "ok")
rsk_cls = "danger" if riesgo_promedio >= 70 else ("warning" if riesgo_promedio >= 40 else "ok")

st.markdown(f"""
<div class="kpi-grid">
    <div class="kpi-card {ev_cls}">
        <span class="kpi-icon">📊</span>
        <p class="kpi-label">// Total Events</p>
        <p class="kpi-value {ev_cls}">{total_eventos:,.0f}</p>
        <p class="kpi-sub">Accumulated in period</p>
    </div>
    <div class="kpi-card {fat_cls}">
        <span class="kpi-icon">⚠</span>
        <p class="kpi-label">// Fatalities</p>
        <p class="kpi-value {fat_cls}">{total_fatalidades:,.0f}</p>
        <p class="kpi-sub">Registered casualties</p>
    </div>
    <div class="kpi-card">
        <span class="kpi-icon">🌐</span>
        <p class="kpi-label">// Countries w/ Data</p>
        <p class="kpi-value">{paises_con_datos}</p>
        <p class="kpi-sub">Of {len(paises_seleccionados)} monitored</p>
    </div>
    <div class="kpi-card {rsk_cls}">
        <span class="kpi-icon">📈</span>
        <p class="kpi-label">// Avg Risk Index</p>
        <p class="kpi-value {rsk_cls}">{riesgo_promedio:.1f}</p>
        <p class="kpi-sub">Composite 0–100</p>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ─────────────────────────────────────────────────────────────────────────────
# SYS-01: RISK INDEX BAR CHART
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hud-section">
    <span class="hud-section-label">// Risk Index — Country Ranking</span>
    <span class="hud-section-line"></span>
    <span class="hud-section-num">SYS-01</span>
</div>""", unsafe_allow_html=True)

if df_riesgo.empty:
    st.markdown('<div class="alert-strip"><span class="pulse amber"></span>NO DATA — Adjust filters in sidebar</div>', unsafe_allow_html=True)
else:
    bar_colors = [risk_color(v) for v in df_riesgo['Riesgo']]

    fig_bar = go.Figure()
    fig_bar.add_trace(go.Bar(
        x=df_riesgo['Riesgo'], y=df_riesgo['Pais'],
        orientation='h',
        text=[f"{v:.1f}" for v in df_riesgo['Riesgo']],
        textposition='outside',
        textfont=dict(family='Share Tech Mono', color=FONT_CLR, size=11),
        marker=dict(color=bar_colors, opacity=0.80, line=dict(width=0)),
        customdata=list(zip(df_riesgo['Eventos'], df_riesgo['Fatalidades'], df_riesgo['Variacion_pct'])),
        hovertemplate=(
            '<b style="color:#00d4ff">%{y}</b><br>'
            'RISK: <b>%{x:.1f}</b><br>'
            'EVENTS: %{customdata[0]:,}<br>'
            'FATALITIES: %{customdata[1]:,}<br>'
            'YoY: %{customdata[2]:+.1f}%<extra></extra>'
        )
    ))

    h_bar = max(300, len(df_riesgo) * 54)
    fig_bar.update_layout(**hud_layout(h=h_bar, extra={
        'xaxis': dict(gridcolor=GRID_CLR, range=[0, 118],
                      tickfont=dict(color=TICK_CLR, family='Share Tech Mono'),
                      zerolinecolor=GRID_CLR, linecolor=GRID_CLR),
        'yaxis': dict(gridcolor='rgba(0,0,0,0)',
                      tickfont=dict(color='#7ab8cc', family='Share Tech Mono', size=13),
                      zerolinecolor='rgba(0,0,0,0)', linecolor=GRID_CLR),
        'legend': dict(visible=False)
    }))
    # Threshold lines
    fig_bar.add_vline(x=70, line_width=1, line_dash="dot", line_color="rgba(255,45,59,0.35)",
                      annotation_text="CRITICAL",
                      annotation_font=dict(color="rgba(255,45,59,0.55)", size=9, family='Share Tech Mono'))
    fig_bar.add_vline(x=40, line_width=1, line_dash="dot", line_color="rgba(255,184,0,0.3)",
                      annotation_text="ELEVATED",
                      annotation_font=dict(color="rgba(255,184,0,0.45)", size=9, family='Share Tech Mono'))

    st.markdown('<div class="chart-wrap">', unsafe_allow_html=True)
    st.plotly_chart(fig_bar, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    with st.expander("// DATA TABLE — RISK INDEX"):
        st.dataframe(
            df_riesgo[['Pais', 'Eventos', 'Fatalidades', 'Variacion_pct', 'Riesgo']]
            .rename(columns={'Pais': 'COUNTRY', 'Variacion_pct': 'YoY %', 'Riesgo': 'SCORE'}),
            use_container_width=True, hide_index=True
        )

# ─────────────────────────────────────────────────────────────────────────────
# SYS-02: SIGNAL TIMELINE
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hud-section">
    <span class="hud-section-label">// Signal Timeline</span>
    <span class="hud-section-line"></span>
    <span class="hud-section-num">SYS-02</span>
</div>""", unsafe_allow_html=True)

if df_filtrado.empty:
    st.markdown('<div class="alert-strip"><span class="pulse red"></span>NO SIGNAL — Sin datos temporales para el período</div>', unsafe_allow_html=True)
else:
    metrica_ts = st.radio("SIGNAL:", ["Eventos", "Fatalidades"], horizontal=True)
    col_ts     = 'EVENTS' if metrica_ts == "Eventos" else 'FATALITIES'

    df_ts = df_filtrado.groupby(['WEEK', 'COUNTRY', 'EVENT_TYPE'])[col_ts].sum().reset_index()

    fig_line = go.Figure()

    if len(paises_seleccionados) > 1:
        df_ts_agg = df_ts.groupby(['WEEK', 'COUNTRY'])[col_ts].sum().reset_index()
        for i, pais in enumerate(df_ts_agg['COUNTRY'].unique()):
            sub   = df_ts_agg[df_ts_agg['COUNTRY'] == pais].sort_values('WEEK')
            color = HUD_COLORS[i % len(HUD_COLORS)]
            # Hex → RGB tuple para fill
            try:
                r, g, b = tuple(int(color.lstrip('#')[j:j+2], 16) for j in (0, 2, 4))
                fill_c  = f"rgba({r},{g},{b},0.06)"
            except Exception:
                fill_c  = "rgba(0,212,255,0.06)"
            fig_line.add_trace(go.Scatter(
                x=sub['WEEK'], y=sub[col_ts], mode='lines', name=pais,
                line=dict(color=color, width=1.6),
                fill='tozeroy', fillcolor=fill_c
            ))
    else:
        for i, tipo in enumerate(df_ts['EVENT_TYPE'].unique()):
            sub   = df_ts[df_ts['EVENT_TYPE'] == tipo].sort_values('WEEK')
            color = HUD_COLORS[i % len(HUD_COLORS)]
            fig_line.add_trace(go.Scatter(
                x=sub['WEEK'], y=sub[col_ts], mode='lines', name=tipo,
                line=dict(color=color, width=1.4)
            ))

    # Media móvil 4 semanas
    df_ma = df_ts.groupby('WEEK')[col_ts].sum().reset_index().sort_values('WEEK')
    df_ma['MA4'] = df_ma[col_ts].rolling(4, min_periods=1).mean()
    fig_line.add_trace(go.Scatter(
        x=df_ma['WEEK'], y=df_ma['MA4'], mode='lines', name='MA-4W',
        line=dict(dash='dot', color=CYAN, width=2)
    ))

    fig_line.update_layout(**hud_layout(h=420))

    st.markdown('<div class="chart-wrap">', unsafe_allow_html=True)
    st.plotly_chart(fig_line, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# SYS-03: CONFLICT INTENSITY MAP
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hud-section">
    <span class="hud-section-label">// Conflict Intensity Map</span>
    <span class="hud-section-line"></span>
    <span class="hud-section-num">SYS-03</span>
</div>""", unsafe_allow_html=True)

NOMBRE_A_ISO = {
    'Argentina': 'ARG', 'Bolivia': 'BOL', 'Brazil': 'BRA',
    'Chile': 'CHL', 'Colombia': 'COL', 'Ecuador': 'ECU',
    'Guyana': 'GUY', 'Paraguay': 'PRY', 'Peru': 'PER',
    'Suriname': 'SUR', 'Uruguay': 'URY', 'Venezuela': 'VEN'
}

if df_riesgo.empty:
    st.markdown('<div class="alert-strip"><span class="pulse red"></span>NO MAP DATA</div>', unsafe_allow_html=True)
else:
    df_mapa           = df_riesgo.copy()
    df_mapa['ISO_A3'] = df_mapa['Pais'].map(NOMBRE_A_ISO)
    df_mapa           = df_mapa.dropna(subset=['ISO_A3'])

    if df_mapa.empty:
        st.markdown('<div class="alert-strip"><span class="pulse amber"></span>ISO MAPPING ERROR — No countries matched</div>', unsafe_allow_html=True)
    else:
        # Escala HUD oscura: negro → teal → cyan → amber → rojo crítico
        hud_cscale = [
            [0.00, '#050d13'],
            [0.25, '#062535'],
            [0.50, '#004d66'],
            [0.68, '#007b99'],
            [0.82, '#ffb800'],
            [1.00, '#ff2d3b'],
        ]
        fig_map = px.choropleth(
            df_mapa,
            locations='ISO_A3', color='Riesgo',
            hover_name='Pais',
            hover_data={'Eventos': True, 'Fatalidades': True, 'Riesgo': ':.1f', 'ISO_A3': False},
            color_continuous_scale=hud_cscale,
            range_color=[0, 100],
            scope='south america',
            labels={'Riesgo': 'RISK INDEX'}
        )
        fig_map.update_layout(
            geo=dict(
                showframe=False,
                showcoastlines=True, coastlinecolor='rgba(0,212,255,0.18)',
                showland=True,       landcolor='#06111a',
                showlakes=True,      lakecolor='#050d13',
                showocean=True,      oceancolor='#03080e',
                showcountries=True,  countrycolor='rgba(0,212,255,0.18)',
                bgcolor='#03080e',
                projection_type='natural earth'
            ),
            paper_bgcolor=BG_PANEL,
            plot_bgcolor=BG_PANEL,
            margin=dict(l=0, r=0, t=10, b=0),
            height=560,
            font=dict(family='Share Tech Mono', color=FONT_CLR),
            coloraxis_colorbar=dict(
                title=dict(text='RISK', font=dict(color=FONT_CLR, size=9, family='Share Tech Mono')),
                tickfont=dict(color=TICK_CLR, size=9, family='Share Tech Mono'),
                tickvals=[0, 25, 50, 75, 100],
                ticktext=['00 LOW', '25', '50 MED', '75', '100 CRIT'],
                thickness=10, bgcolor=BG_PANEL, bordercolor=GRID_CLR,
                len=0.8
            )
        )
        st.markdown('<div class="chart-wrap">', unsafe_allow_html=True)
        st.plotly_chart(fig_map, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# SYS-04: EVENT TYPE BREAKDOWN
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hud-section">
    <span class="hud-section-label">// Event Type Breakdown</span>
    <span class="hud-section-line"></span>
    <span class="hud-section-num">SYS-04</span>
</div>""", unsafe_allow_html=True)

if not df_filtrado.empty:
    df_comp = df_filtrado.groupby(['COUNTRY', 'EVENT_TYPE'])['EVENTS'].sum().reset_index()
    fig_comp = px.bar(
        df_comp, x='COUNTRY', y='EVENTS', color='EVENT_TYPE',
        barmode='stack',
        labels={'EVENTS': 'EVENTS', 'COUNTRY': 'COUNTRY', 'EVENT_TYPE': 'TYPE'},
        color_discrete_sequence=HUD_COLORS
    )
    fig_comp.update_layout(**hud_layout(h=400, extra={
        'xaxis': dict(gridcolor='rgba(0,0,0,0)', tickfont=dict(color='#7ab8cc', family='Share Tech Mono'),
                      zerolinecolor=GRID_CLR, linecolor=GRID_CLR),
    }))
    st.markdown('<div class="chart-wrap">', unsafe_allow_html=True)
    st.plotly_chart(fig_comp, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# EXPORT
# ─────────────────────────────────────────────────────────────────────────────
with st.expander("// EXPORT DATA"):
    col_a, col_b = st.columns(2)
    with col_a:
        st.download_button("⬇ RAW DATA (CSV)",
            df_filtrado.to_csv(index=False).encode('utf-8'),
            "riskwatch_raw.csv", "text/csv")
    with col_b:
        if not df_riesgo.empty:
            st.download_button("⬇ RISK INDEX (CSV)",
                df_riesgo.to_csv(index=False).encode('utf-8'),
                "riskwatch_index.csv", "text/csv")
    st.dataframe(df_filtrado.head(200), use_container_width=True)

# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="hud-footer">
    SOURCE: ACLED (Armed Conflict Location & Event Data) &nbsp;//&nbsp;
    RISKWATCH v2.1 &nbsp;//&nbsp; ENGINE: Streamlit + Plotly &nbsp;//&nbsp;
    INDEX FORMULA: 40/40/20 WEIGHTED COMPOSITE &nbsp;//&nbsp;
    {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}
</div>
""", unsafe_allow_html=True)