"""
data_loader.py
Loads historical stock price data either live (via yfinance) or from a local CSV.
"""

import pandas as pd


def load_from_yfinance(ticker: str, period: str = "1y", interval: str = "1d") -> pd.DataFrame:
    """
    Download historical OHLCV data for a ticker using yfinance.

    Parameters
    ----------
    ticker : str      e.g. "AAPL", "RELIANCE.NS", "TCS.NS"
    period : str       e.g. "6mo", "1y", "5y", "max"
    interval : str     e.g. "1d", "1wk", "1mo"

    Returns
    -------
    pd.DataFrame indexed by Date with columns: Open, High, Low, Close, Volume
    """
    import yfinance as yf

    df = yf.download(ticker, period=period, interval=interval, progress=False)
    if df.empty:
        raise ValueError(f"No data returned for ticker '{ticker}'. Check the symbol.")

    # yfinance sometimes returns MultiIndex columns for a single ticker
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df.index.name = "Date"
    return df[["Open", "High", "Low", "Close", "Volume"]]


def load_from_csv(filepath: str, date_col: str = "Date") -> pd.DataFrame:
    """
    Load OHLCV data from a local CSV file.
    Expected columns: Date, Open, High, Low, Close, Volume
    """
    df = pd.read_csv(filepath, parse_dates=[date_col])
    df = df.set_index(date_col).sort_index()
    return df


def get_data(ticker: str = None, csv_path: str = None, period: str = "1y") -> pd.DataFrame:
    """
    Convenience wrapper: pulls live data if a ticker is given, otherwise reads a CSV.
    """
    if csv_path:
        return load_from_csv(csv_path)
    if ticker:
        return load_from_yfinance(ticker, period=period)
    raise ValueError("Provide either a ticker (for live data) or a csv_path (for local data).")
