import fastf1
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from sklearn.preprocessing import LabelEncoder

# -----------------------------------
# ENABLE CACHE
# -----------------------------------

fastf1.Cache.enable_cache('cache')

# -----------------------------------
# LOAD SESSION
# -----------------------------------

session = fastf1.get_session(2024, 'Monza', 'R')
session.load()

# -----------------------------------
# GET LAPS
# -----------------------------------

laps = session.laps.pick_quicklaps()

# -----------------------------------
# SELECT IMPORTANT COLUMNS
# -----------------------------------

df = laps[[
    'Driver',
    'Compound',
    'TyreLife',
    'LapNumber',
    'LapTime'
]].copy()

# -----------------------------------
# CLEAN DATA
# -----------------------------------

df.dropna(inplace=True)

# Convert lap time to seconds
df['LapTimeSeconds'] = df['LapTime'].dt.total_seconds()

# -----------------------------------
# ENCODE TIRE COMPOUNDS
# -----------------------------------

encoder = LabelEncoder()

df['Compound'] = encoder.fit_transform(
    df['Compound']
)

# -----------------------------------
# FEATURES & TARGET
# -----------------------------------

X = df[[
    'Compound',
    'TyreLife',
    'LapNumber'
]]

y = df['LapTimeSeconds']

# -----------------------------------
# TRAIN TEST SPLIT
# -----------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# -----------------------------------
# MODEL
# -----------------------------------

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# -----------------------------------
# PREDICTIONS
# -----------------------------------

predictions = model.predict(X_test)

# -----------------------------------
# EVALUATION
# -----------------------------------

mae = mean_absolute_error(
    y_test,
    predictions
)

print("\n===== MODEL RESULTS =====\n")

print(f"Mean Absolute Error: {mae:.3f} seconds")

# -----------------------------------
# TEST PREDICTION
# -----------------------------------

sample_prediction = model.predict([
    [1, 15, 30]
])

print("\n===== SAMPLE PREDICTION =====")

print(
    f"Predicted Lap Time: "
    f"{sample_prediction[0]:.3f} seconds"
)