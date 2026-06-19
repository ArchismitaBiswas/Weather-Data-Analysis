import pandas as pd
import random
from datetime import datetime, timedelta

cities = [
    "Kolkata",
    "Delhi",
    "Mumbai",
    "Chennai",
    "Bangalore"
]

data = []

start_date = datetime(2024, 1, 1)

for i in range(2000):

    date = start_date + timedelta(days=i)

    city = random.choice(cities)

    humidity = random.randint(40, 95)

    rainfall = round(random.uniform(0, 150), 1)

    wind_speed = round(random.uniform(2, 25), 1)

    temperature = round(
        42
        - (humidity * 0.12)
        - (rainfall * 0.03)
        - (wind_speed * 0.15)
        + random.uniform(-2, 2),1)

    data.append([
        date.strftime("%Y-%m-%d"),
        city,
        temperature,
        humidity,
        rainfall,
        wind_speed
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Date",
        "City",
        "Temperature",
        "Humidity",
        "Rainfall",
        "Wind Speed"
    ]
)

df.to_csv(
    "data/weather_data.csv",
    index=False
)

print("Weather dataset generated successfully!")