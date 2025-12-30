"""Trade model template.
Purpose: Define a small data class representing a trade for type-safety and clarity.
Motivation: Use in tests and higher-level modules to pass well-formed trade objects.
Technique: Keep a minimal dataclass with serialization helpers.
Requirements: Python 3.7+ for dataclasses (or install `dataclasses` backport if needed).
"""

from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Dict


@dataclass
class Trade:
	symbol: str
	action: str
	quantity: int
	price: float
	reason: str
	timestamp: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

	def to_dict(self) -> Dict:
		"""Serialize dataclass to plain dict for persistence or JSON."""
		return asdict(self)
