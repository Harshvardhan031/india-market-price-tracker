"""
analysis.py — Exploratory Data Analysis
Run: python notebooks/analysis.py
This is your data analysis script — great to show in interviews!
"""

import pandas as pd
import numpy as np

df = pd.read_csv("data/india_market_prices.csv", parse_dates=["date"])

print("=" * 55)
print("  INDIA MARKET PRICE TRACKER — EDA REPORT")
print("=" * 55)

# Basic info
print(f"\n📦 Dataset Shape     : {df.shape[0]} rows × {df.shape[1]} columns")
print(f"📅 Date Range        : {df['date'].min().date()} → {df['date'].max().date()}")
print(f"🏙️  Cities            : {df['city'].nunique()} — {', '.join(sorted(df['city'].unique()))}")
print(f"🛒 Commodities       : {df['commodity'].nunique()} — {', '.join(sorted(df['commodity'].unique()))}")

# Missing values
print(f"\n🔍 Missing Values:\n{df.isnull().sum()}")

# Price stats per commodity
print("\n📊 Price Statistics Per Commodity:")
stats = df.groupby("commodity")["price"].agg(["mean","min","max","std"]).round(2)
stats.columns = ["Mean (₹)", "Min (₹)", "Max (₹)", "Std Dev"]
print(stats.to_string())

# Costliest cities per commodity
print("\n🔴 Most Expensive City Per Commodity:")
idx = df.groupby("commodity")["price"].idxmax()
expensive = df.loc[idx, ["commodity","city","price"]].set_index("commodity")
print(expensive.to_string())

# Cheapest cities per commodity
print("\n🟢 Cheapest City Per Commodity:")
idx2 = df.groupby("commodity")["price"].idxmin()
cheap = df.loc[idx2, ["commodity","city","price"]].set_index("commodity")
print(cheap.to_string())

# Month-over-month change for Tomato
print("\n📈 Month-over-Month Price Change — Tomato (All Cities Avg):")
tomato = df[df["commodity"] == "Tomato"].groupby("date")["price"].mean()
mom = tomato.pct_change() * 100
print(mom.round(2).to_string())

# Seasonal analysis
print("\n🌡️  Seasonal Analysis — Avg Price by Month:")
df["month_num"] = df["date"].dt.month
seasonal = df.groupby("month_num")["price"].mean().round(2)
seasonal.index = ["Jan","Feb","Mar","Apr","May","Jun",
                  "Jul","Aug","Sep","Oct","Nov","Dec"]
print(seasonal.to_string())

# City overall rank
print("\n🏆 City Price Ranking (Avg Across All Commodities):")
city_rank = df.groupby("city")["price"].mean().sort_values(ascending=False).round(2)
for i, (city, price) in enumerate(city_rank.items(), 1):
    print(f"  {i:2}. {city:<15} ₹{price:.2f}")

print("\n✅ EDA Complete!")
