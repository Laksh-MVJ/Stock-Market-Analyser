"""
generate_sample_data.py
Creates a synthetic OHLCV CSV (random-walk price series) so the project
can be demoed/tested without internet access. Not real market data.
"""

import numpy as np
import pandas as pd


def generate(ticker="DEMO", days=500, start_price=1500.0, seed=42, out_path="sample_data/sample_stock.csv"):
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range(end=pd.Timestamp.today().normalize(), periods=days)
    days = len(dates)  # bdate_range can return a slightly different count

    daily_returns = rng.normal(loc=0.0004, scale=0.015, size=days)
    close = start_price * np.cumprod(1 + daily_returns)

    high = close * (1 + rng.uniform(0, 0.012, size=days))
    low = close * (1 - rng.uniform(0, 0.012, size=days))
    open_ = low + (high - low) * rng.uniform(0.3, 0.7, size=days)
    volume = rng.integers(1_000_000, 8_000_000, size=days)

    df = pd.DataFrame({
        "Date": dates,
        "Open": open_.round(2),
        "High": high.round(2),
        "Low": low.round(2),
        "Close": close.round(2),
        "Volume": volume
    })

    df.to_csv(out_path, index=False)
    print(f"Sample data for '{ticker}' written to {out_path} ({len(df)} rows)")


if __name__ == "__main__":
    generate()
