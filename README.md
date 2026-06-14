# 🛒 India Local Market Price Tracker

> Track, compare, and analyze commodity prices across 10 major Indian cities with an interactive dashboard.

**Built by:** Harshvardhan Himanshu  
**Tech Stack:** Python · Pandas · NumPy · Matplotlib · Streamlit  
**Dataset:** 1,200 rows | 10 cities | 10 commodities | 12 months

---

## 📌 Problem Statement

Everyday commodities like vegetables, fuel, and grains vary significantly in price across Indian cities and seasons. This tool helps users and policymakers:
- Identify which city offers the best price for a commodity
- Spot seasonal price spikes before they hit
- Understand price trends over time

---

## 🚀 Features

- **Multi-city comparison** — compare prices across 10 major Indian cities
- **Category filtering** — Vegetables, Grains, Fuel, Dairy/Oil
- **Month-over-month trend analysis** — see how prices have changed
- **Auto-generated insights** — key observations surfaced automatically
- **Downloadable data** — export filtered data as CSV
- **Seasonal spike detection** — identifies peak price months

---

## 🗂️ Project Structure

```
market_price_tracker/
│
├── data/
│   ├── generate_data.py        # Script to generate sample dataset
│   └── india_market_prices.csv # Generated dataset (1200 rows)
│
├── notebooks/
│   └── analysis.py             # Exploratory Data Analysis (EDA)
│
├── app/
│   └── dashboard.py            # Main Streamlit dashboard
│
├── requirements.txt
└── README.md
```

---

## ⚙️ How to Run

### 1. Clone the repo
```bash
git clone https://github.com/Harshvardhan031/market-price-tracker
cd market_price_tracker
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate the dataset
```bash
python data/generate_data.py
```

### 4. Run EDA
```bash
python notebooks/analysis.py
```

### 5. Launch the dashboard
```bash
streamlit run app/dashboard.py
```

---

## 📊 Dataset Details

| Column      | Description                          |
|-------------|--------------------------------------|
| date        | First day of each month (2024)       |
| month       | Human-readable month label           |
| city        | One of 10 major Indian cities        |
| commodity   | Product name (Tomato, Rice, etc.)    |
| price       | Price in ₹ per unit                  |
| unit        | kg or litre                          |
| category    | Vegetable / Grain / Fuel / Dairy/Oil |

---

## 💡 Key Insights from Data

- **Mumbai & Delhi** are consistently the most expensive cities
- **Lucknow & Jaipur** offer the lowest prices on average
- **Vegetables spike 20%** during summer months (April–June)
- **Fuel prices** remain relatively stable across cities

---

## 🔮 Future Enhancements

- [ ] Integrate real-time data from government APIs (data.gov.in)
- [ ] Add price forecasting using ML (ARIMA / Prophet)
- [ ] SMS/email alerts for price spikes
- [ ] District-level data for tier-2 and tier-3 cities

---

## 🛠️ Skills Demonstrated

- Data generation and cleaning with **Pandas & NumPy**
- Exploratory Data Analysis (EDA)
- Data visualization with **Matplotlib**
- Interactive dashboard building with **Streamlit**
- End-to-end project structuring and documentation

---

*This project uses simulated data for demonstration. Real data can be plugged in from sources like data.gov.in or Agmarknet.*
