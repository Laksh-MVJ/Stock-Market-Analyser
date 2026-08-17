"""
analysis.py
Core numpy/pandas based stock analytics: returns, moving averages, volatility,
Sharpe ratio, RSI, MACD, Bollinger Bands, and drawdown.
"""

import numpy as np
import pandas as pd


class StockAnalyzer:
    def __init__(self, df: pd.DataFrame, price_col: str = "Close"):
        """
        df must be a DataFrame indexed by Date with at least a price_col column.
        """
        self.df = df.copy()
        self.price_col = price_col

    # ---------- Returns ----------
    def daily_returns(self) -> pd.Series:
        return self.df[self.price_col].pct_change()

    def log_returns(self) -> pd.Series:
        return np.log(self.df[self.price_col] / self.df[self.price_col].shift(1))

    def cumulative_returns(self) -> pd.Series:
        return (1 + self.daily_returns().fillna(0)).cumprod() - 1

    # ---------- Moving Averages ----------
    def sma(self, window: int = 20) -> pd.Series:
        return self.df[self.price_col].rolling(window=window).mean()

    def ema(self, span: int = 20) -> pd.Series:
        return self.df[self.price_col].ewm(span=span, adjust=False).mean()

    # ---------- Volatility & Risk ----------
    def volatility(self, window: int = 20, annualize: bool = True) -> pd.Series:
        vol = self.daily_returns().rolling(window=window).std()
        if annualize:
            vol = vol * np.sqrt(252)
        return vol

    def sharpe_ratio(self, risk_free_rate: float = 0.06) -> float:
        """Annualized Sharpe ratio. risk_free_rate is annual (default 6%, typical India T-bill)."""
        daily_rf = risk_free_rate / 252
        excess = self.daily_returns().dropna() - daily_rf
        if excess.std() == 0:
            return np.nan
        return float(np.sqrt(252) * excess.mean() / excess.std())

    def max_drawdown(self) -> float:
        cum = (1 + self.daily_returns().fillna(0)).cumprod()
        running_max = np.maximum.accumulate(cum)
        drawdown = (cum - running_max) / running_max
        return float(drawdown.min())

    # ---------- Technical Indicators ----------
    def rsi(self, window: int = 14) -> pd.Series:
        delta = self.df[self.price_col].diff()
        gain = delta.clip(lower=0)
        loss = -delta.clip(upper=0)

        avg_gain = gain.rolling(window=window).mean()
        avg_loss = loss.rolling(window=window).mean()

        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        rsi[avg_loss == 0] = 100
        return rsi

    def macd(self, fast: int = 12, slow: int = 26, signal: int = 9):
        ema_fast = self.ema(span=fast)
        ema_slow = self.ema(span=slow)
        macd_line = ema_fast - ema_slow
        signal_line = macd_line.ewm(span=signal, adjust=False).mean()
        histogram = macd_line - signal_line
        return pd.DataFrame({
            "MACD": macd_line,
            "Signal": signal_line,
            "Histogram": histogram
        })

    def bollinger_bands(self, window: int = 20, num_std: float = 2.0):
        sma = self.sma(window)
        std = self.df[self.price_col].rolling(window=window).std()
        upper = sma + num_std * std
        lower = sma - num_std * std
        return pd.DataFrame({
            "SMA": sma,
            "Upper": upper,
            "Lower": lower
        })

    # ---------- Summary ----------
    def summary(self) -> dict:
        returns = self.daily_returns().dropna()
        return {
            "Start Date": str(self.df.index.min().date()),
            "End Date": str(self.df.index.max().date()),
            "Start Price": round(float(self.df[self.price_col].iloc[0]), 2),
            "End Price": round(float(self.df[self.price_col].iloc[-1]), 2),
            "Total Return (%)": round(float(self.cumulative_returns().iloc[-1]) * 100, 2),
            "Annualized Volatility (%)": round(float(returns.std() * np.sqrt(252)) * 100, 2),
            "Sharpe Ratio": round(self.sharpe_ratio(), 2),
            "Max Drawdown (%)": round(self.max_drawdown() * 100, 2),
            "Average Daily Volume": int(self.df["Volume"].mean()) if "Volume" in self.df else None,
        }


def generate_trade_signals(df: pd.DataFrame, price_col: str = "Close",
                            short_window: int = 20, long_window: int = 50) -> pd.DataFrame:
    """
    Simple SMA crossover strategy.
    Signal = 1 (buy/hold) when short SMA > long SMA, else 0.
    """
    result = df.copy()
    result["SMA_Short"] = result[price_col].rolling(short_window).mean()
    result["SMA_Long"] = result[price_col].rolling(long_window).mean()
    result["Signal"] = np.where(result["SMA_Short"] > result["SMA_Long"], 1, 0)
    result["Position"] = result["Signal"].diff()  # 1 = buy, -1 = sell
    return result


def backtest_sma_strategy(df: pd.DataFrame, price_col: str = "Close",
                           short_window: int = 20, long_window: int = 50,
                           initial_capital: float = 100000.0) -> pd.DataFrame:
    """
    Backtests the SMA crossover strategy and tracks portfolio value.
    Assumes fully invested when Signal == 1, cash otherwise (no shorting).
    """
    signals = generate_trade_signals(df, price_col, short_window, long_window)
    daily_ret = signals[price_col].pct_change().fillna(0)
    strategy_ret = daily_ret * signals["Signal"].shift(1).fillna(0)

    signals["Strategy_Return"] = strategy_ret
    signals["Buy_Hold_Equity"] = initial_capital * (1 + daily_ret).cumprod()
    signals["Strategy_Equity"] = initial_capital * (1 + strategy_ret).cumprod()
    return signals
