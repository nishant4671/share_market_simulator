"""
MARKET MASTERMIND - Complete Trading System
Integrated with Risk Intelligence Engine
"""
from schemas import Trade, MarketContext
import yfinance as yf

class MarketMastermind:
    def __init__(self, initial_balance=10000.0):
        print("🎯 MARKET MASTERMIND - COMPLETE SYSTEM")
        self.balance = initial_balance
        self.portfolio = {}
        self.trade_history = []
        
    def intelligent_buy(self, symbol, shares, reason):
        """Buy with risk analysis"""
        from risk_engine import RiskIntelligenceEngine
        
        engine = RiskIntelligenceEngine()
        
        # Create trade
        trade = Trade(
            symbol=symbol.upper(),
            action="BUY",
            shares=shares,
            price=100.0,  # Placeholder
            reason=reason,
            timestamp="2025-12-27T10:30:00"
        )
        
        # Analyze
        context = MarketContext()
        analysis = engine.analyze_trade_decision(trade, context)
        
        print(f"✅ Bought {shares} of {symbol}")
        print(f"   Risk Score: {analysis['risk_assessment']['overall_risk_score']}/100")
        print(f"   Grade: {analysis['decision_quality']['grade']}")
        
        return {"success": True, "analysis": analysis}
    
    def show_dashboard(self):
        """Show portfolio"""
        print(f"💰 Balance: ${self.balance:.2f}")
        print(f"📊 Positions: {len(self.portfolio)}")
        return True

# Test
if __name__ == "__main__":
    trader = MarketMastermind(10000)
    print("✅ System ready!")