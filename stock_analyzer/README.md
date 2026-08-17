# Stock Market Analyzer

A Python project for analyzing stock price data using **NumPy** and **pandas**, with technical
indicators, a simple backtested trading strategy, and matplotlib charts.

## Features

- **Data loading**: live prices via `yfinance`, or from a local CSV (works fully offline)
- **Returns**: daily, log, and cumulative returns
- **Trend**: Simple Moving Average (SMA), Exponential Moving Average (EMA)
- **Risk**: rolling volatility (annualized), Sharpe ratio, max drawdown
- **Technical indicators**: RSI(14), MACD, Bollinger Bands
- **Strategy backtest**: SMA(20/50) crossover vs. buy-and-hold, with equity curve
- **Charts**: price + MAs, RSI, MACD, Bollinger Bands, strategy equity curve

## Project structure

```
stock_analyzer/
├── data_loader.py          # loads data (yfinance or CSV)
├── analysis.py              # StockAnalyzer class: all numpy/pandas calculations
├── visualizer.py             # matplotlib chart functions
├── generate_sample_data.py   # creates synthetic OHLCV data for offline demo
├── main.py                   # CLI entry point
├── requirements.txt
├── sample_data/
│   └── sample_stock.csv      # pre-generated demo data
└── output/                   # charts get saved here after running main.py
```

## Setup

```bash
pip install -r requirements.txt
```

## Usage

**Offline demo (no internet needed):**
```bash
python main.py --csv sample_data/sample_stock.csv
```

**Live data for a real ticker** (requires internet):
```bash
python main.py --ticker AAPL --period 1y
python main.py --ticker RELIANCE.NS --period 6mo    # NSE (India) tickers use .NS suffix
python main.py --ticker TCS.NS --period 2y
```

**Regenerate the demo dataset** (random-walk synthetic prices, not real market data):
```bash
python generate_sample_data.py
```

## Output

Running `main.py` prints:
- Summary statistics (total return, volatility, Sharpe ratio, max drawdown, avg volume)
- SMA crossover backtest results (strategy equity vs. buy-and-hold)

And saves 5 charts to `output/`:
- `price_ma.png` — Close price with SMA 20 / SMA 50
- `rsi.png` — RSI(14) with overbought/oversold lines
- `macd.png` — MACD line, signal line, histogram
- `bollinger.png` — Bollinger Bands
- `strategy_equity.png` — Strategy vs. buy-and-hold portfolio value

## Using the modules directly

```python
from data_loader import get_data
from analysis import StockAnalyzer, backtest_sma_strategy

df = get_data(ticker="INFY.NS", period="1y")
analyzer = StockAnalyzer(df)

print(analyzer.summary())
sma20 = analyzer.sma(20)
rsi = analyzer.rsi(14)
macd_df = analyzer.macd()

signals = backtest_sma_strategy(df)
```

## Notes

- `sample_stock.csv` is synthetically generated (random walk) for offline testing/demo purposes only —
  it is **not** real market data.
- Sharpe ratio and volatility annualize using 252 trading days/year and a configurable risk-free rate
  (default 6%, adjust in `analysis.py` for your market).
- The SMA crossover strategy is intentionally simple (for demonstration); it does not account for
  transaction costs, slippage, or taxes.
