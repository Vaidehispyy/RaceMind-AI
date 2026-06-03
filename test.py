import fastf1

# Enable cache
fastf1.Cache.enable_cache('cache')

# Load session
session = fastf1.get_session(2024, 'Monza', 'R')

# Download race data
session.load()

# Get laps data
laps = session.laps

# Show important columns
print(laps[['Driver', 'LapTime', 'Compound', 'TyreLife']].head())