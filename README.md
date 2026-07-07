# Alpha Factor Research

Builds and evaluates a simple price-momentum factor across a basket of
large-cap tech stocks, using the standard quantile-bucket + Information
Coefficient (IC) methodology from factor research.

## What it does

1. Downloads daily prices for `AAPL, MSFT, GOOGL, AMZN, META, NFLX, NVDA,
   TSLA` (2018-01-01 → 2024-01-01) via `yfinance`.
2. Computes a **3-month momentum factor** (`pct_change(63)`) and **1-month
   forward returns** (`pct_change(21).shift(-21)`) per stock per date.
3. Buckets stocks into 5 quantiles by momentum on each date.
4. Reports the average forward return per quantile — a well-behaved momentum
   factor should show a monotonic increase from bottom to top quantile.
5. Computes the **Information Coefficient** (cross-sectional Spearman/Pearson
   correlation between momentum and forward return, averaged over time) as a
   summary statistic of factor predictive power.
6. Plots average future returns by momentum quantile as a bar chart.

## Setup

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python alpha_factor_research.py
```

Requires internet access for the `yfinance` price download.

## Customize

- Swap `stocks` for a different universe (larger universes give more reliable
  IC estimates).
- Change the momentum lookback (`63` trading days ≈ 3 months) or the forward
  return horizon (`21` trading days ≈ 1 month) to test other factor
  definitions.

## Disclaimer

Educational use only. An 8-stock universe is far too small for statistically
reliable factor conclusions — real factor research typically uses hundreds to
thousands of names and multiple market regimes.
