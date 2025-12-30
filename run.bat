@echo off
REM Purpose: Simple helper to run the project on Windows.
REM Motivation: Provide a one-command way for Windows users to activate a venv and run `main.py`.

echo Starting Market Mastermind...

REM -- Activate virtual environment (assumes `venv` created at project root)
REM Technique: Call the activation script so subsequent `python` uses the venv interpreter.
REM Requirement: Create a virtual environment first via `python -m venv venv`.
call venv\Scripts\activate

REM -- Run the main application. `main.py` provides pointers to other demos.
python main.py

REM Pause at the end so console output can be reviewed when launched by double-click.
pause
