import pandas as pd
import re

rows = []

with open("restaurants.sql", "r", encoding="utf-8") as f:
    for line in f:
        match = re.search(r"\((\d+),\s*'([^']+)',\s*'([^']+)',\s*([\d.]+)\)", line)
        if match:
            rows.append(match.groups())

df = pd.DataFrame(
    rows,
    columns=["restaurant_id", "restaurant_name", "cuisine", "rating"]
)

df["restaurant_id"] = df["restaurant_id"].astype(int)
df["rating"] = df["rating"].astype(float)

df.to_csv("restaurants.csv", index=False)

print("CSV created successfully")
print("Shape:", df.shape)
