#!/usr/bin/env python3
"""
Quick system check for Market Mastermind
Run with: python check_system.py
"""

import os
import sys
import importlib

def check_python():
    """Check Python version"""
    version = sys.version_info
    print(f"Python: {sys.version.split()[0]}")
    if version >= (3, 8):
        print("✅ Python version OK (3.8+)")
        return True
    else:
        print("❌ Need Python 3.8 or higher")
        return False

def check_files():
    """Check essential files exist"""
    required = [
        'risk_engine.py',
        'schemas.py',
        'test_risk.py',
        'test_suite.py'
    ]
    
    print("\n📁 File Check:")
    all_exist = True
    for file in required:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")
            all_exist = False
    
    return all_exist

def check_imports():
    """Check if modules import correctly"""
    print("\n📦 Import Check:")
    
    modules = [
        ('risk_engine', ['analyze_trade', 'RiskEngine']),
        ('schemas', ['Trade', 'MarketContext'])
    ]
    
    all_imported = True
    for module_name, attributes in modules:
        try:
            module = importlib.import_module(module_name)
            print(f"✅ {module_name}")
            
            # Check specific functions/classes
            for attr in attributes:
                if hasattr(module, attr):
                    print(f"  └── {attr} ✓")
                else:
                    print(f"  └── {attr} ✗")
                    all_imported = False
                    
        except ImportError as e:
            print(f"❌ {module_name}: {e}")
            all_imported = False
    
    return all_imported

def check_risk_engine():
    """Test risk engine functionality"""
    print("\n🧪 Risk Engine Test:")
    try:
        from risk_engine import analyze_trade
        from schemas import Trade, MarketContext
        import datetime
        
        # Create test data
        trade = Trade(
            symbol="TEST",
            action="BUY",
            shares=10,
            price=100,
            timestamp=datetime.datetime.now().isoformat(),
            reason="System check"
        )
        
        # Build a MarketContext using the schema fields in `schemas.MarketContext`
        context = MarketContext(
            market_trend="NEUTRAL",
            vix_level=20.0,
            sector_performance={"TEST": 0.0},
            economic_calendar="Normal"
        )
        
        result = analyze_trade(trade, context)
        
        print(f"✅ Risk engine functional")
        print(f"   Risk Score: {result.get('risk_score', 'N/A')}")
        print(f"   Grade: {result.get('decision_grade', 'N/A')}")
        return True
        
    except Exception as e:
        print(f"❌ Risk engine test failed: {e}")
        return False

def check_tests():
    """Run quick tests"""
    print("\n⚡ Quick Tests:")
    try:
        import subprocess
        
        # Run risk engine tests
        # Ensure subprocess uses UTF-8 to avoid encoding issues when capturing output
        env = os.environ.copy()
        env.update({
            'PYTHONIOENCODING': 'utf-8',
            'PYTHONUTF8': '1'
        })

        result = subprocess.run(
            [sys.executable, "test_risk.py"],
            capture_output=True,
            text=True,
            env=env
        )
        
        if result.returncode == 0:
            print("✅ test_risk.py passes")
            return True
        else:
            print("❌ test_risk.py fails")
            if result.stderr:
                print(f"   Error: {result.stderr[:100]}")
            return False
            
    except Exception as e:
        print(f"❌ Cannot run tests: {e}")
        return False

def main():
    """Run all checks"""
    print("\n" + "="*60)
    print("🔍 MARKET MASTERMIND - SYSTEM DIAGNOSTIC")
    print("="*60)
    
    checks = [
        ("Python Version", check_python()),
        ("Essential Files", check_files()),
        ("Module Imports", check_imports()),
        ("Risk Engine", check_risk_engine()),
        ("Tests", check_tests())
    ]
    
    print("\n" + "="*60)
    print("📊 SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in checks if result)
    total = len(checks)
    
    for name, result in checks:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{name}: {status}")
    
    print(f"\n🎯 Result: {passed}/{total} checks passed")
    
    if passed == total:
        print("\n🚀 SYSTEM READY FOR DEVELOPMENT!")
        print("\nNext steps:")
        print("1. Build main_live.py (trading system)")
        print("2. Create web_dashboard.py")
        print("3. Integrate yfinance for real data")
    else:
        print("\n⚠️  SYSTEM NEEDS FIXING")
        print("\nPriority fixes:")
        for name, result in checks:
            if not result:
                print(f"  - Fix {name}")

if __name__ == "__main__":
    main()

    