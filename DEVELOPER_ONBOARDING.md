````markdown
FILE ROLES & RESPONSIBILITIES

This is a concise reference mapping each important file and folder in the project to its primary role. Use this file to quickly find which module to inspect or edit.

-- Root files/folders

- `main.py`: Primary (default) entrypoint for running the project locally and for testing/backtest flows.
- `main_live.py`: Entrypoint configured for running live trading (connects to live data / order execution logic).
- `risk_engine.py`: High-level orchestration for risk calculations and policies used across the app (exposure limits, sizing rules).
- `schemas.py`: Data schemas and validation models (data contracts used across modules, e.g., pydantic or custom objects).
- `config.yaml`: Central configuration file (API keys, data paths, runtime flags, environment-specific settings).
- `run.bat`: Windows convenience script to launch the app or activate environment and run a default command.
- `trading_session.json`: Saved sample session/state used by the app for reproducible runs or demos.
- `requirements.txt`, `requirements_minimal.txt`, `requirements_optimized.txt`: Python dependency manifests (full, minimal, optimized sets).
- `README.md`: Project overview, usage instructions, quickstart.
- `PROJECT_MASTER.md`: Higher-level project notes, roadmap, or documentation.
- `test_suite.py`: Test harness that runs the collection of project tests.
- `test_risk.py`: Unit / integration tests focused on risk logic and `risk_engine`.
- `venv/`: Local virtual environment (do not edit; contains installed packages).
- `.gitignore`: Git ignore patterns to avoid committing generated files.

-- Data & support folders

- `data/`: Stores datasets and artifacts. Subfolders typically include:
  - `historical/`: Historical market data for backtests.
  - `real_time/`: Streams or snapshots used for live trading or paper/live simulations.
  - `user_data/`: User-specific persisted files (credentials, preferences) — treat this as sensitive.
- `logs/`: Runtime logs, debugging output, or stored traces for later analysis.
- `docs/`: Project documentation, design notes, architecture diagrams.

-- Source code (src/)

- `src/__init__.py`: Package initializer for the `src` module.

- `src/core/market_simulator.py`: Simulates market behavior for backtests and replay tests (data ingestion, price ticks, event loops used by the simulator).
- `src/core/portfolio_engine.py`: Portfolio and order management logic for simulated orders (position accounting, P&L, order matching rules).

- `src/models/trade.py`: Domain model for trades and orders (data structures, serialization helpers, trade-level helpers).
- `src/models/user.py`: User/account model (balance, limits, user metadata).

- `src/utils/data_fetcher.py`: Responsible for loading/transforming market data (CSV/DB loads, API fetch wrappers, caching, resampling).
- `src/utils/risk_calculator.py`: Encapsulates risk math and helper functions called by `risk_engine.py` (VaR, position sizing helpers, margin calc).

- `src/api/` (directory): API endpoints or wrappers (if present, contains HTTP endpoints or client wrappers to expose app state remotely).
- `src/dashboard/` (directory): Dashboard UI/backend glue code for visualization and monitoring (serves metrics, live plots, or web UI code).

-- Tests (tests/ and top-level tests)

- `tests/`: Additional test modules and fixtures (unit and integration tests). Use `test_suite.py` to run the full set.
- `test_risk.py` (top-level): Focused tests for the risk subsystem (keeps quick-check tests near root for convenience).

-- Misc / artifacts

- `hist_data['Close'].iloc[0]` and `hist_data['Volume'].tail(5).mean()`: These appear to be artifact filenames (likely accidental). Treat them as generated data artifacts and safe-to-delete if you want a clean repo.
- `'Trade'` (quoted folder/file): Legacy artifact. Inspect before deleting — may be an export or example.

*** Explanation: updating with expanded FILE_ROLES content to reflect current repository structure, Docker/Postgres setup, runtime commands, and troubleshooting guidance. ***

# FILE ROLES & RESPONSIBILITIES

This document is the canonical developer reference for the repository. It covers file roles, config locations, runtime commands, dependencies, Docker/Postgres development setup, troubleshooting guidance, and operational best practices. Keep this file up-to-date as the project evolves.

## Project Overview

- **Motto**: Build a reproducible, explainable trading decision engine that can be tested locally and scaled to live execution.
- **Short-term goal**: Provide deterministic trade analysis (risk scoring, pattern recognition, recommendations), test coverage and a local development environment with a Postgres database.
- **Long-term goal**: Harden the engine for production — persistent storage, REST API, dashboard, robust CI/CD, secrets management, and safe live execution.

## Motivation & Vision

- **Motivation**: Create a trustworthy, reproducible decision-support system for trading that reduces manual errors and cognitive bias, enables fast experimentation, and makes risk explicit. The repository exists to centralize algorithmic logic, provide deterministic backtests, and enable safe, test-driven progression from research to live deployment.

- **Vision**: Evolve the project into a production-ready platform where strategies are modular, auditable, and observable. Key attributes:
  - Reproducible research workflows and versioned strategy artifacts.
  - Explainable risk scores and human-readable reasoning for automated recommendations.
  - Robust CI/CD with automated tests, migrations (Alembic), and security best practices.
  - Scalable runtime with observability (metrics + traces) and safe execution gates for live trading.

  This vision prioritizes safety, transparency, and developer productivity so that research, ops, and risk teams can collaborate effectively.

## Top-level files & folders (concise)

- `main.py` — local entrypoint for backtests and development runs.
- `main_live.py` — entrypoint tailored for live execution (connectors to order execution and live data).
- `risk_engine.py` — legacy/compatibility risk engine with `RiskIntelligenceEngine`, `analyze_trade`, and compatibility aliases (`RiskEngine`). Used for quick imports and tests.
- `core/` — structured package with the refactored engine and domain objects (preferred for new development).
  - `core/schemas.py` — `Trade` and `MarketContext` used by `core` modules.
  - `core/risk_engine.py` — refactored engine implementation used by `core` imports.
- `src/` — supporting modules, utilities, and simulator code.
- `docker-compose.yml`, `init.sql`, `pg_hba.conf` — local Postgres development setup.
- `requirements.txt`, `requirements_minimal.txt`, `requirements_optimized.txt` — dependency manifests (pin versions for reproducibility).
- `README.md` — high-level setup and quickstart guide.
- `FILE_ROLES.md` — this file.

## Core modules and responsibilities (detailed)

- `core/schemas.py`:
  - `Trade` fields: `symbol`, `action`, `shares` (or `quantity`), `price`, `timestamp`, `reason`, `metrics`.
  - `MarketContext` fields: `symbol`, `price`, `volatility`, `trend`, `volume`, `market_condition`.
  - Use `.to_dict()` and `.from_dict()` for cross-module compatibility.

- `core/risk_engine.py`:
  - Main engine class processes trades and market context to produce `risk_assessment`, `pattern_recognition`, `decision_quality`, and `learning_points`.
  - Keep rule tuning in `_load_risk_rules()` and pattern definitions in `_load_pattern_library()`.

- `risk_engine.py` (root):
  - Backwards-compatible wrapper around the engine, exposes `analyze_trade(trade, market_context)` and `RiskEngine` alias.
  - Contains helper functions for batch analysis and reporting.

- `src/utils/data_fetcher.py`:
  - Data ingestion and caching. Responsibilities: fetch from CSV/DB/APIs, apply resampling, return DataFrames.

- `src/utils/risk_calculator.py`:
  - Numeric risk functions: VaR approximations, volatility transforms, normalized scoring helpers.

## Configuration & environment

- `config.yaml` — central configuration (paths, flags, API keys). Example keys:
  - `data_path` (string)
  - `live_mode` (bool)
  - `database.url` or separate DB fields (`host`, `port`, `user`, `password`, `db`)

- Environment variables used or recommended:
  - `DATABASE_URL` — canonical database URI
  - `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` — used by `docker-compose` for local DB
  - `PYTHONIOENCODING=utf-8` and `PYTHONUTF8=1` — ensure subprocess output captures Unicode in `check_system.py`

## Docker / Postgres development setup

- Container name: `market-mastermind-db` (defined in `docker-compose.yml`).
- Volume: `market_mastermind_postgres_data` (persisted DB data).
- Default local credentials used for development (change for production):
  - user: `trader`
  - password: `trader123`
  - database: `market_mastermind`

- Initialization:
  - `init.sql` runs only when Postgres data directory is empty (first startup after volume creation).
  - `pg_hba.conf` mount is honored on first init or if you replace file in data dir and reload config. Reinitialization (removing volume) is required to apply some changes.

## Dependencies (key)

- Core pinned versions (see `requirements.txt`):
  - `yfinance==0.2.28`
  - `pandas==2.0.3`
  - `numpy==1.24.3`
  - `fastapi==0.104.1`, `uvicorn==0.24.0`, `pydantic==2.5.0` (optional web layer)
  - `psycopg2-binary==2.9.11` (Postgres adapter)

## Tests and system verification

- `check_system.py` — quick diagnostic for Python version, file presence, imports, risk engine, and running `test_risk.py`.
- `test_risk.py` — smoke test for `RiskIntelligenceEngine` or `core/risk_engine` compatibility.
- Use `pytest` for the wider test suite. Aim to keep core logic fully unit-tested.

## Runbook (quick commands)

Activate venv (Windows PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
.\venv\Scripts\pip.exe install -r requirements.txt
```

Start local Postgres:

```powershell
docker-compose up -d
```

Reinitialize Postgres (destroys data):

```powershell
docker-compose down -v
docker-compose up -d
```

Run system checks and tests:

```powershell
.\venv\Scripts\python.exe check_system.py
.\venv\Scripts\python.exe -m pytest -q
```

Start backend server (if backend exists):

```powershell
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Troubleshooting & common pitfalls

- **Docker daemon not running**: Start Docker Desktop. Error: `open //./pipe/dockerDesktopLinuxEngine` indicates Docker Desktop is down.
- **`psycopg2` import errors**: install with `pip install psycopg2-binary` and add to `requirements.txt`.
- **Postgres auth errors**: verify `POSTGRES_USER` / `POSTGRES_PASSWORD`, inspect container logs (`docker logs market-mastermind-db`), check `pg_hba.conf` and remember a data volume may preserve prior state.
- **Unicode in test output**: set `PYTHONIOENCODING=utf-8` or `PYTHONUTF8=1` for subprocess captures.

## Security & operational notes

- This repo includes development credentials and files for convenience. For production:
  - Use a secrets manager for DB credentials.
  - Use TLS for network connections and encryption at rest when possible.
  - Harden `pg_hba.conf` to limit access and disable `trust` in production.

## Development & contribution suggestions

- Keep domain logic in `core/`, small utilities in `src/utils/`.
- Add `pre-commit` with `black`, `ruff`, `isort` to keep style consistent.
- Add `CHANGELOG.md` and document notable changes; update `FILE_ROLES.md` with structural changes.

## Backup & recovery (development)

- Backup DB:
  - `docker exec -t market-mastermind-db pg_dump -U trader market_mastermind > backup.sql`
- Restore by reimporting `psql -U trader -d market_mastermind < backup.sql` inside container or via `psql` client.

## Monitoring & observability (recommendations)

- Export metrics (Prometheus) for: trade counts, win rate, avg position size, risk score distribution, latency of analysis.
- Centralize logs (Loki/ELK) to correlate analysis with runtime behavior.

## Next suggested tasks (roadmap)

1. Add `pre-commit` and CI to run `check_system.py`, `pytest`, and linters on PRs.
2. Introduce Alembic migrations and move away from `init.sql` for production DB migrations.
3. Implement a basic FastAPI wrapper to accept trade submissions and return `analyze_trade` results.
4. Add a simple Grafana dashboard for risk metrics and trading performance.

---

If you'd like, I can also:
- Add `.pre-commit-config.yaml` and install recommended hooks.
- Create `CHANGELOG.md` and add a recent entry summarizing compatibility/DB changes.
- Commit `FILE_ROLES.md` and related docker/init files to Git with a descriptive commit message.

Keep this file up-to-date; it is the single source of truth for architecture, ops, and onboarding.

````
