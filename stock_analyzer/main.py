"""
main.py
Command-line entry point for the Stock Market Analyzer.

Usage
-----
Live data (requires internet + yfinance):
    python main.py --ticker RELIANCE.NS --period 1y

Offline / CSV data:
    python main.py --csv sample_data/sample_stock.csv
"""

import argparse
import os

from data_loader import get_data
from analysis import StockAnalyzer, backtest_sma_strategy
from visualizer import (
    plot_price_with_ma, plot_rsi, plot_macd, plot_bollinger, plot_strategy_equity
)


def main():
    parser = argparse.ArgumentParser(description="Stock Market Analyzer (NumPy + Pandas)")
    parser.add_argument("--ticker", type=str, default=None, help="Ticker symbol, e.g. AAPL, TCS.NS")
    parser.add_argument("--csv", type=str, default=None, help="Path to local OHLCV CSV file")
    parser.add_argument("--period", type=str, default="1y", help="History period for live data")
    parser.add_argument("--outdir", type=str, default="output", help="Folder to save charts")
    args = parser.parse_args()

    if not args.ticker and not args.csv:
        args.csv = "sample_data/sample_stock.csv"
        print(f"No --ticker or --csv given. Using demo data: {args.csv}")

    os.makedirs(args.outdir, exist_ok=True)

    # ---- Load data ----
    df = get_data(ticker=args.ticker, csv_path=args.csv, period=args.period)
    print(f"\nLoaded {len(df)} rows from {df.index.min().date()} to {df.index.max().date()}\n")

    # ---- Analyze ----
    analyzer = StockAnalyzer(df)

    print("=== Summary Statistics ===")
    for k, v in analyzer.summary().items():
        print(f"{k:28s}: {v}")

    sma20 = analyzer.sma(20)
    sma50 = analyzer.sma(50)
    rsi = analyzer.rsi(14)
    macd_df = analyzer.macd()
    bands = analyzer.bollinger_bands()

    # ---- Backtest simple SMA crossover strategy ----
    signals = backtest_sma_strategy(df, short_window=20, long_window=50)
    final_strategy = signals["Strategy_Equity"].iloc[-1]
    final_bh = signals["Buy_Hold_Equity"].iloc[-1]
    print("\n=== SMA(20/50) Crossover Backtest ===")
    print(f"{'Final Strategy Equity':28s}: {final_strategy:,.2f}")
    print(f"{'Final Buy & Hold Equity':28s}: {final_bh:,.2f}")

    # ---- Plots ----
    plot_price_with_ma(df, sma20, sma50, save_path=os.path.join(args.outdir, "price_ma.png"))
    plot_rsi(rsi, save_path=os.path.join(args.outdir, "rsi.png"))
    plot_macd(macd_df, save_path=os.path.join(args.outdir, "macd.png"))
    plot_bollinger(df, bands, save_path=os.path.join(args.outdir, "bollinger.png"))
    plot_strategy_equity(signals, save_path=os.path.join(args.outdir, "strategy_equity.png"))

    print(f"\nCharts saved to '{args.outdir}/'")


if __name__ == "__main__":
    main()
