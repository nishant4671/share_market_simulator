print("🧪 INTEGRATION TEST: Risk Engine + Schemas")
print("="*50)

try:
    # Import everything
    from schemas import Trade, MarketContext
    from risk_engine import analyze_trade
    import datetime
    
    print("✅ Step 1: Imports successful")
    
    # Create a test trade
    test_trade = Trade(
        symbol="AAPL",
        action="BUY",
        shares=15,
        price=175.25,
        timestamp=datetime.datetime.now().isoformat(),
        reason="Testing integration"
    )
    
    print(f"✅ Step 2: Created Trade: {test_trade}")
    
    # Create market context
    test_context = MarketContext(
        symbol="AAPL",
        price=175.25,
        volatility=0.018,
        trend="UP",
        volume=1250000,
        market_condition="NORMAL"
    )
    
    print(f"✅ Step 3: Created MarketContext for {test_context.symbol}")
    
    # Run analysis
    print("🔍 Step 4: Running risk analysis...")
    result = analyze_trade(test_trade, test_context)
    
    print("✅ Step 5: Analysis complete!")
    print(f"   Risk Score: {result.get('risk_score', 'N/A')}")
    print(f"   Grade: {result.get('decision_grade', 'N/A')}")
    print(f"   Patterns: {result.get('patterns', [])}")
    print(f"   Learning: {result.get('learning_point', 'N/A')}")
    
    print("\n🎯 INTEGRATION TEST PASSED! System foundation is solid.")
    
except Exception as e:
    print(f"❌ Integration test failed: {e}")
    import traceback
    traceback.print_exc()
    print("\n⚠️  Need to fix this before proceeding")
