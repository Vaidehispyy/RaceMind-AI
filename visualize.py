import fastf1
import matplotlib.pyplot as plt

# Enable cache
fastf1.Cache.enable_cache('cache')

# Load session
session = fastf1.get_session(2024, 'Monza', 'R')
session.load()

# Pick Verstappen laps
laps = session.laps.pick_driver('VER')

# Convert lap times into seconds
lap_times = laps['LapTime'].dt.total_seconds()

# Create graph
plt.figure(figsize=(10, 5))

plt.plot(lap_times, marker='o')

plt.title("Verstappen Lap Times - Monza 2024")
plt.xlabel("Lap Number")
plt.ylabel("Lap Time (seconds)")

plt.grid(True)

plt.show()