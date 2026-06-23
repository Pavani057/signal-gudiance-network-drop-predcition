import pandas as pd
import random
from datetime import datetime, timedelta

data = []

lat, lon = 17.38, 78.48   # starting point
time = datetime.now()

signal = -60  # start strong signal

for i in range(500):
    # simulate movement
    lat += random.uniform(0.0001, 0.0005)
    lon += random.uniform(0.0001, 0.0005)

    # simulate signal drop
    signal += random.uniform(-1.5, -0.2)

    # speed variation
    speed = random.randint(10, 60)

    # drop condition
    will_drop = 1 if signal <= -90 else 0

    data.append([
        round(lat, 6),
        round(lon, 6),
        round(signal, 2),
        speed,
        time.strftime("%Y-%m-%d %H:%M:%S"),
        will_drop
    ])

    time += timedelta(seconds=5)

df = pd.DataFrame(data, columns=[
    "lat", "lon", "signal_strength",
    "speed_kmh", "timestamp", "drop"
])

df.to_csv("data.csv", index=False)

print("✅ Realistic data.csv generated!")