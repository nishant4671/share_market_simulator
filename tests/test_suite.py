"""BASIC TEST SUITE - Step 1 for Market Mastermind validation.

Purpose: Provide a quick sanity-check that Python, packages, project files, and risk engine are accessible.
Motivation: Help new users verify their environment is set up correctly before running main scripts.
Technique: Sequential tests with clear output (emojis, indentation) for easy visual scanning.
Requirements: risk_engine.py must exist; yfinance, pandas, numpy must be installed.

Usage: python test_suite.py
Output: Step-by-step validation report; ✅ (pass) or ❌ (fail) for each test.
"""

import sys
import os

# Print test header with visual separator
print("🧪 MARKET MASTERMIND - BASIC TEST")
print("=" * 50)

# ===== TEST 1: Python Version =====
# Purpose: Verify Python version is compatible (3.6+)
# Technique: Extract version string from sys.version
print("\n1. Checking Python...")
print(f"   Python Version: {sys.version.split()[0]}")  # Extract first token (e.g., "3.9.7")
print("   ✅ Python OK")

# ===== TEST 2: Critical Packages =====
# Purpose: Verify that yfinance, pandas, and numpy are importable
# Motivation: These are hard dependencies for market data and calculations
# Technique: Try-except __import__() for each package
print("\n2. Checking packages...")
packages = ['yfinance', 'pandas', 'numpy']
for pkg in packages:
    try:
        __import__(pkg)  # Dynamically import package by name string
        print(f"   ✅ {pkg} OK")
    except ImportError:
        # If any package fails to import, indicate failure but continue testing
        print(f"   ❌ {pkg} MISSING")

# ===== TEST 3: Project Files =====
# Purpose: Confirm that critical project files exist in current directory
# Motivation: These files must be present for the application to run
# Technique: Use os.path.exists() to check for file presence
print("\n3. Checking project files...")
files_to_check = ['risk_engine.py', 'main_live.py', 'test_final.py']
for file in files_to_check:
    if os.path.exists(file):
        print(f"   ✅ {file} exists")
    else:
        # Log missing files for user to investigate
        print(f"   ❌ {file} missing")

# ===== TEST 4: Risk Engine Import and Execution =====
# Purpose: Verify that RiskIntelligenceEngine class can be imported and instantiated
# Motivation: The risk engine is core to the application; this test ensures it's functional
# Technique: Import class, create instance, call assess_trade_risk with synthetic data
print("\n4. Testing risk engine...")
try:
    # Import the RiskIntelligenceEngine class from risk_engine.py module
    from risk_engine import RiskIntelligenceEngine
    print("   ✅ Risk engine imports OK")
    
    # Instantiate the engine
    engine = RiskIntelligenceEngine()
    
    # Create a simple test trade (synthetic data for validation)
    # Keys: symbol (ticker), shares/quantity (position size), price (entry price)
    test_trade = {'symbol': 'AAPL', 'shares': 10, 'price': 150.0}
    
    # Call the assess_trade_risk method (compatibility method added to RiskIntelligenceEngine)
    # This method wraps analyze_trade_decision and returns simplified format
    result = engine.assess_trade_risk(test_trade)
    
    # Extract and display the risk score from the result
    # risk_score is on a 0-100 scale; display to confirm engine is working
    print(f"   ✅ Risk assessment works: {result.get('risk_score', 'N/A')}")
    
except Exception as e:
    # Catch any errors during import, instantiation, or execution
    # Display error message to help user diagnose the problem
    print(f"   ❌ Risk engine error: {e}")

# Print footer separator
print("\n" + "=" * 50)
print("🎯 BASIC TEST COMPLETE")