import pandas as pd

# =========================
# Load datasets
# =========================
orders = pd.read_csv("orders.csv")
users = pd.read_json("users.json")
restaurants = pd.read_csv("restaurants.csv")

# =========================
# Convert date column
# =========================
orders["order_date"] = pd.to_datetime(orders["order_date"], dayfirst=True)

# =========================
# Merge orders + users
# =========================
df = orders.merge(users, on="user_id", how="left")

# =========================
# Merge with restaurants
# =========================
df = df.merge(restaurants, on="restaurant_id", how="left")

# =========================
# CLEAN DUPLICATE COLUMNS
# =========================
# Drop duplicate restaurant name from orders
if "restaurant_name_x" in df.columns:
    df.drop(columns=["restaurant_name_x"], inplace=True)

# Rename restaurant name from restaurants table
if "restaurant_name_y" in df.columns:
    df.rename(columns={"restaurant_name_y": "restaurant_name"}, inplace=True)

# =========================
# Save final clean dataset
# =========================
df.to_csv("final_food_delivery_dataset.csv", index=False)

print("✅ Clean final dataset saved successfully")
print("📊 Shape:", df.shape)
print(df.head())
