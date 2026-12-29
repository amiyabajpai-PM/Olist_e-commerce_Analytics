"""Shared paths and data helpers."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"


def save_processed(df, name):
    """Save a cleaned table as CSV in data/processed."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_DIR / f"{name}.csv", index=False)


def load_processed(name):
    """Load a cleaned table from data/processed."""
    return pd.read_csv(PROCESSED_DIR / f"{name}.csv")
