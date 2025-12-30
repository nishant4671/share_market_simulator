"""Simple test for risk_engine.py
Purpose: Verify that the risk intelligence engine can be imported and basic methods work.
Motivation: Provide a quick smoke test for CI or local development.
Technique: Import the engine, create it, and run a simple trade through risk assessment.
Requirements: `risk_engine.py` present in the same directory.
"""

print("🧠 TESTING RISK ENGINE")
print("=" * 40)

try:
    # Import the engine class and utility functions from risk_engine module
    from risk_engine import RiskIntelligenceEngine
    
    print("✅ Import successful!")
    
    # Create engine instance with default risk rules and pattern library
    engine = RiskIntelligenceEngine()
    print("✅ Engine created!")
    
    # Define a simple test trade dict with required fields
    test_trade = {
        'symbol': 'AAPL',
        'quantity': 10,
        'price': 150.0,
        'action': 'BUY',
        'timestamp': '2024-01-01T10:00:00',
        'reason': 'Test trade'
    }
    
    # Test core risk assessment method on a single trade
    result = engine._assess_trade_risk(test_trade)
    print(f"✅ Risk assessment works!")
    print(f"   Risk Score: {result.get('overall_risk_score', 'N/A')}")
    print(f"   Position Size Risk: {result.get('position_size_risk', 'N/A')}")
    
    # Test pattern identification using the test trade
    patterns = engine._identify_patterns(test_trade, {'trend': 'UP'})
    print(f"✅ Pattern analysis works!")
    print(f"   Patterns Found: {patterns.get('pattern_count', 0)}")
    
except ImportError as e:
    # If risk_engine.py is missing or has import errors, report it clearly
    print(f"❌ Import failed: {e}")
    print("\n🔧 Troubleshooting: Ensure `risk_engine.py` exists in the same directory")
except Exception as e:
    # Catch any runtime errors during test execution
    print(f"❌ Error: {e}")
    # Print full traceback to help identify the issue
    import traceback
    traceback.print_exc()

print("\n" + "=" * 40)
print("🎯 Risk engine test complete!")
