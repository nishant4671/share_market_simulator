# backend/services.py - Business logic services
import asyncio
import yfinance as yf
import pandas as pd
from typing import Dict, List, Optional
import datetime
import json

# Import core modules
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.schemas import Trade, MarketContext
from core.risk_engine import analyze_trade


from backend.models import TradeCreate, TradeResponse, PortfolioResponse, MarketDataResponse

# Global portfolio state (in-memory for simulation, will move to DB)
class PortfolioState:
    def __init__(self):
        self.initial_capital = 10000.0
        self.available_cash = 10000.0
        self.positions: Dict[str, int] = {}  # symbol -> shares
        self.trade_history: List[TradeRecord] = []
    
    async def update_from_db(self, session):
        """Update portfolio state from database"""
        # This would query the database for the latest state
        pass

portfolio = PortfolioState()

async def execute_trade_service(trade_request: TradeCreate) -> TradeResponse:
    """Execute a simulated trade with full risk analysis"""
    try:
        # Get current market price
        market_data = await get_market_data_service(trade_request.symbol)
        current_price = market_data.current_price
        
        # Create domain objects
        trade = Trade(
            symbol=trade_request.symbol,
            action=trade_request.action.value,
            shares=trade_request.shares,
            price=current_price,
            timestamp=datetime.datetime.now().isoformat(),
            reason=trade_request.reason
        )
        
        # Create market context (simplified - would use real market data)
        market_context = MarketContext(
            symbol=trade_request.symbol,
            price=current_price,
            volatility=0.02,  # Would calculate from historical data
            trend="UP",  # Would determine from trend analysis
            volume=market_data.volume,
            market_condition="NORMAL"
        )
        
        # Run risk analysis
        analysis = analyze_trade(trade, market_context)
        
        # Execute trade (simulated)
        trade_success = False
        if trade.action == "BUY":
            cost = trade.shares * trade.price
            if portfolio.available_cash >= cost:
                portfolio.available_cash -= cost
                portfolio.positions[trade.symbol] = portfolio.positions.get(trade.symbol, 0) + trade.shares
                trade_success = True
        else:  # SELL
            if trade.symbol in portfolio.positions and portfolio.positions[trade.symbol] >= trade.shares:
                revenue = trade.shares * trade.price
                portfolio.available_cash += revenue
                portfolio.positions[trade.symbol] -= trade.shares
                if portfolio.positions[trade.symbol] == 0:
                    del portfolio.positions[trade.symbol]
                trade_success = True
        
        if not trade_success:
            raise ValueError("Trade execution failed: insufficient funds or shares")
        
        # Calculate portfolio metrics
        total_value = await calculate_portfolio_value()
        pnl = total_value - portfolio.initial_capital
        pnl_percentage = (pnl / portfolio.initial_capital) * 100
        
        # Save to database
        async with SessionLocal() as session:
            trade_record = TradeRecord(
                symbol=trade.symbol,
                action=trade.action,
                shares=trade.shares,
                price=trade.price,
                timestamp=datetime.datetime.fromisoformat(trade.timestamp.replace('Z', '+00:00')),
                reason=trade.reason,
                risk_score=analysis["risk_score"],
                decision_grade=analysis["decision_grade"],
                patterns=json.dumps(analysis["patterns"]),
                learning_point=analysis["learning_point"],
                recommendation=analysis["recommendation"],
                portfolio_value_before=total_value - (trade.shares * trade.price if trade.action == "BUY" else 0),
                portfolio_value_after=total_value,
                available_cash_before=portfolio.available_cash + (trade.shares * trade.price if trade.action == "BUY" else -trade.shares * trade.price),
                available_cash_after=portfolio.available_cash
            )
            session.add(trade_record)
            await session.commit()
            
            # Update trade_id
            trade_id = trade_record.id
        
        # Create response
        return TradeResponse(
            success=True,
            trade_id=trade_id,
            symbol=trade.symbol,
            action=trade.action,
            shares=trade.shares,
            price=trade.price,
            timestamp=trade.timestamp,
            reason=trade.reason,
            risk_score=analysis["risk_score"],
            decision_grade=analysis["decision_grade"],
            patterns=analysis["patterns"],
            learning_point=analysis["learning_point"],
            recommendation=analysis["recommendation"],
            portfolio_value=total_value,
            available_cash=portfolio.available_cash,
            pnl=pnl,
            pnl_percentage=pnl_percentage,
            execution_time=datetime.datetime.now().isoformat()
        )
        
    except Exception as e:
        raise ValueError(f"Trade execution failed: {str(e)}")

async def calculate_portfolio_value() -> float:
    """Calculate total portfolio value"""
    total = portfolio.available_cash
    
    for symbol, shares in portfolio.positions.items():
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period="1d", interval="1m")
            if not hist.empty:
                current_price = hist['Close'].iloc[-1]
                total += shares * current_price
        except:
            # If can't get price, use last trade price (would be stored in DB)
            pass
    
    return total

async def get_portfolio_service() -> PortfolioResponse:
    """Get current portfolio status"""
    total_value = await calculate_portfolio_value()
    invested = total_value - portfolio.available_cash
    pnl = total_value - portfolio.initial_capital
    pnl_percentage = (pnl / portfolio.initial_capital) * 100
    
    positions = []
    for symbol, shares in portfolio.positions.items():
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period="1d")
            if not hist.empty:
                current_price = hist['Close'].iloc[-1]
                avg_price = 100.0  # Would calculate from trade history
                position_value = shares * current_price
                position_pnl = position_value - (shares * avg_price)
                position_pnl_percentage = (position_pnl / (shares * avg_price)) * 100 if shares * avg_price > 0 else 0
                
                positions.append({
                    "symbol": symbol,
                    "shares": shares,
                    "avg_price": avg_price,
                    "current_price": current_price,
                    "value": position_value,
                    "pnl": position_pnl,
                    "pnl_percentage": position_pnl_percentage
                })
        except:
            continue
    
    return PortfolioResponse(
        total_value=total_value,
        available_cash=portfolio.available_cash,
        invested_amount=invested,
        pnl=pnl,
        pnl_percentage=pnl_percentage,
        positions=positions,
        last_updated=datetime.datetime.now().isoformat()
    )

async def get_market_data_service(symbol: str) -> MarketDataResponse:
    """Get current market data for a symbol"""
    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period="1d")
        
        if hist.empty:
            raise ValueError(f"No data for symbol: {symbol}")
        
        # Get additional info
        info = ticker.info
        
        return MarketDataResponse(
            symbol=symbol,
            current_price=hist['Close'].iloc[-1],
            change=hist['Close'].iloc[-1] - hist['Open'].iloc[0],
            change_percent=((hist['Close'].iloc[-1] - hist['Open'].iloc[0]) / hist['Open'].iloc[0]) * 100,
            volume=int(hist['Volume'].iloc[-1]),
            high=hist['High'].iloc[-1],
            low=hist['Low'].iloc[-1],
            open=hist['Open'].iloc[0],
            previous_close=hist['Close'].iloc[-2] if len(hist) > 1 else hist['Close'].iloc[-1],
            last_updated=datetime.datetime.now().isoformat()
        )
    except Exception as e:
        raise ValueError(f"Failed to fetch market data: {str(e)}")

async def get_trade_history_service(limit: int = 100, offset: int = 0):
    """Get trade history from database"""
    async with SessionLocal() as session:
        # This would query the database
        # For now, return mock data
        return {
            "trades": [],
            "total": 0,
            "limit": limit,
            "offset": offset
        }

async def get_risk_insights_service():
    """Get risk insights for dashboard"""
    # This would analyze trade history and provide insights
    return {
        "overall_risk_score": 45.5,
        "insights": [
            {
                "category": "Position Sizing",
                "score": 60,
                "trend": "IMPROVING",
                "recommendation": "Consider smaller position sizes during high volatility",
                "examples": ["AAPL trade on 2024-01-15: 100 shares during 3% volatility"]
            },
            {
                "category": "Timing",
                "score": 75,
                "trend": "STABLE",
                "recommendation": "Good entry timing observed",
                "examples": ["Most trades entered within 1% of daily low"]
            }
        ],
        "generated_at": datetime.datetime.now().isoformat()
    }
