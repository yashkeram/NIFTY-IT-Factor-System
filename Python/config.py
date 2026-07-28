"""
Project Configuration

Centralized paths used across the research pipeline.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "Data"

RAW_DIR = DATA_DIR / "Raw"
PROCESSED_DIR = DATA_DIR / "Processed"

FUNDAMENTALS_DIR = RAW_DIR / "Fundamentals"
QUARTERLY_DIR = RAW_DIR / "Quarterly"
ANNUAL_DIR = RAW_DIR / "Annual"
CASHFLOW_DIR = RAW_DIR / "Cashflow"
SHAREHOLDING_DIR = RAW_DIR / "Shareholding"

OUTPUTS_DIR = BASE_DIR / "Outputs"

for folder in [
    PROCESSED_DIR,
    OUTPUTS_DIR,
]:
    folder.mkdir(parents=True, exist_ok=True)