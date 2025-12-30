"""Market Simulator (placeholder)
Purpose: Provide a dedicated module to simulate market price paths for backtesting.
Motivation: Keep simulation logic separate from live-data code so one can test strategies
			deterministically without network calls.
Technique: Implement generators or series builders (GBM, jump-diffusion, resampled history).
Requirements: `numpy` and `pandas` for numerical operations and time-series handling.

Note: This file is intentionally a template. Add functions such as:
- `simulate_gbm(...)` to simulate geometric Brownian motion
- `resample_historical(...)` to create realistic test traces
"""

import numpy as np
import pandas as pd


def simulate_gbm(start_price: float, days: int = 252, mu: float = 0.1, sigma: float = 0.2) -> pd.Series:
	"""Simulate a simple geometric Brownian motion price series.

	Returns a pandas Series indexed by integer day with simulated prices.
	"""
	dt = 1 / 252
	prices = [start_price]
	for _ in range(days - 1):
		shock = np.random.normal((mu - 0.5 * sigma ** 2) * dt, sigma * np.sqrt(dt))
		prices.append(prices[-1] * np.exp(shock))
	return pd.Series(prices)
