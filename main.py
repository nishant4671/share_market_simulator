"""Main entry script for Market Mastermind.
Purpose: Provide a lightweight entrypoint to run demos or delegate to other modules.
Motivation: Keep `main.py` minimal so it can be used by `run.bat`, Docker, or CI.
Technique: Small CLI-style main guard with instructions and optional quick demos.
Requirements: No heavy imports here to keep startup fast; optional modules imported lazily.
"""

import sys


def main():
	# Simple launcher that informs the user how to run the more feature-rich demos.
	print("Market Mastermind - main launcher")
	print("")
	print("Available quick actions:")
	print("  1) Run `python main_live.py` for the live demo (requires yfinance and internet)")
	print("  2) Run `python risk_engine.py` to run risk engine tests")
	print("  3) Run any script in the project root for quick checks")


if __name__ == '__main__':
	# Allow optional numeric command to select behavior in future expansions.
	main()
