# MARKET MASTERMIND - PROJECT MASTER DOCUMENT
**Version:** 1.0 | **Last Updated:** 2025-12-27 | **Status:** Development

## 🎯 CORE VISION
"I understand how this really works — I'm not guessing anymore."
- **Primary Goal:** Build an educational market simulation that explains WHY trades work/fail
- **Non-Negotiable:** Zero real money, free tools only, deterministic logic
- **Target User:** Beginners who want deep understanding, not just execution

## 🏗️ ARCHITECTURE OVERVIEW
market_mastermind/
├── main_live.py # Live trading system with real market data
├── risk_engine.py # Risk Intelligence Engine (Core Brain)
├── schemas.py # Data contracts (NEW - Standardization)
├── PROJECT_MASTER.md # This document
├── test_suite.py # Comprehensive testing
├── venv/ # Python 3.13 virtual environment
└── trading_session.json # Generated session data


## 📦 TECHNOLOGY STACK
| Component | Technology | Purpose |
|-----------|------------|---------|
| **Language** | Python 3.13.6 | Core programming language |
| **Market Data** | yfinance 0.2.33 | Real-time stock prices |
| **Data Processing** | pandas, numpy | Data manipulation and analysis |
| **Risk Engine** | Custom rule-based system | Trade analysis and scoring |
| **Development** | VS Code, Git, Windows 11 | Development environment |

## 🔑 CORE TERMINOLOGIES
### **Data Terms**
- **Trade:** A single buy or sell transaction
- **Portfolio:** Collection of all current positions
- **Position:** A specific holding (e.g., 10 shares of AAPL)
- **P&L:** Profit and Loss (current vs entry price)
- **Risk Score:** 0-100 metric of trade safety (higher = safer)

### **System Terms**
- **Risk Intelligence Engine:** Analyzes trades, provides insights
- **Market Context:** Current market conditions (trend, volatility)
- **Behavior Pattern:** Trader's habitual trading style
- **Quality Grade:** Letter grade (A+ to D) for decision quality

## 📊 DATA SCHEMAS (NON-NEGOTIABLE)
### **Trade Object (ALL modules must use this)**
```python
{
    "symbol": "AAPL",           # Stock symbol (uppercase)
    "action": "BUY",            # "BUY" or "SELL"
    "shares": 10,               # Number of shares (NOT 'quantity')
    "price": 150.50,            # Price per share at execution
    "reason": "Breakout above resistance",  # Human-readable reason
    "timestamp": "2025-12-27T10:30:00",  # ISO format with 'T'
    "metrics": {                # Optional technical metrics
        "volatility": 25.5,
        "trend": "UP"
    }
}
{
    "balance": 10000.00,        # Available cash
    "positions": {              # Current holdings
        "AAPL": {
            "shares": 10,
            "avg_price": 150.50,
            "entry_time": "2025-12-27T10:30:00"
        }
    }
}

SYSTEM INTERFACES
Risk Intelligence Engine API

# Input
analyze_trade_decision(trade: Trade, market_context: MarketContext)

# Output
{
    "risk_assessment": {"overall_risk_score": 85},
    "decision_quality": {"grade": "A", "score": 90},
    "learning_points": ["List of actionable insights"]
}

Trading System API

# Methods
intelligent_buy(symbol: str, shares: int, reason: str) -> Trade
intelligent_sell(symbol: str, shares: int, reason: str) -> Trade

