import pandas as pd

from config import PROCESSED_DIR

print("=" * 60)
print("NIFTY IT INVESTABLE UNIVERSE")
print("=" * 60)

input_file = PROCESSED_DIR / "nifty_it_factor_scores.csv"

df = pd.read_csv(input_file)

print(f"\nCompanies Loaded : {len(df)}")

TOP_N = 5

print("\nSelection Rule")
print("-" * 40)
print(f"Top {TOP_N} companies by Composite Score")

investable_universe = (
    df
    .sort_values("rank")
    .head(TOP_N)
    .reset_index(drop=True)
)

output_file = PROCESSED_DIR / "nifty_it_investable_universe.csv"

investable_universe.to_csv(
    output_file,
    index=False
)

print("\nFinal Investable Universe")
print("-" * 80)

print(
    investable_universe[
        [
            "rank",
            "symbol",
            "composite_score",
        ]
    ].to_string(index=False)
)

print("\nSaved Successfully")
print(output_file)

print("\n" + "=" * 60)
print("INVESTABLE UNIVERSE CREATED")
print("=" * 60)