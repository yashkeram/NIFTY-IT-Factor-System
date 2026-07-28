"""
02_fundamental_filter.py

Purpose:
--------
Apply quality-based fundamental filters to the NIFTY IT universe.

Filter Criteria:
- ROE >= 15%
- ROCE >= 15%
- Debt-to-Equity <= 0.50
- PE Ratio > 0
- PB Ratio > 0

Output:
-------
Data/Processed/nifty_it_fundamental_eligible.csv

Author: Yash Keram
"""

import pandas as pd

from config import FUNDAMENTALS_DIR, PROCESSED_DIR


# ============================================================
# Configuration
# ============================================================

FILE_NAME = "nifty_it_fundamentals.csv"

print("=" * 60)
print("NIFTY IT FUNDAMENTAL FILTER")
print("=" * 60)

# ============================================================
# Load Dataset
# ============================================================

file_path = FUNDAMENTALS_DIR / FILE_NAME

fundamentals = pd.read_csv(file_path)

print(f"\nDataset Loaded Successfully")
print(f"Companies Loaded : {len(fundamentals)}")

# ============================================================
# Apply Fundamental Filters
# ============================================================

print("\nApplying Quality Filters...\n")

eligible = fundamentals[
    (fundamentals["roe_percent"] >= 15)
    & (fundamentals["roce_pct"] >= 15)
    & (fundamentals["debt_to_equity"] <= 0.50)
    & (fundamentals["pe_ratio"] > 0)
    & (fundamentals["pb_ratio"] > 0)
].copy()

eligible.reset_index(drop=True, inplace=True)

# ============================================================
# Save Output
# ============================================================

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

output_file = PROCESSED_DIR / "nifty_it_fundamental_eligible.csv"

eligible.to_csv(output_file, index=False)

# ============================================================
# Display Results
# ============================================================

print("Filter Criteria")
print("- ROE >= 15%")
print("- ROCE >= 15%")
print("- Debt / Equity <= 0.50")
print("- PE Ratio > 0")
print("- PB Ratio > 0")

print("\nEligible Companies :", len(eligible))

print("\nSelected Companies")
print("-" * 30)

for company in eligible["symbol"]:
    print(company)

print("\nOutput Saved Successfully")
print(output_file)

print("\n" + "=" * 60)
print("Fundamental Filtering Completed Successfully")
print("=" * 60)