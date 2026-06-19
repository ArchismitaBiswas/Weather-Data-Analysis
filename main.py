from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score


import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/weather_data.csv")

print("\n===== WEATHER DATA ANALYSIS =====\n")

average_temperature = df["Temperature"].mean()

print(
    "Average Temperature:",
    round(average_temperature, 2)
)

monthly_rainfall = (
    df.groupby(
        pd.to_datetime(df["Date"]).dt.month
    )["Rainfall"]
    .mean()
)

print("\nMonthly Rainfall:\n")
print(monthly_rainfall)

highest_temp = df["Temperature"].max()

lowest_temp = df["Temperature"].min()

print(
    "\nHighest Temperature:",
    highest_temp
)

print(
    "Lowest Temperature:",
    lowest_temp
)

#Temperature Trend Visualization
plt.figure(figsize=(10,5))

df["Temperature"].head(100).plot()

plt.title("Temperature Trend")

plt.savefig(
    "charts/temperature_trend.png"
)

plt.show()


#Monthly Rainfall Visualization
plt.figure(figsize=(8,5))

monthly_rainfall.plot(kind="bar")

plt.title("Monthly Rainfall Analysis")

plt.savefig(
    "charts/monthly_rainfall.png"
)

plt.show()


#Humidity vs Temperature Visualization
plt.figure(figsize=(8,5))

plt.scatter(
    df["Humidity"],
    df["Temperature"]
)

plt.xlabel("Humidity")

plt.ylabel("Temperature")

plt.title(
    "Humidity vs Temperature"
)

plt.savefig(
    "charts/humidity_vs_temperature.png"
)

plt.show()


with open(
    "reports/weather_report.txt",
    "w",
    encoding="utf-8"
) as report:

    report.write(
        "WEATHER DATA ANALYSIS REPORT\n\n"
    )

    report.write(
        f"Average Temperature: {round(average_temperature,2)}\n\n"
    )

    report.write(
        f"Highest Temperature: {highest_temp}\n"
    )

    report.write(
        f"Lowest Temperature: {lowest_temp}\n\n"
    )

    report.write(
        "MONTHLY RAINFALL\n\n"
    )

    report.write(
        str(monthly_rainfall)
    )



#Features
X = df[
    ["Humidity", "Rainfall", "Wind Speed"]
]

y = df["Temperature"]   

#Train Model
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

score = r2_score(y_test, predictions)

print("\n===== MACHINE LEARNING MODEL =====")
print("R² Score:", round(score, 2))