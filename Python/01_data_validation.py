from pathlib import Path
import pandas as pd

from config import FUNDAMENTALS_DIR

FILE_NAME = "nifty_it_fundamentals.csv"

REQUIRED_COLUMNS = [
    "symbol",
    "pe_ratio",
    "pb_ratio",
    "ps_ratio",
    "pcf_ratio",
    "roe_percent",
    "roce_pct",
    "roa_percent",
    "profit_margin_percent",
    "peg_ratio",
    "revenue_cagr_10y",
    "profit_cagr_10y",
    "debt_to_equity",
    "interest_coverage",
    "free_cash_flow",
    "ev_to_ebitda",
]

file_path = FUNDAMENTALS_DIR / FILE_NAME

print("=" * 60)
print("NIFTY IT FUNDAMENTAL DATA VALIDATION")
print("=" * 60)

if not file_path.exists():
    raise FileNotFoundError(f"\nDataset not found:\n{file_path}")

fundamentals = pd.read_csv(file_path)

print("\nDataset Loaded Successfully")
print(f"Location : {file_path}")
print(f"Rows      : {fundamentals.shape[0]}")
print(f"Columns   : {fundamentals.shape[1]}")

print("\n" + "=" * 60)
print("Missing Values")
print("=" * 60)

missing = fundamentals.isna().sum()

if missing.sum() == 0:
    print("No missing values found.")
else:
    print(missing[missing > 0])

print("\n" + "=" * 60)
print("Duplicate Company Symbols")
print("=" * 60)

duplicates = fundamentals["symbol"].duplicated().sum()

if duplicates == 0:
    print("No duplicate companies found.")
else:
    print(f"Duplicate Companies: {duplicates}")

print("\n" + "=" * 60)
print("Column Validation")
print("=" * 60)

missing_columns = [
    column
    for column in REQUIRED_COLUMNS
    if column not in fundamentals.columns
]

if len(missing_columns) == 0:
    print("All required columns are present.")
else:
    print("Missing Columns:")
    for column in missing_columns:
        print("-", column)

print("\n" + "=" * 60)
print("Data Types")
print("=" * 60)

print(fundamentals.dtypes)

print("\n" + "=" * 60)
print("Summary Statistics")
print("=" * 60)

print(fundamentals.describe().round(2))

print("\n" + "=" * 60)
print("Validation Completed Successfully")
print("=" * 60)