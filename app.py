import streamlit as st
import fastf1
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="RaceMind AI",
    layout="wide"
)

# =========================================================
# TITLE
# =========================================================

st.title("🏎️ RaceMind AI")
st.subheader("AI-Powered F1 Strategy Platform")

# =========================================================
# ENABLE CACHE
# =========================================================

fastf1.Cache.enable_cache('cache')

# =========================================================
# LOAD SESSION
# =========================================================

@st.cache_data
def load_session():

    session = fastf1.get_session(
        2024,
        'Monza',
        'R'
    )

    session.load()

    return session

session = load_session()

# =========================================================
# LOAD LAPS
# =========================================================

laps = session.laps.pick_quicklaps()

# =========================================================
# DATAFRAME
# =========================================================

df = laps[[
    'Driver',
    'Compound',
    'TyreLife',
    'LapNumber',
    'LapTime'
]].copy()

df.dropna(inplace=True)

# Convert lap time to seconds
df['LapTimeSeconds'] = (
    df['LapTime']
    .dt.total_seconds()
)

# =========================================================
# ENCODE COMPOUNDS
# =========================================================

encoder = LabelEncoder()

df['CompoundEncoded'] = encoder.fit_transform(
    df['Compound']
)

# =========================================================
# ML FEATURES
# =========================================================

X = df[[
    'CompoundEncoded',
    'TyreLife',
    'LapNumber'
]]

y = df['LapTimeSeconds']

# =========================================================
# TRAIN MODEL
# =========================================================

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# =========================================================
# DRIVER NAME MAPPING
# =========================================================

driver_map = {
    'VER': 'Max Verstappen',
    'PER': 'Sergio Perez',
    'HAM': 'Lewis Hamilton',
    'RUS': 'George Russell',
    'LEC': 'Charles Leclerc',
    'SAI': 'Carlos Sainz',
    'NOR': 'Lando Norris',
    'PIA': 'Oscar Piastri',
    'ALO': 'Fernando Alonso',
    'STR': 'Lance Stroll',
    'GAS': 'Pierre Gasly',
    'OCO': 'Esteban Ocon',
    'ALB': 'Alexander Albon',
    'SAR': 'Logan Sargeant',
    'TSU': 'Yuki Tsunoda',
    'RIC': 'Daniel Ricciardo',
    'BOT': 'Valtteri Bottas',
    'ZHO': 'Zhou Guanyu',
    'MAG': 'Kevin Magnussen',
    'HUL': 'Nico Hulkenberg'
}

# =========================================================
# DRIVER DROPDOWN
# =========================================================

selected_name = st.selectbox(
    "Select Driver",
    list(driver_map.values())
)

# Convert full name back to abbreviation
driver = list(driver_map.keys())[
    list(driver_map.values()).index(selected_name)
]

# =========================================================
# DRIVER LAPS
# =========================================================

driver_laps = session.laps.pick_driver(driver)

driver_laps = driver_laps.pick_quicklaps()

# =========================================================
# LAP TIMES
# =========================================================

lap_times = (
    driver_laps['LapTime']
    .dt.total_seconds()
)

tyre_life = driver_laps['TyreLife']

# =========================================================
# DEGRADATION MODEL
# =========================================================

slope, intercept = np.polyfit(
    tyre_life,
    lap_times,
    1
)

predicted_line = (
    slope * tyre_life + intercept
)

# =========================================================
# CHART LAYOUT
# =========================================================

col1, col2 = st.columns(2)

# =========================================================
# LAP TIME ANALYSIS
# =========================================================

with col1:

    st.subheader("📈 Lap Time Analysis")

    fig1, ax1 = plt.subplots(
        figsize=(8, 5)
    )

    ax1.plot(
        lap_times,
        marker='o'
    )

    ax1.set_title(
        f"{selected_name} Lap Times"
    )

    ax1.set_xlabel(
        "Lap Number"
    )

    ax1.set_ylabel(
        "Lap Time (seconds)"
    )

    ax1.grid(True)

    st.pyplot(fig1)

# =========================================================
# TIRE DEGRADATION
# =========================================================

with col2:

    st.subheader("🛞 Tire Degradation")

    fig2, ax2 = plt.subplots(
        figsize=(8, 5)
    )

    ax2.scatter(
        tyre_life,
        lap_times,
        label='Actual'
    )

    ax2.plot(
        tyre_life,
        predicted_line,
        linewidth=3,
        label='Trend'
    )

    ax2.set_title(
        f"{selected_name} Tire Degradation"
    )

    ax2.set_xlabel(
        "Tire Age"
    )

    ax2.set_ylabel(
        "Lap Time"
    )

    ax2.legend()

    ax2.grid(True)

    st.pyplot(fig2)

# =========================================================
# ML PREDICTION SECTION
# =========================================================

st.markdown("---")

st.subheader("🤖 AI Lap Time Predictor")

compound = st.selectbox(
    "Select Tire Compound",
    ['SOFT', 'MEDIUM', 'HARD']
)

compound_encoded = encoder.transform(
    [compound]
)[0]

input_tyre_age = st.slider(
    "Tire Age",
    1,
    40,
    15
)

input_lap_number = st.slider(
    "Lap Number",
    1,
    70,
    30
)

# =========================================================
# ML PREDICTION
# =========================================================

prediction = model.predict([[
    compound_encoded,
    input_tyre_age,
    input_lap_number
]])

predicted_lap = prediction[0]

# =========================================================
# DISPLAY RESULT
# =========================================================

st.metric(
    "Predicted Lap Time",
    f"{predicted_lap:.3f} seconds"
)

# =========================================================
# AI STRATEGY INSIGHT
# =========================================================

st.subheader("🧠 AI Strategy Insight")

if predicted_lap > 90:

    st.error(
        "🚨 High degradation detected. Pit stop recommended."
    )

elif predicted_lap > 86:

    st.warning(
        "⚠️ Performance dropping. Monitor tire condition."
    )

else:

    st.success(
        "✅ Good pace. Continue current stint."
    )

# =========================================================
# UNDERCUT ANALYSIS
# =========================================================

st.subheader("⚡ Undercut Potential")

if slope > 0.03:

    st.success(
        "🔥 High undercut opportunity"
    )

elif slope > 0.015:

    st.warning(
        "⚡ Moderate undercut potential"
    )

else:

    st.info(
        "➖ Low undercut potential"
    )

# =========================================================
# STRATEGY METRICS
# =========================================================

st.subheader("📊 Strategy Metrics")

m1, m2, m3 = st.columns(3)

m1.metric(
    "Degradation Slope",
    f"{slope:.4f}"
)

m2.metric(
    "Current Tire Age",
    f"{int(tyre_life.iloc[-1])}"
)

m3.metric(
    "Predicted Pace",
    f"{predicted_lap:.2f}s"
)

# =========================================================
# MONTE CARLO SIMULATION
# =========================================================

st.markdown("---")

st.title("🎲 Monte Carlo Race Simulation")

# =========================================================
# USER INPUTS
# =========================================================

pit_lap = st.slider(
    "Pit Lap",
    5,
    50,
    25
)

degradation_rate = st.slider(
    "Tire Degradation Rate",
    0.01,
    0.10,
    0.04
)

pit_loss = st.slider(
    "Pit Stop Loss (seconds)",
    15,
    30,
    22
)

num_simulations = st.slider(
    "Number of Simulations",
    100,
    5000,
    1000
)

# =========================================================
# CONSTANTS
# =========================================================

base_lap_time = 85

total_laps = 53

# =========================================================
# RUN SIMULATION
# =========================================================

if st.button("Run Monte Carlo Simulation"):

    race_times = []

    # -----------------------------------------------------
    # MONTE CARLO LOOP
    # -----------------------------------------------------

    for sim in range(num_simulations):

        total_time = 0

        tyre_age_mc = 0

        for lap in range(total_laps):

            tyre_age_mc += 1

            # Tire degradation effect
            lap_time = (
                base_lap_time
                + degradation_rate * tyre_age_mc
            )

            # Random variability
            random_noise = np.random.normal(
                0,
                0.5
            )

            lap_time += random_noise

            total_time += lap_time

            # PIT STOP
            if lap == pit_lap:

                total_time += pit_loss

                tyre_age_mc = 0

        race_times.append(total_time)

    # =====================================================
    # RESULTS
    # =====================================================

    average_time = np.mean(race_times)

    best_time = np.min(race_times)

    worst_time = np.max(race_times)

    std_dev = np.std(race_times)

    # =====================================================
    # RESULT METRICS
    # =====================================================

    st.subheader("📊 Simulation Results")

    r1, r2, r3, r4 = st.columns(4)

    r1.metric(
        "Average Time",
        f"{average_time:.2f}s"
    )

    r2.metric(
        "Best Time",
        f"{best_time:.2f}s"
    )

    r3.metric(
        "Worst Time",
        f"{worst_time:.2f}s"
    )

    r4.metric(
        "Risk (Std Dev)",
        f"{std_dev:.2f}"
    )

    # =====================================================
    # STRATEGY INSIGHT
    # =====================================================

    st.subheader("🧠 Strategy Analysis")

    if std_dev < 3:

        st.success(
            "✅ Stable strategy with low risk."
        )

    elif std_dev < 6:

        st.warning(
            "⚠️ Moderate strategy risk."
        )

    else:

        st.error(
            "🚨 High-risk aggressive strategy."
        )

    # =====================================================
    # HISTOGRAM
    # =====================================================

    st.subheader("📈 Race Outcome Distribution")

    fig3, ax3 = plt.subplots(
        figsize=(10, 5)
    )

    ax3.hist(
        race_times,
        bins=30
    )

    ax3.set_title(
        "Monte Carlo Race Simulation"
    )

    ax3.set_xlabel(
        "Race Time"
    )

    ax3.set_ylabel(
        "Frequency"
    )

    ax3.grid(True)

    st.pyplot(fig3)

# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown(
    "🏁 Built with FastF1 + Scikit-learn + Streamlit + NumPy"
)