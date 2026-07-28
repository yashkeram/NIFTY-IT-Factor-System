import pandas as pd

from config import PROCESSED_DIR

print("=" * 60)
print("NIFTY IT QUALITY ANALYSIS")
print("=" * 60)

input_file = PROCESSED_DIR / "nifty_it_fundamental_eligible.csv"

df = pd.read_csv(input_file)

print(f"\nCompanies Loaded : {len(df)}")

def score(series, ascending=True):
    """
    Convert a metric into percentile scores (0-100).
    Higher score always indicates better performance.
    """
    return (
        series.rank(
            ascending=ascending,
            method="average",
            pct=True
        ) * 100
    ).round(2)

df["roe_score"] = score(df["roe_percent"], ascending=True)
df["roce_score"] = score(df["roce_pct"], ascending=True)
df["margin_score"] = score(df["profit_margin_percent"], ascending=True)

df["quality_score"] = (
    df[
        [
            "roe_score",
            "roce_score",
            "margin_score",
        ]
    ]
    .mean(axis=1)
    .round(2)
)

df["pe_score"] = score(df["pe_ratio"], ascending=False)
df["pb_score"] = score(df["pb_ratio"], ascending=False)
df["ps_score"] = score(df["ps_ratio"], ascending=False)
df["ev_score"] = score(df["ev_to_ebitda"], ascending=False)

df["value_score"] = (
    df[
        [
            "pe_score",
            "pb_score",
            "ps_score",
            "ev_score",
        ]
    ]
    .mean(axis=1)
    .round(2)
)

df["sales_growth_score"] = score(df["revenue_cagr_10y"], ascending=True)
df["profit_growth_score"] = score(df["profit_cagr_10y"], ascending=True)

df["growth_score"] = (
    df[
        [
            "sales_growth_score",
            "profit_growth_score",
        ]
    ]
    .mean(axis=1)
    .round(2)
)

df["debt_score"] = score(df["debt_to_equity"], ascending=False)
df["interest_score"] = score(df["interest_coverage"], ascending=True)

df["financial_strength_score"] = (
    df[
        [
            "debt_score",
            "interest_score",
        ]
    ]
    .mean(axis=1)
    .round(2)
)

output_file = PROCESSED_DIR / "nifty_it_quality_scores.csv"

df.to_csv(output_file, index=False)

print("\nIndividual Factor Scores")
print("-" * 80)

print(
    df[
        [
            "symbol",
            "quality_score",
            "value_score",
            "growth_score",
            "financial_strength_score",
        ]
    ].to_string(index=False)
)

print("\nSaved Successfully")
print(output_file)

print("\n" + "=" * 60)
print("QUALITY ANALYSIS COMPLETED")
print("=" * 60)