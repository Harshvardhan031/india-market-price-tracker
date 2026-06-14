"""
generate_data.py
Run this once to create your sample dataset: python data/generate_data.py
"""

import pandas as pd
import numpy as np
import os

np.random.seed(42)

cities = ["Mumbai", "Delhi", "Bangalore", "Ahmedabad", "Pune",
          "Surat", "Jaipur", "Lucknow", "Kolkata", "Chennai"]

commodities = {
    "Tomato":     {"base": 30,  "unit": "kg"},
    "Onion":      {"base": 25,  "unit": "kg"},
    "Potato":     {"base": 20,  "unit": "kg"},
    "Rice":       {"base": 55,  "unit": "kg"},
    "Wheat Flour":{"base": 40,  "unit": "kg"},
    "Milk":       {"base": 58,  "unit": "litre"},
    "Petrol":     {"base": 103, "unit": "litre"},
    "Diesel":     {"base": 90,  "unit": "litre"},
    "Cooking Oil":{"base": 130, "unit": "litre"},
    "Sugar":      {"base": 45,  "unit": "kg"},
}

# City-wise price multipliers (some cities are costlier)
city_multipliers = {
    "Mumbai":    1.15,
    "Delhi":     1.10,
    "Bangalore": 1.12,
    "Ahmedabad": 1.00,
    "Pune":      1.08,
    "Surat":     1.02,
    "Jaipur":    0.97,
    "Lucknow":   0.95,
    "Kolkata":   0.98,
    "Chennai":   1.05,
}

# Generate 12 months of data
dates = pd.date_range(start="2024-01-01", end="2024-12-31", freq="MS")

rows = []
for date in dates:
    month = date.month
    # Seasonal factor — vegetables spike in summer (Apr-Jun)
    seasonal = 1.0
    if month in [4, 5, 6]:
        seasonal = 1.20
    elif month in [10, 11]:
        seasonal = 0.90

    for city in cities:
        for commodity, info in commodities.items():
            base_price = info["base"]
            unit = info["unit"]
            multiplier = city_multipliers[city]
            noise = np.random.uniform(0.95, 1.05)
            price = round(base_price * multiplier * seasonal * noise, 2)
            rows.append({
                "date": date.strftime("%Y-%m-%d"),
                "month": date.strftime("%B %Y"),
                "city": city,
                "commodity": commodity,
                "price": price,
                "unit": unit,
                "category": "Vegetable" if commodity in ["Tomato","Onion","Potato"] else
                            "Grain" if commodity in ["Rice","Wheat Flour","Sugar"] else
                            "Fuel" if commodity in ["Petrol","Diesel"] else "Dairy/Oil"
            })

df = pd.DataFrame(rows)
os.makedirs("data", exist_ok=True)
df.to_csv("data/india_market_prices.csv", index=False)
print(f"✅ Dataset created: {len(df)} rows")
print(df.head(10))
