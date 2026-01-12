# 📊 NIFTY IT Factor Investing Research System

A factor-based stock selection and research framework built to systematically evaluate companies in the NIFTY IT index using fundamentals, growth quality, financial strength, and momentum signals.

This project is designed as a research system, not a trading bot — prioritizing clarity, explainability, and extensibility.

---

## 🔍 Motivation

Most retail stock screeners:
- Apply rigid filters without context
- Ignore factor interactions
- Are opaque and non-reproducible

This project was built to answer a deeper question:

Can we construct a transparent, research-grade framework to evaluate stocks using factor logic — the same way institutional investors think?

Instead of chasing short-term predictions, this system focuses on business quality, consistency, and long-term strength.

---

## 🧠 Core Philosophy

- Factor investing over stock picking
- Iterative research, not one-off screens
- Modular design (easy to extend)
- Explainable metrics over black boxes

---

## 🏗️ Project Structure

NIFTY-IT-Factor-System/

data/  
├── raw/  
│   ├── fundamentals/  
│   ├── quarterly/  
│   ├── annual/  
│   ├── cashflow/  
│   └── shareholding/  

data/processed/  

notebooks/  
├── 01_data_validation.ipynb  
├── 02_fundamental_factors.ipynb  
├── 03_factor_scoring.ipynb  
└── 04_price_momentum.ipynb  

outputs/  
└── final_universe.csv  

README.md  
requirements.txt  

---

## 📈 Factors Used

### 1. Fundamental Valuation
- PE Ratio
- PB Ratio
- PS Ratio

### 2. Profitability & Efficiency
- ROCE %
- ROE %
- Operating Margin (OPM %)
- Net Profit Margin

### 3. Financial Strength
- Interest Coverage Ratio
- Debt-related indicators (where applicable)

### 4. Growth Quality
- Compounded Sales Growth
- Compounded Profit Growth  
  (10-year horizon, pre-computed for simplicity)

### 5. Quarterly Performance (Trend Focused)
- Increasing Revenue (QoQ / YoY)
- OPM > 20%
- Rising Net Profit
- Rising EPS

### 6. Cash Flow Health
- Consistently increasing operating cash flow (yearly)

### 7. Shareholding Pattern
- Increasing promoter / institutional holding (quarterly)

---

## 🧮 Methodology Overview

1. Data Ingestion  
   - Structured CSVs (manual extraction for v1)  
   - Each dataset validated before use  

2. Standardization  
   - Column normalization  
   - Consistent symbol mapping  

3. Factor Scoring  
   - Individual factor normalization (z-score style)  
   - Composite factor score per company  

4. Filtering  
   - Quality thresholds  
   - Growth consistency checks  

5. Final Investable Universe  
   - Stocks passing all fundamental and quality filters  
   - Output saved for further research  

---

## ⚠️ Important Note

This project does not attempt to predict stock prices.

It is a decision-support system designed to:
- Narrow the universe
- Improve research quality
- Encourage disciplined thinking

---

## 🚧 Current Limitations (Intentional)

- Manual CSV ingestion (v1)
- No automated API pipelines yet
- No backtesting engine (planned)

These choices were made to prioritize correctness and learning over complexity.

---

## 🚀 Future Roadmap

Planned upgrades:
- API-based data ingestion (NSE / Screener / financial APIs)
- Time-series factor stability analysis
- Backtesting and risk-adjusted performance
- Sector comparison and ranking engine
- End-to-end automation

---

## 🎓 Why This Project Matters

This project demonstrates:
- Independent research ability
- Systems thinking
- Financial literacy combined with technical execution
- Willingness to iterate after failure
- Long-term curiosity over short-term gains

---

## 📌 Disclaimer

This project is for educational and research purposes only.  
It does not constitute investment advice.

---

## 👤 Author

Yash Keram  
Independent Researcher | Finance & Data Systems  
GitHub: https://github.com/yashkeram

---

Final Note  
This is v1.0 — a foundation.  
The real strength of this project is how far it can grow.
