import numpy as np
import matplotlib.pyplot as plt

# -----------------------------------
# SIMULATION SETTINGS
# -----------------------------------

num_simulations = 1000

# Base values
base_lap_time = 85

# Tire degradation per lap
degradation = 0.04

# Pit stop loss
pit_loss = 22

# Total race laps
total_laps = 53

# -----------------------------------
# STORE RESULTS
# -----------------------------------

race_times = []

# -----------------------------------
# MONTE CARLO LOOP
# -----------------------------------

for sim in range(num_simulations):

    total_time = 0

    tyre_age = 0

    for lap in range(total_laps):

        tyre_age += 1

        # Tire degradation effect
        lap_time = (
            base_lap_time
            + degradation * tyre_age
        )

        # Random variability
        random_noise = np.random.normal(
            0,
            0.5
        )

        lap_time += random_noise

        total_time += lap_time

        # Example pit stop
        if lap == 25:

            total_time += pit_loss

            tyre_age = 0

    race_times.append(total_time)

# -----------------------------------
# RESULTS
# -----------------------------------

average_time = np.mean(race_times)

best_time = np.min(race_times)

worst_time = np.max(race_times)

print("\n===== MONTE CARLO RESULTS =====\n")

print(f"Simulations: {num_simulations}")

print(f"Average Race Time: {average_time:.2f}")

print(f"Best Race Time: {best_time:.2f}")

print(f"Worst Race Time: {worst_time:.2f}")

# -----------------------------------
# HISTOGRAM
# -----------------------------------

plt.figure(figsize=(10, 6))

plt.hist(
    race_times,
    bins=30
)

plt.title(
    "Monte Carlo Race Simulation"
)

plt.xlabel("Race Time")

plt.ylabel("Frequency")

plt.grid(True)

plt.show()