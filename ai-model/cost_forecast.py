import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Load CSV
df = pd.read_csv("data/aws_cost_data.csv")

# Create day numbers
df["day"] = range(len(df))

X = df[["day"]]
y = df["cost"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict next 30 days
future_days = np.arange(len(df), len(df) + 30).reshape(-1, 1)

predictions = model.predict(future_days)

# Print forecast
print("\nNext 30 Day Forecast\n")

for i, cost in enumerate(predictions, start=1):
    print(f"Day +{i}: ${cost:.2f}")

# Plot graph
plt.figure(figsize=(10, 5))

plt.plot(df["day"], y, label="Historical Cost")

plt.plot(
    future_days,
    predictions,
    label="Forecast"
)

plt.xlabel("Days")
plt.ylabel("Cost ($)")
plt.title("AWS Cost Forecast")

plt.legend()

plt.savefig("ai-model/cost_forecast.png")

print("\nForecast graph saved:")
print("ai-model/cost_forecast.png")
