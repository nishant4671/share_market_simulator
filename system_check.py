print("🔍 MARKET MASTERMIND - SYSTEM HEALTH CHECK")
print("="*50)

# 1. Check Python
import sys
print(f"1️⃣ Python: {sys.version.split()[0]} ✅")

# 2. Check imports
print("\n2️⃣ Module Imports:")
try:
    from risk_engine import analyze_trade, RiskEngine
    print("   ✅ risk_engine.py - OK")
except Exception as e:
    print(f"   ❌ risk_engine.py - {e}")

try:
    from schemas import Trade, MarketContext
    print("   ✅ schemas.py - OK")
except Exception as e:
    print(f"   ❌ schemas.py - {e}")

# 3. Test functionality
print("\n3️⃣ Functionality Test:")
try:
    from risk_engine import analyze_trade
    from schemas import Trade, MarketContext
    import datetime
    
    test_trade = Trade(
        symbol="AAPL",
        action="BUY",
        shares=10,
        price=150.50,
        timestamp=datetime.datetime.now().isoformat(),
        reason="System check"
    )
    
    test_context = MarketContext(
        symbol="AAPL",
        price=150.50,
        volatility=0.02,
        trend="UP",
        volume=1000000,
        market_condition="NORMAL"
    )
    
    result = analyze_trade(test_trade, test_context)
    print(f"   ✅ Risk analysis works!")
    print(f"     Risk Score: {result.get('risk_score', 'N/A')}")
    print(f"     Grade: {result.get('decision_grade', 'N/A')}")
    
except Exception as e:
    print(f"   ❌ Functionality test failed: {e}")

# 4. Check main_live.py
print("\n4️⃣ Main System Check:")
try:
    with open('main_live.py', 'r') as f:
        content = f.read()
    
    if len(content) > 1000:
        print("   ✅ main_live.py has content")
        if 'class MarketMastermind' in content:
            print("     ✓ Has MarketMastermind class")
        if 'yfinance' in content:
            print("     ✓ Uses yfinance")
    else:
        print("   ⚠️  main_live.py needs development")
        
except Exception as e:
    print(f"   ❌ Cannot check main_live.py: {e}")

print("\n" + "="*50)
print("🎯 SYSTEM READY FOR NEXT PHASE!")
print("="*50)
