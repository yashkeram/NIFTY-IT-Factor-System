"""
04_factor_scoring.py

Purpose
-------
Combine individual factor scores into a single composite factor score
and rank NIFTY IT companies.

Scoring Categories
------------------
Quality
Value
Growth
Financial Strength

Output
------
Data/Processed/nifty_it_factor_scores.csv

Author: Yash Keram
"""

import pandas as pd

from config import PROCESSED_DIR

print("=" * 60)
print("NIFTY IT FACTOR SCORING")
print("=" * 60)

# -------------------------------------------------
# Load Quality Scores
# -------------------------------------------------

input_file = PROCESSED_DIR / "nifty_it_quality_scores.csv"

df = pd.read_csv(input_file)

print(f"\nCompanies Loaded : {len(df)}")

# -------------------------------------------------
# Factor Weights
# -------------------------------------------------

QUALITY_WEIGHT = 0.35
VALUE_WEIGHT = 0.25
GROWTH_WEIGHT = 0.20
FINANCIAL_WEIGHT = 0.20

print("\nFactor Weights")
print("-" * 40)
print(f"Quality            : {QUALITY_WEIGHT:.0%}")
print(f"Value              : {VALUE_WEIGHT:.0%}")
print(f"Growth             : {GROWTH_WEIGHT:.0%}")
print(f"Financial Strength : {FINANCIAL_WEIGHT:.0%}")

# -------------------------------------------------
# Composite Score
# -------------------------------------------------

df["composite_score"] = (
      df["quality_score"] * QUALITY_WEIGHT
    + df["value_score"] * VALUE_WEIGHT
    + df["growth_score"] * GROWTH_WEIGHT
    + df["financial_strength_score"] * FINANCIAL_WEIGHT
).round(2)

# -------------------------------------------------
# Ranking
# -------------------------------------------------

df = df.sort_values(
    by="composite_score",
    ascending=False
).reset_index(drop=True)

df["rank"] = df.index + 1

# -------------------------------------------------
# Save Results
# -------------------------------------------------

output_file = PROCESSED_DIR / "nifty_it_factor_scores.csv"

df.to_csv(output_file, index=False)

# -------------------------------------------------
# Display Results
# -------------------------------------------------

print("\nFinal Factor Ranking")
print("-" * 80)

print(
    df[
        [
            "rank",
            "symbol",
            "quality_score",
            "value_score",
            "growth_score",
            "financial_strength_score",
            "composite_score",
        ]
    ].to_string(index=False)
)

print("\nSaved Successfully")
print(output_file)

print("\n" + "=" * 60)
print("FACTOR SCORING COMPLETED")
print("=" * 60)