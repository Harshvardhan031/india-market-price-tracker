"""
India Local Market Price Tracker - Streamlit Dashboard
Author: Harshvardhan Himanshu
Run: streamlit run app/dashboard.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="🛒 India Market Price Tracker",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { background-color: #f8f9fa; }
    .metric-card {
        background: white;
        border-radius: 12px;
        padding: 16px 20px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.07);
        margin-bottom: 10px;
    }
    .metric-label { font-size: 13px; color: #6c757d; font-weight: 500; }
    .metric-value { font-size: 26px; font-weight: 700; color: #212529; }
    .metric-delta-up   { font-size: 13px; color: #dc3545; }
    .metric-delta-down { font-size: 13px; color: #198754; }
    .section-header {
        font-size: 18px; font-weight: 700;
        color: #343a40; margin: 20px 0 10px 0;
        border-left: 4px solid #fd7e14;
        padding-left: 10px;
    }
    .insight-box {
        background: #fff3cd; border-left: 4px solid #ffc107;
        border-radius: 8px; padding: 12px 16px;
        margin: 8px 0; font-size: 14px; color: #664d03;
    }
</style>
""", unsafe_allow_html=True)


# ── Load data ──────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    base = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base, "..", "data", "india_market_prices.csv")
    df = pd.read_csv(path, parse_dates=["date"])
    return df

df = load_data()

# ── Sidebar filters ────────────────────────────────────────────────────────────
st.sidebar.image("https://upload.wikimedia.org/wikipedia/en/4/41/Flag_of_India.svg", width=80)
st.sidebar.title("🔍 Filters")

all_cities      = sorted(df["city"].unique())
all_commodities = sorted(df["commodity"].unique())
all_categories  = sorted(df["category"].unique())

selected_cities = st.sidebar.multiselect("🏙️ Select Cities", all_cities, default=all_cities[:4])
selected_cat    = st.sidebar.selectbox("📦 Category", ["All"] + list(all_categories))
if selected_cat == "All":
    commodity_options = all_commodities
else:
    commodity_options = sorted(df[df["category"] == selected_cat]["commodity"].unique())

selected_commodity = st.sidebar.selectbox("🛒 Commodity", commodity_options)
months = sorted(df["date"].dt.to_period("M").astype(str).unique())
month_range = st.sidebar.select_slider("📅 Month Range", options=months, value=(months[0], months[-1]))

# ── Filter data ────────────────────────────────────────────────────────────────
mask = (
    df["city"].isin(selected_cities) &
    (df["commodity"] == selected_commodity) &
    (df["date"].dt.to_period("M").astype(str) >= month_range[0]) &
    (df["date"].dt.to_period("M").astype(str) <= month_range[1])
)
filtered = df[mask].copy()

# ── Header ─────────────────────────────────────────────────────────────────────
st.title("🛒 India Local Market Price Tracker")
st.caption("Track commodity prices across 10 major Indian cities — spot trends, compare cities, find the cheapest markets.")

if filtered.empty:
    st.warning("No data for selected filters. Try adjusting them.")
    st.stop()

# ── KPI Cards ──────────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📊 Key Metrics</div>', unsafe_allow_html=True)
unit = filtered["unit"].iloc[0]

avg_price   = filtered["price"].mean()
max_price   = filtered["price"].max()
min_price   = filtered["price"].min()
costliest   = filtered.loc[filtered["price"].idxmax(), "city"]
cheapest    = filtered.loc[filtered["price"].idxmin(), "city"]

# Month-over-month change
latest_month  = filtered["date"].max()
prev_month    = latest_month - pd.DateOffset(months=1)
latest_avg    = filtered[filtered["date"] == latest_month]["price"].mean()
prev_avg      = filtered[filtered["date"] == prev_month]["price"].mean()
mom_change    = ((latest_avg - prev_avg) / prev_avg * 100) if prev_avg else 0

col1, col2, col3, col4 = st.columns(4)
def kpi(col, label, value, delta=None, delta_label=""):
    arrow = "▲" if delta and delta > 0 else "▼"
    delta_class = "metric-delta-up" if delta and delta > 0 else "metric-delta-down"
    delta_html = f'<div class="{delta_class}">{arrow} {abs(delta):.1f}% {delta_label}</div>' if delta is not None else ""
    col.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        {delta_html}
    </div>""", unsafe_allow_html=True)

kpi(col1, f"Avg Price ({unit})", f"₹{avg_price:.1f}", mom_change, "vs last month")
kpi(col2, f"Highest Price", f"₹{max_price:.1f}", None)
kpi(col3, f"Lowest Price",  f"₹{min_price:.1f}", None)
col4.markdown(f"""
<div class="metric-card">
    <div class="metric-label">Costliest / Cheapest City</div>
    <div class="metric-value" style="font-size:18px">🔴 {costliest}</div>
    <div class="metric-delta-down">🟢 {cheapest}</div>
</div>""", unsafe_allow_html=True)

# ── Chart 1: Price Trend Over Time ─────────────────────────────────────────────
st.markdown(f'<div class="section-header">📈 Price Trend — {selected_commodity}</div>', unsafe_allow_html=True)

fig, ax = plt.subplots(figsize=(12, 4))
colors = plt.cm.tab10.colors
for i, city in enumerate(selected_cities):
    city_data = filtered[filtered["city"] == city].sort_values("date")
    ax.plot(city_data["date"], city_data["price"],
            marker="o", markersize=4, linewidth=2,
            label=city, color=colors[i % len(colors)])

ax.set_xlabel("Month", fontsize=11)
ax.set_ylabel(f"Price (₹ per {unit})", fontsize=11)
ax.yaxis.set_major_formatter(mticker.FormatStrFormatter('₹%.0f'))
ax.legend(fontsize=9, ncol=min(len(selected_cities), 5))
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.spines[["top","right"]].set_visible(False)
fig.tight_layout()
st.pyplot(fig)
plt.close()

# ── Chart 2: City Comparison Bar ───────────────────────────────────────────────
st.markdown('<div class="section-header">🏙️ City Price Comparison (Average)</div>', unsafe_allow_html=True)

city_avg = filtered.groupby("city")["price"].mean().sort_values(ascending=True)
fig2, ax2 = plt.subplots(figsize=(10, 4))
bars = ax2.barh(city_avg.index, city_avg.values,
                color=["#198754" if v == city_avg.min() else
                       "#dc3545" if v == city_avg.max() else
                       "#0d6efd" for v in city_avg.values],
                edgecolor="white", height=0.6)
for bar, val in zip(bars, city_avg.values):
    ax2.text(val + 0.5, bar.get_y() + bar.get_height()/2,
             f"₹{val:.1f}", va="center", fontsize=10, fontweight="500")

ax2.set_xlabel(f"Avg Price (₹ per {unit})", fontsize=11)
ax2.spines[["top","right","left"]].set_visible(False)
ax2.tick_params(left=False)
fig2.tight_layout()
st.pyplot(fig2)
plt.close()

# ── Chart 3: Category Overview ─────────────────────────────────────────────────
st.markdown('<div class="section-header">📦 Category-wise Average Price (All Cities)</div>', unsafe_allow_html=True)

latest = df[df["date"] == df["date"].max()]
cat_avg = latest.groupby(["category","commodity"])["price"].mean().reset_index()

fig3, ax3 = plt.subplots(figsize=(12, 4))
categories = cat_avg["category"].unique()
cat_colors = {"Vegetable":"#20c997","Grain":"#fd7e14","Fuel":"#dc3545","Dairy/Oil":"#6610f2"}
for cat in categories:
    sub = cat_avg[cat_avg["category"] == cat]
    ax3.bar(sub["commodity"], sub["price"],
            label=cat, color=cat_colors.get(cat,"#adb5bd"), edgecolor="white")

ax3.set_ylabel("Avg Price (₹)", fontsize=11)
ax3.set_xlabel("Commodity", fontsize=11)
ax3.legend(fontsize=9)
ax3.spines[["top","right"]].set_visible(False)
plt.xticks(rotation=20, ha="right")
fig3.tight_layout()
st.pyplot(fig3)
plt.close()

# ── Insights ───────────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">💡 Auto Insights</div>', unsafe_allow_html=True)

insights = []

# Most expensive city
insights.append(f"🔴 <b>{costliest}</b> is the most expensive city for {selected_commodity} on average.")

# Cheapest city
insights.append(f"🟢 <b>{cheapest}</b> offers the lowest price for {selected_commodity} — {((max_price - min_price)/max_price*100):.1f}% cheaper than the costliest city.")

# MoM change
if abs(mom_change) > 2:
    direction = "risen" if mom_change > 0 else "fallen"
    insights.append(f"📉 Prices have <b>{direction} by {abs(mom_change):.1f}%</b> compared to last month.")

# Seasonal spike detection
monthly_avg = filtered.groupby("date")["price"].mean()
peak_month  = monthly_avg.idxmax()
insights.append(f"📅 Prices peaked in <b>{peak_month.strftime('%B %Y')}</b> — likely due to seasonal demand or supply disruption.")

for ins in insights:
    st.markdown(f'<div class="insight-box">{ins}</div>', unsafe_allow_html=True)

# ── Raw Data Table ─────────────────────────────────────────────────────────────
with st.expander("📄 View Raw Data"):
    st.dataframe(
        filtered[["date","city","commodity","price","unit","category"]]
        .sort_values(["date","city"])
        .reset_index(drop=True),
        use_container_width=True
    )
    csv = filtered.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Download CSV", csv, "filtered_prices.csv", "text/csv")

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("---")
st.caption("Built by Harshvardhan Himanshu · India Market Price Tracker · Data: Simulated 2024 dataset")
