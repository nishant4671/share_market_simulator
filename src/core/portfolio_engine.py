"""Portfolio Engine (template)
Purpose: Encapsulate portfolio accounting, P&L calculation, and position management.
Motivation: Centralize position bookkeeping so trading logic can be stateless and testable.
Technique: Use simple dicts for holdings and methods to apply trades and compute metrics.
Requirements: `pandas` and `numpy` if persisting or calculating advanced metrics.

This file provides a minimal `Portfolio` class as a starting point.
"""

from typing import Dict
import pandas as pd


class Portfolio:
	"""A simple in-memory portfolio tracker.

	Attributes:
		cash: float - current cash balance
		holdings: Dict[str, int] - symbol -> share count
	"""

	def __init__(self, starting_cash: float = 10000.0):
		self.cash = starting_cash
		self.holdings: Dict[str, int] = {}

	def apply_trade(self, symbol: str, action: str, quantity: int, price: float) -> None:
		"""Apply a buy/sell trade to update cash and holdings.

		Note: No slippage, fees, or partial fills are modeled here.
		"""
		if action.upper() == 'BUY':
			cost = quantity * price
			self.cash -= cost
			self.holdings[symbol] = self.holdings.get(symbol, 0) + quantity
		elif action.upper() == 'SELL':
			revenue = quantity * price
			self.cash += revenue
			self.holdings[symbol] = max(0, self.holdings.get(symbol, 0) - quantity)

	def value(self, price_map: Dict[str, float]) -> float:
		"""Compute total portfolio value given a mapping of current prices."""
		total = self.cash
		for sym, qty in self.holdings.items():
			total += qty * price_map.get(sym, 0.0)
		return total
