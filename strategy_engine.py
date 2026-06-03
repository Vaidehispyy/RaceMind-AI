import fastf1
import numpy as np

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
# SELECT DRIVER
# -----------------------------------

driver = 'VER'

laps = session.laps.pick_driver(driver)

laps = laps.pick_quicklaps()

# -----------------------------------
# DATA
# -----------------------------------

tyre_life = laps['TyreLife']

lap_times = laps['LapTime'].dt.total_seconds()

# -----------------------------------
# DEGRADATION MODEL
# -----------------------------------

slope, intercept = np.polyfit(
    tyre_life,
    lap_times,
    1
)

# -----------------------------------
# CURRENT VALUES
# -----------------------------------

current_tyre_age = tyre_life.iloc[-1]

current_lap_time = lap_times.iloc[-1]

# -----------------------------------
# STRATEGY LOGIC
# -----------------------------------

print("\n===== RACE STRATEGY REPORT =====\n")

print(f"Driver: {driver}")

print(f"Current Tire Age: {current_tyre_age}")

print(f"Latest Lap Time: {current_lap_time:.3f}")

print(f"Degradation Slope: {slope:.4f}")

# -----------------------------------
# PIT RECOMMENDATION
# -----------------------------------

if current_tyre_age > 20 and slope > 0.03:

    print("\n🚨 PIT STOP RECOMMENDED")

    print("Reason: High tire degradation detected.")

elif current_tyre_age > 15 and slope > 0.015:

    print("\n⚠️ PIT WINDOW OPEN")

    print("Strategy team should prepare stop.")

else:

    print("\n✅ STAY OUT")

    print("Tire performance still acceptable.")
    