#!/usr/bin/env python3
"""Test that core modules work in new structure"""

import sys
sys.path.append('.')  # Add current directory to Python path

print('🔍 Testing core modules in new structure...')
print('='*50)

try:
    # Test imports
    from core.schemas import Trade, MarketContext
    from core.risk_engine import analyze_trade
    import datetime
    
    print('✅ Core imports successful')
    
    # Create test data
    trade = Trade(
        symbol='AAPL',
        action='BUY', 
        shares=15,
        price=175.25,
        timestamp=datetime.datetime.now().isoformat(),
        reason='Structure test'
    )
    
    context = MarketContext(
        symbol='AAPL',
        price=175.25,
        volatility=0.018,
        trend='UP',
        volume=1250000,
        market_condition='NORMAL'
    )
    
    # Run analysis
    result = analyze_trade(trade, context)
    
    print('✅ Core functionality works!')
    print(f'   Risk Score: {result.get("risk_score", "N/A")}')
    print(f'   Grade: {result.get("decision_grade", "N/A")}')
    
    print('\n🎯 All core modules work in new structure!')
    
except Exception as e:
    print(f'❌ Error: {e}')
    import traceback
    traceback.print_exc()
