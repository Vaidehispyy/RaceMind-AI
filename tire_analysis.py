import fastf1
import matplotlib.pyplot as plt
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
# PICK DRIVER
# -----------------------------------

driver = 'VER'

laps = session.laps.pick_driver(driver)

# Remove pit laps
laps = laps.pick_quicklaps()

# -----------------------------------
# GET DATA
# -----------------------------------

tyre_life = laps['TyreLife']
lap_times = laps['LapTime'].dt.total_seconds()

# -----------------------------------
# LINEAR FIT
# -----------------------------------

slope, intercept = np.polyfit(
    tyre_life,
    lap_times,
    1
)

# -----------------------------------
# PREDICTED LINE
# -----------------------------------

predicted = slope * tyre_life + intercept

# -----------------------------------
# PLOT
# -----------------------------------

plt.figure(figsize=(10, 6))

plt.scatter(
    tyre_life,
    lap_times,
    label='Actual Lap Times'
)

plt.plot(
    tyre_life,
    predicted,
    linewidth=3,
    label='Degradation Trend'
)

plt.title(f"{driver} Tire Degradation")

plt.xlabel("Tire Age (laps)")
plt.ylabel("Lap Time (seconds)")

plt.legend()
plt.grid(True)

plt.show()

# -----------------------------------
# PRINT INSIGHTS
# -----------------------------------

print(f"Degradation Slope: {slope:.4f}")

if slope > 0:
    print("Lap times are increasing -> tire degradation detected.")
else:
    print("Stable tire performance.")