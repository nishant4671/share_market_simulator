"""Core package for Market Mastermind.
Purpose: Package initializer for core simulation and portfolio modules.
Motivation: Expose convenient symbols and keep package imports tidy.
Technique: Import commonly used classes at package level for easier access.
"""

from .portfolio_engine import Portfolio
from .market_simulator import simulate_gbm

__all__ = ["Portfolio", "simulate_gbm"]
