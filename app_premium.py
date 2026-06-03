import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="RaceMind AI",
    page_icon="🏎️",
    layout="wide"
)

# =====================================================
# APPLE-STYLE MINIMAL CSS
# =====================================================

st.markdown("""
<style>

/* =====================================================
BACKGROUND
===================================================== */

.stApp {

    background:
    linear-gradient(
        135deg,
        #f8fafc,
        #eef2f7,
        #e8edf5
    );

    color: #111827;
}

/* =====================================================
REMOVE STREAMLIT DEFAULTS
===================================================== */

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* =====================================================
SIDEBAR
===================================================== */

section[data-testid="stSidebar"] {

    background:
    rgba(255,255,255,0.65);

    backdrop-filter: blur(20px);

    border-right:
    1px solid rgba(255,255,255,0.35);
}

/* =====================================================
METRIC CARDS
===================================================== */

div[data-testid="metric-container"] {

    background:
    rgba(255,255,255,0.55);

    border:
    1px solid rgba(255,255,255,0.4);

    padding: 24px;

    border-radius: 24px;

    backdrop-filter: blur(20px);

    box-shadow:
    0 8px 32px rgba(15,23,42,0.08);

    transition:
    all 0.3s ease;
}

div[data-testid="metric-container"]:hover {

    transform:
    translateY(-4px);

    box-shadow:
    0 12px 40px rgba(15,23,42,0.12);
}

/* =====================================================
BUTTONS
===================================================== */

.stButton > button {

    width: 100%;

    background:
    linear-gradient(
        135deg,
        #111827,
        #1f2937
    );

    color: white;

    border: none;

    border-radius: 16px;

    padding: 14px;

    font-weight: 600;

    transition:
    all 0.3s ease;
}

.stButton > button:hover {

    transform:
    scale(1.02);

    background:
    linear-gradient(
        135deg,
        #1f2937,
        #374151
    );
}

/* =====================================================
HEADINGS
===================================================== */

h1 {

    color: #111827;

    font-size: 3.2rem;

    font-weight: 800;

    letter-spacing: -1px;
}

h2, h3 {

    color: #111827;
}

/* =====================================================
TEXT
===================================================== */

p, label, span {

    color:
    #4b5563;
}

/* =====================================================
SELECT BOXES
===================================================== */

div[data-baseweb="select"] {

    background:
    rgba(255,255,255,0.65);

    border-radius: 16px;

    border:
    1px solid rgba(255,255,255,0.4);
}

/* =====================================================
PLOTLY CHARTS
===================================================== */

.js-plotly-plot {

    border-radius: 24px;

    overflow: hidden;

    background:
    rgba(255,255,255,0.55);

    backdrop-filter: blur(20px);

    box-shadow:
    0 8px 32px rgba(15,23,42,0.08);
}

/* =====================================================
DATAFRAME
===================================================== */

[data-testid="stDataFrame"] {

    background:
    rgba(255,255,255,0.6);

    border-radius: 20px;

    overflow: hidden;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# HERO SECTION
# =====================================================

st.title("🏎️ RaceMind AI")

st.subheader(
    "AI-Powered Formula 1 Strategy Intelligence"
)

st.markdown("---")

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("Race Control")

driver = st.sidebar.selectbox(
    "Select Driver",
    [
        "Max Verstappen",
        "Lewis Hamilton",
        "Charles Leclerc",
        "Lando Norris"
    ]
)

team_colors = {
    "Max Verstappen": "#3b82f6",
    "Lewis Hamilton": "#10b981",
    "Charles Leclerc": "#ef4444",
    "Lando Norris": "#f97316"
}

team_color = team_colors[driver]

# =====================================================
# DRIVER CARD
# =====================================================

st.markdown(f"""
<div style="
background: rgba(255,255,255,0.55);
padding: 30px;
border-radius: 28px;
backdrop-filter: blur(20px);
box-shadow: 0 8px 32px rgba(15,23,42,0.08);
margin-bottom: 20px;
">

<h2 style='margin-bottom:0;'>{driver}</h2>

<p style='font-size:18px; margin-top:8px;'>
Elite AI Strategy Profile
</p>

</div>
""", unsafe_allow_html=True)

# =====================================================
# METRICS
# =====================================================

m1, m2, m3, m4 = st.columns(4)

m1.metric("Current Pace", "1:24.582")
m2.metric("Tire Age", "18 laps")
m3.metric("Undercut Chance", "72%")
m4.metric("Risk Score", "LOW")

# =====================================================
# DATA
# =====================================================

laps = np.arange(1, 31)

lap_times = (
    84
    + np.random.normal(0, 0.25, 30)
    + np.linspace(0, 1.0, 30)
)

# =====================================================
# TELEMETRY CHART
# =====================================================

st.markdown("---")

st.subheader("Telemetry Analysis")

fig1 = px.line(
    x=laps,
    y=lap_times
)

fig1.update_traces(
    line=dict(
        color=team_color,
        width=4
    )
)

fig1.update_layout(

    title="Lap Pace Evolution",

    paper_bgcolor='rgba(0,0,0,0)',

    plot_bgcolor='rgba(0,0,0,0)',

    font_color='#111827',

    xaxis=dict(showgrid=False),

    yaxis=dict(
        gridcolor='rgba(0,0,0,0.05)'
    )
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# =====================================================
# TIRE DEGRADATION
# =====================================================

st.subheader("Tire Degradation")

tyre_age = np.arange(1, 31)

degradation = (
    84
    + tyre_age * 0.05
    + np.random.normal(0, 0.12, 30)
)

fig2 = go.Figure()

fig2.add_trace(go.Scatter(
    x=tyre_age,
    y=degradation,
    mode='lines+markers',
    line=dict(
        color=team_color,
        width=4
    ),
    marker=dict(size=7)
))

fig2.update_layout(

    title="Tire Performance Curve",

    paper_bgcolor='rgba(0,0,0,0)',

    plot_bgcolor='rgba(0,0,0,0)',

    font_color='#111827',

    xaxis=dict(showgrid=False),

    yaxis=dict(
        gridcolor='rgba(0,0,0,0.05)'
    )
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# =====================================================
# STRATEGY RISK
# =====================================================

st.subheader("Strategy Risk")

fig_gauge = go.Figure(go.Indicator(
    mode="gauge+number",
    value=34,

    title={'text': "Risk Score"},

    gauge={

        'axis': {'range': [0, 100]},

        'bar': {'color': team_color},

        'steps': [
            {'range': [0, 35], 'color': "#d1fae5"},
            {'range': [35, 70], 'color': "#fef3c7"},
            {'range': [70, 100], 'color': "#fee2e2"}
        ]
    }
))

fig_gauge.update_layout(

    paper_bgcolor='rgba(0,0,0,0)',

    font_color='#111827'
)

st.plotly_chart(
    fig_gauge,
    use_container_width=True
)

# =====================================================
# MONTE CARLO
# =====================================================

st.markdown("---")

st.subheader("Monte Carlo Simulator")

pit_lap = st.slider(
    "Pit Lap",
    5,
    40,
    22
)

simulations = st.slider(
    "Simulations",
    100,
    5000,
    1000
)

if st.button("Run Simulation"):

    race_times = np.random.normal(
        5100,
        25,
        simulations
    )

    fig3 = px.histogram(
        race_times,
        nbins=30
    )

    fig3.update_traces(
        marker_color=team_color
    )

    fig3.update_layout(

        title="Race Outcome Distribution",

        paper_bgcolor='rgba(0,0,0,0)',

        plot_bgcolor='rgba(0,0,0,0)',

        font_color='#111827'
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    st.success(
        "Simulation completed successfully."
    )

# =====================================================
# STRATEGY TABLE
# =====================================================

st.markdown("---")

st.subheader("Strategy Comparison")

strategy_df = pd.DataFrame({

    "Strategy": [
        "1 Stop",
        "2 Stop",
        "Aggressive",
        "Conservative"
    ],

    "Predicted Finish": [
        "P1",
        "P3",
        "P2",
        "P4"
    ],

    "Risk": [
        "Low",
        "Medium",
        "High",
        "Low"
    ]
})

st.dataframe(
    strategy_df,
    use_container_width=True
)

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown("""
<div style='text-align:center;'>

<p>
RaceMind AI • Telemetry • Strategy Intelligence
</p>

</div>
""", unsafe_allow_html=True)