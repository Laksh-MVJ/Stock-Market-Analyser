"""
visualizer.py
Plotting helpers for price, indicators, and strategy performance.
"""

import matplotlib.pyplot as plt


def plot_price_with_ma(df, sma_20, sma_50, title="Price with Moving Averages", save_path=None):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(df.index, df["Close"], label="Close", linewidth=1.2)
    ax.plot(sma_20.index, sma_20, label="SMA 20", linewidth=1)
    ax.plot(sma_50.index, sma_50, label="SMA 50", linewidth=1)
    ax.set_title(title)
    ax.set_xlabel("Date")
    ax.set_ylabel("Price")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=150)
    return fig


def plot_rsi(rsi_series, title="RSI (14)", save_path=None):
    fig, ax = plt.subplots(figsize=(12, 3))
    ax.plot(rsi_series.index, rsi_series, color="purple", linewidth=1.2)
    ax.axhline(70, color="red", linestyle="--", linewidth=0.8)
    ax.axhline(30, color="green", linestyle="--", linewidth=0.8)
    ax.set_title(title)
    ax.set_ylabel("RSI")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=150)
    return fig


def plot_macd(macd_df, title="MACD", save_path=None):
    fig, ax = plt.subplots(figsize=(12, 4))
    ax.plot(macd_df.index, macd_df["MACD"], label="MACD", linewidth=1.2)
    ax.plot(macd_df.index, macd_df["Signal"], label="Signal", linewidth=1.2)
    ax.bar(macd_df.index, macd_df["Histogram"], label="Histogram", color="grey", alpha=0.4)
    ax.set_title(title)
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=150)
    return fig


def plot_bollinger(df, bands_df, title="Bollinger Bands", save_path=None):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(df.index, df["Close"], label="Close", linewidth=1.2)
    ax.plot(bands_df.index, bands_df["SMA"], label="SMA", linewidth=1)
    ax.plot(bands_df.index, bands_df["Upper"], label="Upper Band", linestyle="--", linewidth=1)
    ax.plot(bands_df.index, bands_df["Lower"], label="Lower Band", linestyle="--", linewidth=1)
    ax.fill_between(bands_df.index, bands_df["Lower"], bands_df["Upper"], alpha=0.1)
    ax.set_title(title)
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=150)
    return fig


def plot_strategy_equity(signals_df, title="Strategy vs Buy & Hold", save_path=None):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(signals_df.index, signals_df["Buy_Hold_Equity"], label="Buy & Hold")
    ax.plot(signals_df.index, signals_df["Strategy_Equity"], label="SMA Crossover Strategy")
    ax.set_title(title)
    ax.set_ylabel("Portfolio Value")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=150)
    return fig
