"""
DATA SCHEMAS - Market Mastermind
Standardized data contracts for the entire system
"""

from typing import Optional
import datetime

class Trade:
    """Represents a single trade in the system"""
    
    def __init__(self, symbol: str, action: str, shares: int, price: float, 
                 timestamp: str, reason: str = ""):
        self.symbol = symbol
        self.action = action.upper()  # BUY or SELL
        self.shares = shares
        self.price = price
        self.timestamp = timestamp
        self.reason = reason
    
    def to_dict(self) -> dict:
        """Convert trade to dictionary"""
        return {
            'symbol': self.symbol,
            'action': self.action,
            'shares': self.shares,
            'price': self.price,
            'timestamp': self.timestamp,
            'reason': self.reason
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Trade':
        """Create trade from dictionary"""
        # Handle both 'shares' and 'quantity' for compatibility
        shares = data.get('shares', data.get('quantity', 0))
        
        # Handle timestamp format variations
        timestamp = data.get('timestamp')
        if timestamp and 'T' not in timestamp:
            # Convert simple format to ISO
            timestamp = timestamp.replace(' ', 'T')
        
        return cls(
            symbol=data.get('symbol', ''),
            action=data.get('action', ''),
            shares=shares,
            price=data.get('price', 0.0),
            timestamp=timestamp or datetime.datetime.now().isoformat(),
            reason=data.get('reason', '')
        )
    
    def __str__(self) -> str:
        return f"{self.action} {self.shares} shares of {self.symbol} at ${self.price:.2f}"

class MarketContext:
    """Represents the market conditions at the time of a trade"""
    
    def __init__(self, symbol: str, price: float, volatility: float, 
                 trend: str, volume: int, market_condition: str):
        self.symbol = symbol
        self.price = price
        self.volatility = volatility  # As decimal (0.02 for 2%)
        self.trend = trend.upper()  # UP, DOWN, NEUTRAL
        self.volume = volume  # Trading volume
        self.market_condition = market_condition.upper()  # NORMAL, HIGH_VOLATILITY, CRASH, BEAR
    
    def to_dict(self) -> dict:
        """Convert market context to dictionary"""
        return {
            'symbol': self.symbol,
            'price': self.price,
            'volatility': self.volatility,
            'trend': self.trend,
            'volume': self.volume,
            'market_condition': self.market_condition
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'MarketContext':
        """Create market context from dictionary"""
        return cls(
            symbol=data.get('symbol', ''),
            price=data.get('price', 0.0),
            volatility=data.get('volatility', 0.0),
            trend=data.get('trend', 'NEUTRAL'),
            volume=data.get('volume', 0),
            market_condition=data.get('market_condition', 'NORMAL')
        )
    
    def __str__(self) -> str:
        return f"{self.symbol} at ${self.price:.2f} | Trend: {self.trend} | Vol: {self.volatility*100:.1f}%"
