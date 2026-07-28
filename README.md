# NIFTY IT Factor Investing Research System

![Python](https://img.shields.io/badge/Python-3.14-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Research-success)
![Version](https://img.shields.io/badge/Version-v1.0.0-orange)

A Python-based quantitative research system that evaluates companies in the NIFTY IT Index using a multi-factor investment framework. The project combines valuation, profitability, growth quality, financial strength, cash flow, ownership trends, and momentum indicators to build a transparent and explainable stock research pipeline.

---

# Project Overview

Traditional stock screening often relies on simple filters or isolated financial ratios.

This project takes a systematic approach by combining multiple investment factors into a structured research framework inspired by institutional investment methodologies.

Rather than predicting stock prices, the objective is to identify fundamentally strong companies through a repeatable and transparent evaluation process.

Current Version: **Phase 1 – Research Framework**

---

# Features

✔ Multi-factor stock evaluation

✔ Fundamental quality analysis

✔ Financial strength assessment

✔ Growth consistency screening

✔ Quarterly trend analysis

✔ Cash flow evaluation

✔ Shareholding pattern analysis

✔ Composite factor scoring

✔ Modular and extensible architecture

---

# Investment Factors

### Valuation
- Price-to-Earnings (P/E)
- Price-to-Book (P/B)
- Price-to-Sales (P/S)

### Profitability
- Return on Equity (ROE)
- Return on Capital Employed (ROCE)
- Operating Profit Margin
- Net Profit Margin

### Growth
- 10-Year Sales Growth
- 10-Year Profit Growth

### Financial Strength
- Interest Coverage Ratio
- Debt Indicators

### Quarterly Performance
- Revenue Growth
- Earnings Growth
- EPS Trend
- Margin Expansion

### Cash Flow
- Operating Cash Flow Growth

### Ownership
- Promoter Holding
- Institutional Holding

---

# Research Methodology

The framework follows a structured research pipeline.

```
Financial Data

↓

Data Validation

↓

Data Standardization

↓

Factor Calculation

↓

Quality Screening

↓

Composite Scoring

↓

Final Investment Universe
```

---

# Project Structure

```
NIFTY-IT-Factor-System/

├── data/
│   ├── raw/
│   │   ├── fundamentals/
│   │   ├── quarterly/
│   │   ├── annual/
│   │   ├── cashflow/
│   │   └── shareholding/
│   │
│   └── processed/
│
├── notebooks/
│   ├── 01_data_validation.ipynb
│   ├── 02_fundamental_factors.ipynb
│   ├── 03_factor_scoring.ipynb
│   └── 04_price_momentum.ipynb
│
├── outputs/
│   └── final_universe.csv
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

# Workflow

Data Collection

↓

Data Validation

↓

Factor Analysis

↓

Quality Screening

↓

Factor Scoring

↓

Final Investable Universe

---

# Installation

Clone the repository

```bash
git clone https://github.com/yashkeram/NIFTY-IT-Factor-System.git
```

Move into the project

```bash
cd NIFTY-IT-Factor-System
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Usage

Open the notebooks sequentially.

```
01_data_validation.ipynb

↓

02_fundamental_factors.ipynb

↓

03_factor_scoring.ipynb

↓

04_price_momentum.ipynb
```

Each notebook represents one stage of the research workflow.

---

# Sample Outputs

- Factor score tables
- Financial quality rankings
- Investment universe
- Composite scoring model
- Processed datasets

---

# Technologies Used

- Python
- Pandas
- NumPy
- Jupyter Notebook
- Yahoo Finance (yfinance)
- CSV Processing
- Git
- GitHub

---

# Future Roadmap

## Phase 2

- Automated Financial Data Pipeline
- NSE/API Integration
- Advanced Factor Weighting
- Dynamic Composite Scores
- Time-Series Factor Analysis

## Phase 3

- Backtesting Engine
- Portfolio Construction
- Risk Analytics
- Interactive Dashboard
- Automated Monthly Reports

---

# Why This Project?

This project demonstrates:

- Quantitative investment research
- Financial statement analysis
- Data processing pipelines
- Modular software design
- Explainable investment methodology
- Systematic decision-making

---

# Disclaimer

This project is developed for educational and research purposes only. It should not be considered financial advice or investment recommendations.

---

# Author

**Yash Keram**

Finance • Data Analytics • Quantitative Research

GitHub:
https://github.com/yashkeram

---

## Version

**v1.0.0**

*"Building systematic investment research one factor at a time."*
