# Market Mastermind

Purpose: A compact research and demo project demonstrating live market data integration,
risk analysis, and a minimal decision-quality engine. This README gives quick-start
instructions and points to the important parts of the repository so contributors can
quickly understand and extend the project.

Motivation: Keep the project approachable for new contributors: clear entry points,
requirements, and test scripts. This file documents where to look and how to run basic
checks locally.

Quick Start
----------

1. Create and activate a virtual environment (recommended):

	Windows:

	```powershell
	python -m venv venv
	venv\Scripts\activate
	```

	macOS / Linux:

	```bash
	python -m venv venv
	source venv/bin/activate
	```

2. Install dependencies (choose a file):

	```bash
	pip install -r requirements.txt
	# or for a smaller set:
	pip install -r requirements_minimal.txt
	```

3. Run a quick verification script to ensure core packages import:

	```bash
	python verify.py
	```

4. Run the live demo (requires internet / yfinance):

	```bash
	python main_live.py
	```

Where to look next
------------------

- `main_live.py` - Live demo connecting to Yahoo Finance via `yfinance`.
- `risk_engine.py` - Risk intelligence engine that analyzes trades and produces reports.
- `src/` - Placeholder modules for expanding simulators, portfolio engine, and utilities.
- `requirements*.txt` - Dependency files; `requirements.txt` is full dev, `requirements_minimal.txt` is small.

Contributing
------------

If you add features, please:
- Update `requirements.txt` if new packages are needed.
- Add tests under `tests/` and keep them small and deterministic where possible.
- Use `black` to format Python files for consistency.

Support
-------

Open an issue or edit this README with any clarifications you think new contributors will need.
