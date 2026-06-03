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
# DRIVER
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
# CURRENT RACE CONDITIONS
# -----------------------------------

current_tyre_age = tyre_life.iloc[-1]

current_lap_time = lap_times.iloc[-1]

# Example strategy conditions
gap_behind = 25      # seconds
pit_loss = 22        # pit stop time loss

# -----------------------------------
# SIMULATION
# -----------------------------------

print("\n===== WHAT-IF STRATEGY SIMULATION =====\n")

print(f"Driver: {driver}")

print(f"Current Tire Age: {current_tyre_age}")

print(f"Current Lap Time: {current_lap_time:.3f}")

print(f"Degradation Rate: {slope:.4f}")

print(f"Gap Behind: {gap_behind}s")

print(f"Estimated Pit Loss: {pit_loss}s")

# -----------------------------------
# PIT OUTCOME
# -----------------------------------

remaining_gap = gap_behind - pit_loss

print(f"\nRemaining Gap After Pit: {remaining_gap:.2f}s")

# -----------------------------------
# STRATEGY DECISION
# -----------------------------------

if remaining_gap > 5:

    print("\n✅ SAFE PIT STOP")

    print("Driver likely retains position.")

elif remaining_gap > 0:

    print("\n⚠️ RISKY PIT STOP")

    print("Position may be contested after rejoin.")

else:

    print("\n🚨 PIT STOP NOT RECOMMENDED")

    print("Driver will likely lose position.")

# -----------------------------------
# UNDERCUT POTENTIAL
# -----------------------------------

if slope > 0.03:

    print("\n🔥 HIGH UNDERCUT POTENTIAL")

    print("Fresh tires could create major pace advantage.")

elif slope > 0.015:

    print("\n⚡ MODERATE UNDERCUT POTENTIAL")

else:

    print("\n➖ LOW UNDERCUT POTENTIAL")