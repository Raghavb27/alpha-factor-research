import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

stocks = ["AAPL", "MSFT", "GOOGL", "AMZN", "META", "NFLX", "NVDA", "TSLA"]
data = yf.download(
    stocks,
    start="2018-01-01",
    end="2024-01-01",
    auto_adjust=True
)

prices = data["Close"]

daily_returns = prices.pct_change()
momentum_3m = prices.pct_change(63)
future_returns_1m = prices.pct_change(21).shift(-21)

factor_data = momentum_3m.stack().to_frame("momentum")
factor_data["future_return"] = future_returns_1m.stack()
factor_data = factor_data.dropna()

factor_data["quantile"] = (
    factor_data.groupby("Date")["momentum"]
    .transform(lambda x: pd.qcut(x, 5, labels=False))
)

stocks_by_quantile = (
    factor_data
    .groupby("quantile")
    .apply(lambda x: list(x.index.get_level_values(1).unique()))
)
print(stocks_by_quantile)

avg_returns = factor_data.groupby("quantile")["future_return"].mean()
print(avg_returns)
avg_returns.plot(kind="bar", title="Future Returns by Momentum Rank")
plt.show()

ic = factor_data.groupby("Date")[["momentum", "future_return"]].corr().iloc[0::2, -1]
print("Average IC:", ic.mean())