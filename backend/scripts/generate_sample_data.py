import pandas as pd
import random
from datetime import datetime, timedelta

days = 90

start_date = datetime.now() - timedelta(days=days)

data = []

cost = 5.0

for i in range(days):
    current_date = start_date + timedelta(days=i)

    cost += random.uniform(-0.3, 0.5)

    if cost < 1:
        cost = 1

    data.append([
        current_date.strftime("%Y-%m-%d"),
        round(cost, 2)
    ])

df = pd.DataFrame(data, columns=["date", "cost"])

df.to_csv("data/aws_cost_data.csv", index=False)

print("Dataset generated successfully")
print(df.tail())
